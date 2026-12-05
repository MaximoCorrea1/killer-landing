/* killer-landing QA snippets — checks capture.py's report does not make on its own.
   Run headless:  python scripts/capture.py <entry> <out> --viewports desktop,mobile --frames "" --eval review/qa-snippets.js
   or paste into a DevTools console. Returns one JSON object; every value is a probe, not a verdict
   (read review/qa-snippets.md for what each field supports and its known blind spots). */
(() => {
  const vw = innerWidth, vh = innerHeight, out = {};
  const rect = e => { const r = e.getBoundingClientRect(); return { x: Math.round(r.left), y: Math.round(r.top + scrollY), w: Math.round(r.width), h: Math.round(r.height) }; };
  const cv = document.createElement('canvas').getContext('2d');
  const rgba = c => { cv.clearRect(0, 0, 1, 1); cv.fillStyle = '#000'; cv.fillStyle = c; cv.fillRect(0, 0, 1, 1); return [...cv.getImageData(0, 0, 1, 1).data]; };
  const cvar = a => { const m = a.reduce((s, x) => s + x, 0) / a.length; return a.length > 1 && m ? Math.round(Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / a.length) / m * 100) / 100 : null; };
  const visible = e => { const s = getComputedStyle(e), r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && +s.opacity > 0.05; };

  // 1. H1 line count (TYPO-005) and the hero block (HERO-003)
  out.h1 = [...document.querySelectorAll('h1')].map(h => { const s = getComputedStyle(h), fs = parseFloat(s.fontSize);
    const lh = s.lineHeight === 'normal' ? fs * 1.2 : parseFloat(s.lineHeight);
    return { text: h.textContent.trim().replace(/\s+/g, ' ').slice(0, 60), lines: Math.round(h.getBoundingClientRect().height / lh), fontSize: fs, rect: rect(h) }; });
  const media = [...document.querySelectorAll('img,svg,canvas,video,picture')].concat([...document.querySelectorAll('body *')].filter(e => getComputedStyle(e).backgroundImage.includes('url(')));
  const hero = media.filter(m => { const r = m.getBoundingClientRect(); return r.top + scrollY < vh && r.width * r.height > 20000; })
                    .sort((a, b) => b.getBoundingClientRect().width * b.getBoundingClientRect().height - a.getBoundingClientRect().width * a.getBoundingClientRect().height)[0];
  out.heroVisual = hero ? { tag: hero.tagName.toLowerCase(), rect: rect(hero), crossesFold: hero.getBoundingClientRect().bottom + scrollY > vh } : null;

  // 2. Primary actions: size on touch (A11Y-007) and cadence down the page (SECT-005)
  const ctas = [...document.querySelectorAll('a[href],button')].filter(e => { const s = getComputedStyle(e);
    return visible(e) && (rgba(s.backgroundColor)[3] > 200 || parseFloat(s.borderTopWidth) > 0) && e.textContent.trim().length > 1 && e.getBoundingClientRect().width < vw * 0.8; });
  out.ctaCount = ctas.length;
  out.ctaSmallOnTouch = vw < 600 ? ctas.filter(e => e.getBoundingClientRect().height < 44).map(e => e.textContent.trim().slice(0, 24) + ' ' + Math.round(e.getBoundingClientRect().height)) : [];
  const ys = ctas.map(e => e.getBoundingClientRect().top + scrollY).sort((a, b) => a - b);
  const page = document.documentElement.scrollHeight;
  const gaps = ys.map((y, i) => (i ? y - ys[i - 1] : y)).concat(ys.length ? [page - ys[ys.length - 1]] : []);
  out.ctaMaxGapViewports = gaps.length ? Math.round(Math.max(...gaps) / vh * 10) / 10 : null;

  // 3. Sections: spacing variance (SPACE-001), runs of the same anatomy (COMP-003), eyebrow repetition (TYPO-012, ANTI-002)
  let root = document.querySelector('main') || document.body;
  while (root.children.length === 1 && root.firstElementChild.children.length > 1) root = root.firstElementChild;
  const secs = [...root.children].filter(e => e.getBoundingClientRect().height > 200 && visible(e));
  const inner = e => { let c = e; while (c.children.length === 1) c = c.firstElementChild; return c; };
  const sig = e => { const c = inner(e), kids = [...c.children].filter(visible);
    const cols = new Set(kids.map(k => Math.round(k.getBoundingClientRect().left / 40))).size;
    const cards = kids.filter(k => { const s = getComputedStyle(k); return parseFloat(s.borderRadius) > 0 && (rgba(s.backgroundColor)[3] > 0 || s.boxShadow !== 'none' || parseFloat(s.borderTopWidth) > 0); }).length;
    const med = e.querySelectorAll('img,svg,canvas,video').length > 0;
    return `cols${Math.min(cols, 6)}-cards${Math.min(cards, 6)}-${med ? 'media' : 'text'}`; };
  const eyebrow = e => { const h = e.querySelector('h2'); if (!h) return false; const p = h.previousElementSibling; if (!p) return false;
    const s = getComputedStyle(p); return s.textTransform === 'uppercase' && parseFloat(s.letterSpacing) > 0.5 && parseFloat(s.fontSize) <= 15; };
  out.sections = secs.map(e => { const s = getComputedStyle(e); return { tag: e.tagName.toLowerCase(), y: rect(e).y, h: rect(e).h,
    pad: Math.round(parseFloat(s.paddingTop) + parseFloat(s.paddingBottom)), field: s.backgroundColor, anatomy: sig(e), eyebrow: eyebrow(e) }; });
  out.sectionPaddingCV = cvar(out.sections.map(s => s.pad).filter(p => p > 0));
  out.sectionHeightCV = cvar(out.sections.map(s => s.h));
  let run = 1, maxRun = 1;
  out.sections.forEach((s, i) => { if (i && s.anatomy === out.sections[i - 1].anatomy) { run++; maxRun = Math.max(maxRun, run); } else run = 1; });
  out.maxSameAnatomyRun = maxRun;
  out.eyebrowSections = out.sections.filter(s => s.eyebrow).length;

  // 4. System coherence (taste test: count what the system defines)
  const all = [...document.querySelectorAll('body *')].filter(visible).slice(0, 4000);
  const tally = f => { const m = new Map(); for (const e of all) { const v = f(e); if (v) m.set(v, (m.get(v) || 0) + 1); } return [...m.entries()].sort((a, b) => b[1] - a[1]); };
  const radii = tally(e => { const s = getComputedStyle(e); const r = parseFloat(s.borderTopLeftRadius);
    return r > 0 && (rgba(s.backgroundColor)[3] > 0 || parseFloat(s.borderTopWidth) > 0 || s.boxShadow !== 'none') ? Math.round(r) + 'px' : null; });
  const shadows = tally(e => { const s = getComputedStyle(e).boxShadow; return s !== 'none' ? s.slice(0, 90) : null; });
  const sat = c => { const [r, g, b] = c.map(x => x / 255), mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2;
    const s = mx === mn ? 0 : (l > 0.5 ? (mx - mn) / (2 - mx - mn) : (mx - mn) / (mx + mn)); return s > 0.35 && l > 0.15 && l < 0.9; };
  const accents = tally(e => { const s = getComputedStyle(e), c = rgba(s.backgroundColor), t = rgba(s.color);
    const pick = c[3] > 200 && sat(c) ? c : (sat(t) ? t : null); return pick ? `rgb(${pick[0]},${pick[1]},${pick[2]})` : null; });
  out.radii = { distinct: radii.length, top: radii.slice(0, 8) };
  out.shadows = { distinct: shadows.length, top: shadows.slice(0, 5) };
  out.accentColors = { distinct: accents.length, top: accents.slice(0, 8) };
  out.fontFamilies = tally(e => getComputedStyle(e).fontFamily.split(',')[0].replace(/["']/g, '').trim()).slice(0, 6);
  out.fontSizes = { distinct: tally(e => e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) ? getComputedStyle(e).fontSize : null).length };

  // 5. Content still hidden after the scroll-through (QA-004, MOTION-001)
  out.hiddenAfterScroll = [...document.querySelectorAll('body *')].filter(e => { const s = getComputedStyle(e), r = e.getBoundingClientRect();
    return r.height > 20 && r.width > 20 && (+s.opacity < 0.05 || s.visibility === 'hidden') && (e.textContent.trim().length > 20 || e.querySelector('img,svg'));
  }).slice(0, 12).map(e => e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/)[0] : '') + ' y=' + rect(e).y);
  return out;
})()
