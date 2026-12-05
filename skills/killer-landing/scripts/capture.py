"""Landing-page QA capture over the Chrome DevTools Protocol. No npm install.

Needs: Python 3.9+, the `websockets` package, Pillow (for images and contrast), and any
Chromium browser (Chrome, Edge, Chromium, or a Playwright-downloaded chromium).

Per viewport (desktop 1440x900, laptop 1280x720, tablet 834x1194, mobile 390x844@2x):
  <vp>-fold.jpg           first viewport after load settles
  <vp>-full.jpg           full page after a scroll-through (fires scroll reveals)
  <vp>-motion.jpg         entrance frames from DOMContentLoaded (warm reload)
  <vp>-scroll-motion.jpg  frames right after scrolling one viewport (reveal probe)
report.json + report.md:
  console errors, failed requests, horizontal overflow + offenders, broken images, fonts
  loaded/failed, headings + h1 count, dead links, unlabeled buttons, missing alt,
  landmarks + skip link, small tap targets, media hygiene (hero priority, lazy above fold,
  missing dimensions, video attributes), keyboard focus pass, contrast of sampled text
  (exact against a resolved solid background; worst decile of the rendered pixels when
  text sits over imagery), lab CLS/LCP (unthrottled),
  reduced-motion support, initial-load transfer (cache disabled), page height.
Usage:
  python capture.py <url-or-local-file> <out_dir> [--viewports desktop,tablet,mobile]
                    [--frames 0,150,300,600,1200] [--reduced-motion] [--no-js]
                    [--dark] [--forced-colors] [--max-height 16000]
A local path is served over a temporary http server (ES modules fail on file://).
`prefers-reduced-motion` (and colour scheme, forced colours) are always set explicitly:
the OS setting leaks into headless browsers otherwise.
Exit code 0 even when checks fail: read report.md. Every check is a probe, not a verdict.
"""
import argparse, asyncio, base64, functools, http.server, io, json, os, shutil, socket
import subprocess, sys, tempfile, threading, time, urllib.parse, urllib.request

try:
    import websockets
except ImportError:
    sys.exit("capture.py needs the 'websockets' package (pip install websockets)")
try:
    from PIL import Image
except ImportError:
    Image = None  # no strips, no contrast analysis; raw PNG files are written instead


def _pixels(img):
    """Pillow >= 12 renames getdata (removed in 14); support both."""
    f = getattr(img, "get_flattened_data", None)
    return f() if f else img.getdata()

VIEWPORTS = {
    "desktop": dict(width=1440, height=900, deviceScaleFactor=1, mobile=False),
    "laptop": dict(width=1280, height=720, deviceScaleFactor=1, mobile=False),
    "tablet": dict(width=834, height=1194, deviceScaleFactor=1, mobile=True),
    "mobile": dict(width=390, height=844, deviceScaleFactor=2, mobile=True),
}
MOBILE_UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
             "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

CHECKS_JS = r"""(() => {
  const vw = window.innerWidth, vh = window.innerHeight, out = {};
  const de = document.documentElement;
  out.pageHeight = Math.max(de.scrollHeight, document.body ? document.body.scrollHeight : 0);
  out.horizontalOverflow = de.scrollWidth > vw + 1;
  out.scrollWidth = de.scrollWidth;
  const off = [];
  for (const el of document.querySelectorAll('body *')) {
    const r = el.getBoundingClientRect();
    if (r.width && r.right > vw + 1 && getComputedStyle(el).position !== 'fixed') {
      let p = el.parentElement, clipped = false;
      while (p && p !== document.body) {
        const ox = getComputedStyle(p).overflowX;
        if (ox === 'hidden' || ox === 'clip' || ox === 'auto' || ox === 'scroll') { clipped = true; break; }
        p = p.parentElement;
      }
      if (!clipped) off.push(el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
        (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0,2).join('.') : '') +
        ' right=' + Math.round(r.right));
    }
    if (off.length >= 12) break;
  }
  out.overflowOffenders = off;
  const imgs = [...document.images];
  out.brokenImages = imgs.filter(i => i.complete && i.naturalWidth === 0).map(i => i.currentSrc || i.src).slice(0, 20);
  out.imagesMissingAlt = imgs.filter(i => !i.hasAttribute('alt')).length;
  out.imgsWithoutDimensions = imgs.filter(i => !(i.getAttribute('width') && i.getAttribute('height')) && getComputedStyle(i).aspectRatio === 'auto').length;
  out.lazyAboveFold = imgs.filter(i => i.loading === 'lazy' && i.getBoundingClientRect().top < vh).length;
  const big = imgs.filter(i => { const r = i.getBoundingClientRect(); return r.top < vh && r.width * r.height > 40000; })
                  .sort((a, b) => b.width * b.height - a.width * a.height)[0];
  out.heroImage = big ? { src: (big.currentSrc || big.src).slice(-70), fetchpriority: big.getAttribute('fetchpriority'), loading: big.loading } : null;
  out.videos = [...document.querySelectorAll('video')].slice(0, 6).map(v => ({ autoplay: v.autoplay, muted: v.muted, playsinline: v.playsInline, poster: !!v.poster, preload: v.preload }));
  out.fontsLoaded = [...new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/"/g,'') + ' ' + f.weight + (f.style !== 'normal' ? ' ' + f.style : '')))];
  out.fontsFailed = [...new Set([...document.fonts].filter(f => f.status === 'error').map(f => f.family))];
  const cs = s => { const e = document.querySelector(s); return e ? getComputedStyle(e).fontFamily : null; };
  out.computedFamilies = { h1: cs('h1'), body: getComputedStyle(document.body).fontFamily };
  out.h1Count = document.querySelectorAll('h1').length;
  out.headings = [...document.querySelectorAll('h1,h2,h3')].map(h => h.tagName + ': ' + h.textContent.trim().replace(/\s+/g,' ').slice(0, 80)).slice(0, 40);
  const levels = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h => +h.tagName[1]);
  out.headingSkips = levels.filter((l, i) => i && l > levels[i - 1] + 1).length;
  out.deadLinks = [...document.querySelectorAll('a')].filter(a => !a.getAttribute('href') || a.getAttribute('href') === '#').map(a => a.textContent.trim().slice(0, 40)).slice(0, 20);
  const idCount = {}; for (const e of document.querySelectorAll('[id]')) idCount[e.id] = (idCount[e.id] || 0) + 1;
  out.duplicateIds = Object.keys(idCount).filter(k => idCount[k] > 1).slice(0, 20);
  out.brokenAnchors = [...new Set([...document.querySelectorAll('a[href^="#"]').values()].map(a => a.getAttribute('href'))
    .filter(h => h.length > 1 && !document.getElementById(decodeURIComponent(h.slice(1)))))].slice(0, 20);
  out.unlabeledButtons = [...document.querySelectorAll('button, [role=button]')].filter(b => !(b.textContent.trim() || b.getAttribute('aria-label') || b.getAttribute('aria-labelledby') || b.title)).length;
  out.landmarks = { main: document.querySelectorAll('main,[role=main]').length, nav: document.querySelectorAll('nav,[role=navigation]').length,
    header: document.querySelectorAll('header,[role=banner]').length, footer: document.querySelectorAll('footer,[role=contentinfo]').length,
    skipLink: !![...document.querySelectorAll('a[href^="#"]')].slice(0, 3).find(a => /skip/i.test(a.textContent)) };
  const small = [];
  for (const el of document.querySelectorAll('a[href],button,input,select,textarea,[role=button],summary')) {
    const r = el.getBoundingClientRect(), es = getComputedStyle(el);
    if (!r.width || !r.height || es.visibility === 'hidden') continue;
    if (el.tagName === 'A' && es.display === 'inline') continue;  // WCAG 2.5.8 exempts inline text links
    if (r.width < 24 || r.height < 24) small.push(((el.textContent || el.getAttribute('aria-label') || el.tagName).trim().replace(/\s+/g,' ').slice(0, 28)) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height));
  }
  out.smallTargetCount = small.length; out.smallTargets = small.slice(0, 12);
  const walk = rules => { for (const r of rules) { if (r.media && /prefers-reduced-motion/.test(r.media.mediaText)) return true;
    if (r.conditionText && /prefers-reduced-motion/.test(r.conditionText)) return true; if (r.cssRules && walk(r.cssRules)) return true; } return false; };
  let rm = false, unreadable = 0;
  for (const sh of document.styleSheets) { try { if (walk(sh.cssRules)) rm = true; } catch (e) { unreadable++; } }
  out.reducedMotionCss = rm; out.crossOriginSheetsUnreadable = unreadable;
  out.reducedMotionJs = /prefers-reduced-motion/.test([...document.scripts].map(s => s.textContent).join(' '));
  out.prefersReducedMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cv = document.createElement('canvas').getContext('2d');
  const rgba = c => { cv.clearRect(0, 0, 1, 1); cv.fillStyle = '#000'; cv.fillStyle = c; cv.fillRect(0, 0, 1, 1); return [...cv.getImageData(0, 0, 1, 1).data]; };
  const leaves = [...document.querySelectorAll('h1,h2,h3,h4,p,li,a,button,span,label,small,figcaption,blockquote,dt,dd')]
    .filter(e => e.textContent.trim().length > 1 && ![...e.children].some(c => c.textContent.trim()));
  const step = Math.max(1, Math.floor(leaves.length / 60));
  const pick = [...new Set([...document.querySelectorAll('h1,h2')].concat(leaves.filter((_, i) => i % step === 0)))].slice(0, 80);
  // layers that can sit behind text without being its ancestor: media, and any box painting a background image
  const media = [...document.querySelectorAll('img,video,canvas,svg,picture,iframe')]
    .concat([...document.querySelectorAll('body *')].filter(e => getComputedStyle(e).backgroundImage !== 'none'))
    .filter(m => { const q = m.getBoundingClientRect(); return q.width * q.height > 2000; });
  const hit = (a, b) => a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom;
  out.textSamples = [];
  for (const el of pick) {
    const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    if (!r.width || !r.height || s.visibility === 'hidden' || +s.opacity === 0) continue;
    // skip text clipped away by an overflow-hidden ancestor (hover-roll duplicates, marquees)
    let clipped = false;
    for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      const po = getComputedStyle(p);
      if (/(hidden|clip)/.test(po.overflow + po.overflowX + po.overflowY)) {
        const q = p.getBoundingClientRect();
        const ix = Math.max(0, Math.min(r.right, q.right) - Math.max(r.left, q.left)), iy = Math.max(0, Math.min(r.bottom, q.bottom) - Math.max(r.top, q.top));
        if (ix * iy < 0.6 * r.width * r.height) { clipped = true; break; }
      }
      if (+po.opacity === 0) { clipped = true; break; }
    }
    if (clipped) continue;
    // background resolution: exact solid colour when the stack is plain; pixel sampling over imagery
    let mode = 'solid', bg = null;
    for (let p = el; p; p = p.parentElement) {
      const ps = getComputedStyle(p);
      if (ps.backgroundImage && ps.backgroundImage !== 'none') { mode = 'sample'; break; }
      const c = rgba(ps.backgroundColor);
      if (c[3] >= 250) { bg = c; break; }
      if (c[3] > 0) { mode = 'sample'; break; }
    }
    if (mode === 'solid' && media.some(m => !m.contains(el) && !el.contains(m) && hit(m.getBoundingClientRect(), r))) mode = 'sample';
    if (mode === 'solid' && !bg) bg = [255, 255, 255, 255];
    const tc = rgba(s.color);
    if (tc[3] === 0) mode = 'gradient-or-transparent-text';
    out.textSamples.push({ tag: el.tagName.toLowerCase(), text: el.textContent.trim().replace(/\s+/g,' ').slice(0, 40),
      x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height, rgba: tc, bg, mode, size: parseFloat(s.fontSize), weight: +s.fontWeight || 400 });
  }
  out.title = document.title; out.lang = de.getAttribute('lang');
  out.metaViewport = !!document.querySelector('meta[name=viewport]');
  return out;
})()"""

VITALS_JS = r"""new Promise(res => {
  let cls = 0, lcp = null;
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) cls += e.value; }).observe({ type: 'layout-shift', buffered: true }); } catch (e) {}
  try { new PerformanceObserver(l => { const es = l.getEntries(); if (es.length) lcp = es[es.length - 1].startTime; }).observe({ type: 'largest-contentful-paint', buffered: true }); } catch (e) {}
  setTimeout(() => res({ cls: Math.round(cls * 1000) / 1000, lcp_ms: lcp === null ? null : Math.round(lcp) }), 300);
})"""

FOCUS_JS = r"""(() => { const e = document.activeElement; if (!e || e === document.body) return null;
  const s = getComputedStyle(e), r = e.getBoundingClientRect();
  const cv = document.createElement('canvas').getContext('2d');
  const rgba = c => { cv.clearRect(0, 0, 1, 1); cv.fillStyle = '#000'; cv.fillStyle = c; cv.fillRect(0, 0, 1, 1); return [...cv.getImageData(0, 0, 1, 1).data]; };
  let bg = [255, 255, 255, 255];  // the ring sits outside the element: resolve the parent's opaque background
  for (let p = e.parentElement; p; p = p.parentElement) { const c = rgba(getComputedStyle(p).backgroundColor); if (c[3] >= 250) { bg = c; break; } }
  const outline = s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0;
  return { tag: e.tagName.toLowerCase(), text: (e.textContent || e.getAttribute('aria-label') || '').trim().replace(/\s+/g,' ').slice(0, 30),
    outline, shadow: s.boxShadow !== 'none', size: Math.round(r.width) + 'x' + Math.round(r.height),
    ring: outline ? rgba(s.outlineColor) : null, bg }; })()"""

SCROLL_JS = r"""new Promise(res => {
  document.documentElement.style.scrollBehavior = "auto"; if (document.body) document.body.style.scrollBehavior = "auto";
  let y = 0; const step = Math.max(200, Math.floor(window.innerHeight * 0.7));
  const t = setInterval(() => {
    y += step; window.scrollTo(0, y);
    if (y >= document.documentElement.scrollHeight) { clearInterval(t); setTimeout(() => { window.scrollTo(0, 0); setTimeout(res, 600, true); }, 900); }
  }, 140);
})"""


def find_browser():
    env = os.environ.get("CHROME_PATH")
    if env and os.path.exists(env):
        return env
    la = os.environ.get("LOCALAPPDATA", "")
    for c in [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              os.path.join(la, r"Google\Chrome\Application\chrome.exe"),
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
              "/Applications/Chromium.app/Contents/MacOS/Chromium"]:
        if os.path.exists(c):
            return c
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "msedge", "chrome"):
        p = shutil.which(name)
        if p:
            return p
    pw = os.path.join(la, "ms-playwright")
    if os.path.isdir(pw):
        for d in sorted(os.listdir(pw), reverse=True):
            for sub in ("chrome-win/chrome.exe", "chrome-win64/chrome.exe", "chrome-linux/chrome"):
                p = os.path.join(pw, d, sub)
                if d.startswith("chromium-") and os.path.exists(p):
                    return p
    sys.exit("No Chromium-based browser found. Set CHROME_PATH.")


def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


def serve(path):
    path = os.path.abspath(path)
    root, fname = (path, "index.html") if os.path.isdir(path) else (os.path.dirname(path), os.path.basename(path))

    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a, **k):
            pass

    class QuietServer(http.server.ThreadingHTTPServer):
        def handle_error(self, request, client_address):
            # the browser drops keep-alive connections when it shuts down: not a page defect
            if isinstance(sys.exc_info()[1], (ConnectionResetError, ConnectionAbortedError, BrokenPipeError)):
                return
            super().handle_error(request, client_address)

    srv = QuietServer(("127.0.0.1", free_port()), functools.partial(Quiet, directory=root))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{srv.server_address[1]}/{urllib.parse.quote(fname)}", srv


class Page:
    def __init__(self, ws):
        self.ws, self.i, self.pending, self.events = ws, 0, {}, []
        self.listener = asyncio.create_task(self._listen())

    async def _listen(self):
        try:
            async for raw in self.ws:
                m = json.loads(raw)
                if "id" in m and m["id"] in self.pending:
                    self.pending.pop(m["id"]).set_result(m)
                elif "method" in m:
                    self.events.append(m)
        except (websockets.exceptions.ConnectionClosed, ConnectionResetError, OSError):
            pass

    async def send(self, method, params=None, timeout=60):
        self.i += 1
        fut = asyncio.get_running_loop().create_future()
        self.pending[self.i] = fut
        await self.ws.send(json.dumps({"id": self.i, "method": method, "params": params or {}}))
        m = await asyncio.wait_for(fut, timeout)
        if "error" in m:
            raise RuntimeError(f"{method}: {m['error']}")
        return m.get("result", {})

    async def wait_event(self, name, since, timeout=30):
        end = time.time() + timeout
        while time.time() < end:
            if any(e["method"] == name for e in self.events[since:]):
                return True
            await asyncio.sleep(0.05)
        return False

    async def eval(self, expr, await_promise=False, timeout=60):
        r = await self.send("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": await_promise}, timeout)
        return r.get("result", {}).get("value")

    async def shot(self, path=None, clip=None, beyond=False):
        params = {"format": "png", "captureBeyondViewport": beyond}
        if clip:
            params["clip"] = clip
        data = base64.b64decode((await self.send("Page.captureScreenshot", params, 120))["data"])
        if path:
            if Image and path.endswith(".jpg"):
                Image.open(io.BytesIO(data)).convert("RGB").save(path, quality=85)
            else:
                open(path.replace(".jpg", ".png"), "wb").write(data)
        return data


def strip(frames, path):
    if not Image or not frames:
        return
    ims = [Image.open(io.BytesIO(d)).convert("RGB") for _, d in frames]
    w = 640
    ims = [im.resize((w, int(im.height * w / im.width))) for im in ims]
    out = Image.new("RGB", (w * len(ims) + 8 * (len(ims) - 1), max(im.height for im in ims)), (255, 0, 255))
    for k, im in enumerate(ims):
        out.paste(im, (k * (w + 8), 0))
    out.save(path, quality=82)


def _lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(c[0]) + 0.7152 * ch(c[1]) + 0.0722 * ch(c[2])


def contrast(png, samples, dpr):
    """WCAG contrast per sampled text element.
    mode 'solid'  : exact ratio against the resolved opaque background colour (plain stacks).
    mode 'sample' : text over imagery/gradients/media — pixels in the text box are split into glyph and
                    background by distance from the text luminance; the background is the farthest 60 %
                    (drops antialiasing), and the worst case is its 10th percentile nearest the text.
    """
    if not samples:
        return []
    im = Image.open(io.BytesIO(png)).convert("RGB") if (Image and png) else None
    f = lambda x, y: (max(x, y) + 0.05) / (min(x, y) + 0.05)
    res = []
    for s in samples:
        large = s["size"] >= 24 or (s["size"] >= 18.66 and s["weight"] >= 700)
        need = 3.0 if large else 4.5
        r, g, b, a = s["rgba"]
        base = {"tag": s["tag"], "text": s["text"], "size": round(s["size"]), "y": round(s["y"]), "mode": s["mode"], "need": need}
        if s["mode"] == "gradient-or-transparent-text":
            res.append({**base, "worst": None, "median": None, "fail": False, "note": "gradient/transparent text: check manually"})
            continue
        if s["mode"] == "solid" and s.get("bg"):
            lb = _lum(s["bg"][:3])
            lt = _lum([r, g, b]) * (a / 255) + lb * (1 - a / 255)
            ratio = f(lt, lb)
            if ratio >= 1.5 or im is None:
                res.append({**base, "worst": round(ratio, 2), "median": round(ratio, 2), "fail": ratio < need})
                continue
            # text the same colour as its resolved background cannot be what is on screen: some
            # layer the DOM walk missed (sibling image, pseudo-element, fixed backdrop) sits behind it
            base["mode"] = "solid→sample"
        if im is None:
            continue
        box = [int(s["x"] * dpr), int(s["y"] * dpr), int((s["x"] + s["w"]) * dpr), int((s["y"] + s["h"]) * dpr)]
        box = [max(0, box[0]), max(0, box[1]), min(im.width, box[2]), min(im.height, box[3])]
        if box[2] - box[0] < 2 or box[3] - box[1] < 2:
            continue
        reg = im.crop(box)
        reg.thumbnail((200, 200))
        lums = [_lum(p) for p in _pixels(reg)]
        med = sorted(lums)[len(lums) // 2]
        lt = _lum([r, g, b]) * (a / 255) + med * (1 - a / 255)
        bgset = sorted(lums, key=lambda L: -abs(L - lt))[: max(1, int(len(lums) * 0.6))]
        bgset.sort(key=lambda L: abs(L - lt))
        worst, medb = bgset[int(len(bgset) * 0.10)], bgset[len(bgset) // 2]
        rw, rm = f(lt, worst), f(lt, medb)
        res.append({**base, "worst": round(rw, 2), "median": round(rm, 2), "fail": rw < need})
    return res



async def full_page(pg, path, vp, h):
    """Full-page PNG bytes; tall pages are shot in chunks and stitched, because Chromium cannot
    return one screenshot taller than its texture limit (~16k device px, hit at DPR 2)."""
    dpr = vp["deviceScaleFactor"]
    chunk = max(1000, int(7000 / dpr))  # CSS px per shot, safely under the limit
    if h * dpr <= 14000 or not Image:
        return await pg.shot(path, clip={"x": 0, "y": 0, "width": vp["width"], "height": h, "scale": 1}, beyond=True)
    parts = []
    for y in range(0, h, chunk):
        ch = min(chunk, h - y)
        parts.append(Image.open(io.BytesIO(await pg.shot(
            clip={"x": 0, "y": y, "width": vp["width"], "height": ch, "scale": 1}, beyond=True))).convert("RGB"))
    sheet = Image.new("RGB", (parts[0].width, sum(im.height for im in parts)), (255, 255, 255))
    yy = 0
    for im in parts:
        sheet.paste(im, (0, yy)); yy += im.height
    sheet.save(path, quality=85)
    buf = io.BytesIO(); sheet.save(buf, format="PNG")
    return buf.getvalue()

async def run_viewport(browser_port, url, vp_name, vp, out, frames, reduced, max_h, nojs=False, dark=False, forced=False, extra_js=None):
    req = urllib.request.Request(f"http://127.0.0.1:{browser_port}/json/new?about:blank", method="PUT")
    target = json.loads(urllib.request.urlopen(req, timeout=10).read())
    async with websockets.connect(target["webSocketDebuggerUrl"], max_size=512 * 1024 * 1024) as ws:
        pg = Page(ws)
        for d in ("Page", "Runtime", "Log", "Network"):
            await pg.send(f"{d}.enable")
        await pg.send("Emulation.setDeviceMetricsOverride", vp)
        if vp["mobile"]:
            await pg.send("Emulation.setUserAgentOverride", {"userAgent": MOBILE_UA})
            await pg.send("Emulation.setTouchEmulationEnabled", {"enabled": True})
        await pg.send("Emulation.setEmulatedMedia", {"features": [
            {"name": "prefers-reduced-motion", "value": "reduce" if reduced else "no-preference"},
            {"name": "prefers-color-scheme", "value": "dark" if dark else "light"},
            {"name": "forced-colors", "value": "active" if forced else "none"}]})
        if nojs:
            await pg.send("Emulation.setScriptExecutionDisabled", {"value": True})
        # 1) cold load with the cache disabled: honest transfer numbers per viewport
        await pg.send("Network.clearBrowserCache")
        await pg.send("Network.setCacheDisabled", {"cacheDisabled": True})
        mark = len(pg.events)
        t0 = time.time()
        await pg.send("Page.navigate", {"url": url})
        loaded = await pg.wait_event("Page.loadEventFired", mark, 45)
        t_load = time.time()
        vitals, focus, checks, full_png, extra = {}, [], {}, None, None
        if nojs:
            await asyncio.sleep(1.5)
            await pg.shot(os.path.join(out, f"{vp_name}-fold.jpg"))
            m = await pg.send("Page.getLayoutMetrics")
            h = min(int((m.get("cssContentSize") or m["contentSize"])["height"]), max_h)
            full_png = await full_page(pg, os.path.join(out, f"{vp_name}-full.jpg"), vp, h)
            await pg.send("Emulation.setScriptExecutionDisabled", {"value": False})
            checks = await pg.eval(CHECKS_JS) or {}
            cold_end = len(pg.events)
            frames = []
        else:
            await pg.eval("document.fonts.ready.then(() => true)", True, 20)
            await asyncio.sleep(1.0)
            vitals = await pg.eval(VITALS_JS, True, 10) or {}
            cold_end = len(pg.events)
        await pg.send("Network.setCacheDisabled", {"cacheDisabled": False})

        async def frame_strip(ref_time, name):
            shots = []
            for ms in frames:
                delay = ref_time + ms / 1000 - time.time()
                if delay > 0:
                    await asyncio.sleep(delay)
                shots.append((ms, await pg.shot()))
            strip(shots, os.path.join(out, f"{vp_name}-{name}.jpg"))

        if not nojs:
            # 2) warm reload: entrance frames from DOMContentLoaded (leave the origin first:
            #    same-origin navigations keep the old frame painted and hide the entrance)
            if frames:
                mark = len(pg.events)
                await pg.send("Page.navigate", {"url": "about:blank"})
                await pg.wait_event("Page.loadEventFired", mark, 15)
                mark = len(pg.events)
                await pg.send("Page.navigate", {"url": url})
                await pg.wait_event("Page.domContentEventFired", mark, 45)
                await frame_strip(time.time(), "motion")
                await pg.wait_event("Page.loadEventFired", mark, 45)
            await asyncio.sleep(2.0)
            await pg.shot(os.path.join(out, f"{vp_name}-fold.jpg"))
            # 3) scroll-reveal probe
            if frames:
                await pg.eval(f"document.documentElement.style.scrollBehavior='auto'; window.scrollTo(0, {int(vp['height'])})")
                await frame_strip(time.time(), "scroll-motion")
                await pg.eval("window.scrollTo(0, 0)")
                await asyncio.sleep(0.3)
            await pg.eval(SCROLL_JS, True, 180)
            await asyncio.sleep(0.4)
            checks = await pg.eval(CHECKS_JS) or {}
            m = await pg.send("Page.getLayoutMetrics")
            h = min(int((m.get("cssContentSize") or m["contentSize"])["height"]), max_h)
            full_png = await full_page(pg, os.path.join(out, f"{vp_name}-full.jpg"), vp, h)
            # 4) keyboard focus pass (first 12 Tab stops)
            for _ in range(12):
                for t in ("rawKeyDown", "keyUp"):
                    await pg.send("Input.dispatchKeyEvent", {"type": t, "key": "Tab", "code": "Tab", "windowsVirtualKeyCode": 9})
                f = await pg.eval(FOCUS_JS)
                if f:
                    if f.get("ring"):  # WCAG 1.4.11: the indicator needs 3:1 against what it sits on
                        rr, rg, rb, ra = f["ring"]
                        lb = _lum(f["bg"][:3])
                        lr = _lum([rr, rg, rb]) * (ra / 255) + lb * (1 - ra / 255)
                        f["ring_contrast"] = round((max(lr, lb) + 0.05) / (min(lr, lb) + 0.05), 2)
                    focus.append(f)
            await pg.eval("document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0)")
            if extra_js:
                try:
                    extra = await pg.eval(extra_js, True, 60)
                except Exception as e:
                    extra = {"error": str(e)[:300]}
        samples = checks.pop("textSamples", []) if checks else []
        contrast_res = contrast(full_png, samples, vp["deviceScaleFactor"])
        errors = []
        for e in pg.events:
            p = e.get("params", {})
            if "favicon.ico" in json.dumps(p)[:2000]:
                continue
            if e["method"] == "Runtime.exceptionThrown":
                errors.append("exception: " + p["exceptionDetails"].get("exception", {}).get("description", p["exceptionDetails"].get("text", ""))[:300])
            elif e["method"] == "Runtime.consoleAPICalled" and p.get("type") in ("error", "assert"):
                errors.append("console.error: " + " ".join(str(a.get("value", a.get("description", ""))) for a in p.get("args", []))[:300])
            elif e["method"] == "Log.entryAdded" and p["entry"]["level"] == "error":
                errors.append("log: " + p["entry"]["text"][:300])
            elif e["method"] == "Network.loadingFailed" and not p.get("canceled"):
                errors.append("request failed: " + p.get("errorText", ""))
            elif e["method"] == "Network.responseReceived" and p["response"]["status"] >= 400:
                errors.append(f"HTTP {p['response']['status']}: {p['response']['url'][:200]}")
        kinds, sizes = {}, {}
        for e in pg.events[:cold_end]:
            p = e.get("params", {})
            if e["method"] == "Network.responseReceived":
                kinds[p["requestId"]] = p.get("type", "Other")
            elif e["method"] == "Network.loadingFinished":
                sizes[p["requestId"]] = p.get("encodedDataLength", 0)
        weight = {}
        for rid, b in sizes.items():
            weight[kinds.get(rid, "Other")] = weight.get(kinds.get(rid, "Other"), 0) + b
        transfer = {"total_kb": round(sum(weight.values()) / 1024), "requests": len(sizes),
                    "by_type_kb": {k: round(v / 1024) for k, v in sorted(weight.items(), key=lambda x: -x[1])}}
        pg.listener.cancel()
        return {"viewport": vp_name, "size": f"{vp['width']}x{vp['height']}@{vp['deviceScaleFactor']}x", "loaded": loaded,
                "load_ms": int((t_load - t0) * 1000), "full_height_captured": h, "transfer_initial_load": transfer,
                "vitals_lab_unthrottled": vitals, "focus_pass": focus, "contrast": contrast_res, "eval": extra,
                "errors": errors[:40], **checks}


def md_report(url, results, reduced, nojs):
    L = [f"# Capture report\n\nTarget: {url}  \nReduced motion emulated: {reduced} · JavaScript disabled: {nojs}\n"]
    for r in results:
        bad = []
        if not r["loaded"]: bad.append("load event never fired")
        if r.get("horizontalOverflow"): bad.append(f"horizontal overflow (scrollWidth {r.get('scrollWidth')})")
        if r["errors"]: bad.append(f"{len(r['errors'])} console/network errors")
        if r.get("brokenImages"): bad.append(f"{len(r['brokenImages'])} broken images")
        if r.get("fontsFailed"): bad.append("fonts failed: " + ", ".join(r["fontsFailed"]))
        if r.get("deadLinks"): bad.append(f"{len(r['deadLinks'])} links without a real href")
        if r.get("duplicateIds"): bad.append(f"duplicate ids (anchors may jump to the wrong element): {', '.join(r['duplicateIds'][:6])}")
        if r.get("brokenAnchors"): bad.append(f"in-page links to missing targets: {', '.join(r['brokenAnchors'][:6])}")
        if r.get("unlabeledButtons"): bad.append(f"{r['unlabeledButtons']} buttons without accessible name")
        if r.get("imagesMissingAlt"): bad.append(f"{r['imagesMissingAlt']} images missing alt")
        if r.get("h1Count") != 1: bad.append(f"h1 count = {r.get('h1Count')}")
        if r.get("headingSkips"): bad.append(f"{r['headingSkips']} heading-level skips")
        lm = r.get("landmarks") or {}
        if lm and (lm.get("main") != 1 or not lm.get("footer")): bad.append(f"landmarks main={lm.get('main')} footer={lm.get('footer')}")
        if r.get("lazyAboveFold"): bad.append(f"{r['lazyAboveFold']} lazy images above the fold")
        hi = r.get("heroImage")
        if hi and hi.get("fetchpriority") != "high": bad.append("largest above-fold image lacks fetchpriority=high")
        if r.get("imgsWithoutDimensions"): bad.append(f"{r['imgsWithoutDimensions']} images without width/height or aspect-ratio")
        vids = [v for v in (r.get("videos") or []) if v.get("autoplay") and not (v.get("muted") and v.get("playsinline"))]
        if vids: bad.append(f"{len(vids)} autoplay videos not muted+playsinline")
        if r.get("smallTargetCount"): bad.append(f"{r['smallTargetCount']} interactive targets < 24 px")
        cf = [c for c in r.get("contrast", []) if c["fail"]]
        if cf: bad.append(f"{len(cf)} text samples below contrast threshold")
        nf = [f for f in r.get("focus_pass", []) if not (f["outline"] or f["shadow"])]
        weak = [f for f in r.get("focus_pass", []) if f.get("ring_contrast") is not None and f["ring_contrast"] < 3]
        if weak: bad.append(f"{len(weak)} focus outlines below 3:1 against their background")
        if nf: bad.append(f"{len(nf)} of {len(r['focus_pass'])} tab stops without outline/box-shadow focus style")
        v = r.get("vitals_lab_unthrottled") or {}
        if v.get("cls") is not None and v["cls"] > 0.1: bad.append(f"lab CLS {v['cls']}")
        L.append(f"## {r['viewport']} ({r['size']}) — page height {r.get('pageHeight')} px, load {r['load_ms']} ms")
        L.append("FLAGS: " + ("; ".join(bad) if bad else "none"))
        t = r.get("transfer_initial_load") or {}
        L.append(f"- initial-load transfer (cache disabled): {t.get('total_kb')} KB in {t.get('requests')} requests {t.get('by_type_kb')}")
        L.append(f"- lab vitals (unthrottled, not field CWV): {v}")
        L.append(f"- fonts loaded: {', '.join(r.get('fontsLoaded') or []) or 'none reported'} · computed: {r.get('computedFamilies')}")
        L.append(f"- reduced-motion CSS: {r.get('reducedMotionCss')} (unreadable cross-origin sheets: {r.get('crossOriginSheetsUnreadable')}) · JS: {r.get('reducedMotionJs')} · page sees reduce: {r.get('prefersReducedMotion')}")
        L.append(f"- landmarks: {lm} · hero image: {hi} · videos: {r.get('videos')}")
        if r.get("overflowOffenders"): L.append("- overflow offenders: " + "; ".join(r["overflowOffenders"]))
        if r.get("smallTargets"): L.append("- small targets: " + " | ".join(r["smallTargets"]))
        if cf:
            L.append("- contrast failures (solid backgrounds: exact; over imagery: worst decile of the rendered background — heuristic, verify each):")
            L += [f"  - {c['tag']} y={c['y']} {c['size']}px \"{c['text']}\": worst {c['worst']} / median {c['median']} (need {c['need']})" for c in cf[:15]]
        if weak: L.append("- weak focus rings: " + " | ".join(f"{f['tag']} '{f['text']}' {f['ring_contrast']}:1" for f in weak[:10]))
        if r.get("eval") is not None: L.append("- --eval result: " + json.dumps(r["eval"], ensure_ascii=False)[:2500])
        if nf: L.append("- focus without outline/box-shadow (may use another visible style — check manually): " + " | ".join(f"{f['tag']} '{f['text']}'" for f in nf[:10]))
        if r["errors"]: L.append("- errors:\n  - " + "\n  - ".join(r["errors"]))
        if r.get("deadLinks"): L.append("- dead links: " + " | ".join(r["deadLinks"]))
        L.append("- headings: " + " / ".join(r.get("headings") or []))
        L.append("")
    L.append("Screens: <vp>-fold.jpg, <vp>-full.jpg (after scroll-through), <vp>-motion.jpg (entrance frames), "
             "<vp>-scroll-motion.jpg (frames after a one-viewport scroll). Frames prove motion happened, not that it feels right.")
    L.append("This report proves only what it lists. Contrast and focus checks are heuristics; visual quality needs a careful look at every image.")
    if nojs:
        L.append("\nJavaScript was DISABLED for this capture (--no-js): blank regions = content that depends on JS.")
    return "\n".join(L)


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target"); ap.add_argument("out")
    ap.add_argument("--viewports", default="desktop,mobile")
    ap.add_argument("--frames", default="0,150,300,600,1200")
    ap.add_argument("--reduced-motion", action="store_true")
    ap.add_argument("--no-js", action="store_true", help="disable JavaScript (checks content is visible without it)")
    ap.add_argument("--max-height", type=int, default=16000)
    ap.add_argument("--dark", action="store_true", help="emulate prefers-color-scheme: dark (default: light, set explicitly)")
    ap.add_argument("--forced-colors", action="store_true", help="emulate forced-colors: active (Windows High Contrast)")
    ap.add_argument("--eval", help="JS file: an expression (may return a Promise) evaluated after the scroll-through; result goes to report.json 'eval' (e.g. review/qa-snippets.js)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    srv, url = None, a.target
    if urllib.parse.urlparse(url).scheme not in ("http", "https"):
        url, srv = serve(url)
    port, prof = free_port(), tempfile.mkdtemp(prefix="kl-cdp-")
    proc = subprocess.Popen([find_browser(), "--headless=new", f"--remote-debugging-port={port}", f"--user-data-dir={prof}",
                             "--hide-scrollbars", "--no-first-run", "--no-default-browser-check", "--enable-unsafe-swiftshader",
                             "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(100):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version", timeout=1); break
            except Exception:
                time.sleep(0.1)
        frames = [int(x) for x in a.frames.split(",") if x.strip()]
        extra_js = open(a.eval, encoding="utf-8").read() if a.eval else None
        results = []
        for name in a.viewports.split(","):
            results.append(await run_viewport(port, url, name, VIEWPORTS[name], a.out, frames, a.reduced_motion, a.max_height, a.no_js, a.dark, a.forced_colors, extra_js))
        json.dump({"target": url, "reduced_motion": a.reduced_motion, "no_js": a.no_js, "dark": a.dark, "forced_colors": a.forced_colors, "results": results},
                  open(os.path.join(a.out, "report.json"), "w"), indent=1)
        emulated = [x for x, on in (("prefers-color-scheme: dark", a.dark), ("forced-colors: active", a.forced_colors)) if on]
        tail = ("\n\nEmulated: " + ", ".join(emulated)) if emulated else ""
        open(os.path.join(a.out, "report.md"), "w", encoding="utf-8").write(md_report(url, results, a.reduced_motion, a.no_js) + tail)
        for r in results:
            print(f"{r['viewport']}: height={r.get('pageHeight')} overflow={r.get('horizontalOverflow')} errors={len(r['errors'])} "
                  f"contrast_fails={sum(c['fail'] for c in r.get('contrast', []))} transfer={r['transfer_initial_load']['total_kb']}KB")
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except Exception:
            proc.kill()
        if srv:
            srv.shutdown()
        shutil.rmtree(prof, ignore_errors=True)


if __name__ == "__main__":
    asyncio.run(main())
