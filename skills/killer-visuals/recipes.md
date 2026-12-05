# Visual recipes
> **Read when:** the decision tree (asset-decision-tree.md) has picked a method and you must build it. **Rules:** IMG-002, IMG-003, ILLUS-001 to 004, 3D-001 to 3D-005, ART-004, ART-007, A11Y-002, A11Y-008, PERF-002 to PERF-004, MOTION-011, MOTION-012, MOTION-013, IMPL-005. **Evidence:** ../killer-landing/references-db/research/assets.md (sections 4, 5, 6, 7); recipes 17 to 19 were built and captured in the gate-6 correction pass (no study behind them).

## Core idea
Each recipe states when to use it, minimal code, weight and performance, and what it cannot do. Status tags: **RAN** = executed in this build (tool output or capture.py report seen); **SPECIALIST** = ran in the research study, not re-run; **UNTESTED** = written from the API, not run here. Motion timing and behaviour belong to ../killer-motion/motion-system.md. **Colour defaults:** example colours are warm neutral on purpose; the research corpus is blue and glassy, and copied example values leak that bias. Retint by changing one value: CSS shadows and glows take one rgb or oklch hue; the Blender script keeps its three colour triples in the header; recipe 9 and 10 palettes are CSS variables. Sky recipes (4, 5, 6) stay blue because a sky is; retint them by moving hue 255 and 235 together. Weights quoted from smooth synthetic test images are not a budget basis; the page budget follows PERF-001 to PERF-003 measured on the real asset (hero image 200 KB or less at the largest rendered size, provisional).

## Decisions
| Need | Recipe |
|---|---|
| Product UI, nothing real supplied | 1, 2 |
| Window or device context | 3 |
| Sky, atmosphere | 4 (ramp), 5 (bake), 6 (photo) |
| Light, glow | 7 |
| Texture | 8 |
| Illustration, icons, pixel world | 9, 10 |
| Glass depth | 11 |
| 3D object | 12 (render), 13 (real time) |
| Metal or jewellery object (ring, watch, hardware) | 17 (real time three.js, poster without Blender) |
| Mascot or character | 18 |
| Device or product with no photos | 19 (spec-sheet drawing), 1 and 2 for UI |
| Motion media | 14 (video), 15 (Rive/Lottie) |
| Asset missing | 16 |

## How it changes by archetype
| Archetype | Recipes it leans on |
|---|---|
| Quiet Product Stage | 1, 2, 3, 8 (grain optional) |
| Sky and Glass | 4 or 6, 11, 7; gate with ART-004 |
| Scene as Place, Documentary | 6 (needs a supplied or licensed image), 16 |
| Night Stage, Blueprint | 1, 8 (hairline grid with a job), 9, 7 as light inside imagery |
| Object Stage | 12 or 17 (or 2 product floaters), one light |
| Playful World | 9, 10, 18 |
| Flat Slab and Paper | 8 (grid), 1, real photography |
| Swiss / Blueprint | 19, 8 (grid with a job), 9 |
| Playful Maximalist | 9, 10, 18; stickers and shapes from one grid (GENERAL RECOMMENDATION, no corpus) |
| Typeset / Printed Ephemera | 8 (static grain, rules), 9 (ornaments and stamps from one grid), 16 (slot for a missing asset); type, CSS and SVG carry the page, no photo needed (GENERAL RECOMMENDATION, no corpus) |
| Editorial Luxury, photo-free form | 8, 9, 16: typographic plates (numeral, specimen line or flat accent field) with a labelled slot where a real photograph goes; never a gradient or generated stand-in (ANTI-003, ART-007; GENERAL RECOMMENDATION) |

## Recipes

### 1. Product UI rebuilt in HTML (RAN: capture.py h1Count 1, no flags)
**When:** no screenshots supplied, or one panel beside real ones (IMG-001). **Truth:** specific plausible data, labelled "Sample data" wherever numbers could pass as customer results; no feature the product lacks (ANTI-006). **Legible:** readable text 11 px or more at 1440. Structure per A11Y-008: one `role="img"` wrapper, inner titles as styled `div`, never `h1`, `main`, `nav`, link or button inside.
```html
<figure class="mock" role="img" aria-label="Sample revenue panel: $5,377 from 997 subscribers">
  <div class="mock-title">Revenue</div>          <!-- styled div, not a heading -->
  <div class="row"><span>MRR</span><span>$5,377</span></div>
  <div class="note">Sample data</div>
  <div inert><button class="fake" tabindex="-1">Export</button></div>  <!-- fake controls cannot take focus -->
</figure>
```
```css
.mock{background:#fff;border-radius:16px;box-shadow:0 20px 50px rgba(48,30,12,.18);padding:16px}
.mock .row,.mock .note{font-size:max(11px,.75rem)}
```
**Perf:** KB of markup; text stays crisp at 2x. **Cannot:** prove anything (it is staged data), show the real product's quirks, or be selectable if you `aria-hidden` it. Check: `[role=img] h1,[role=img] main,[role=img] nav` count is 0.

### 2. Stage the product (IMG-003; fold crossing is HERO-006)
**When:** every hero or showcase product visual. Put it on an image plane or tinted frame, tilt at most 12 degrees, overlap rather than tile, vary sizes.
```css
.card{transform:rotate(-6deg);box-shadow:0 20px 50px rgba(48,30,12,.18)}
.card:nth-child(2){transform:rotate(5deg) translateY(-24px)}
@media (prefers-reduced-motion:reduce){.card{transition:none}}
.stage{overflow:clip}              /* rotated cards must not create horizontal overflow (RESP-006) */
```
**Perf:** transforms only. **Cannot:** rescue text-dense cards; do not rotate cards that must be read. Check computed rotations all 12 degrees or less.

### 3. Window and device frames (UNTESTED)
**When:** native-app or desktop-product archetypes; context only. Draw a generic frame (no brand bezel, notch or logo). Content is recipe 1 or a supplied screenshot.
```css
.win{border-radius:12px;overflow:clip;background:#fff;box-shadow:0 0 0 1px #0001,0 24px 60px #30200e30}
.win>.bar{height:36px;display:flex;align-items:center;padding-left:14px;background:#f3f4f7}
.dots{width:10px;height:10px;border-radius:50%;background:#ff5f57;box-shadow:16px 0 #febc2e,32px 0 #28c840}
.phone{width:280px;aspect-ratio:9/19.5;border:10px solid #111;border-radius:44px;overflow:clip;background:#fff}
```
**Perf:** negligible. **Cannot:** lit, angled or hand-held devices (that is a render, recipe 12, or a user photo). A flat frame reads dated if it is the only idea.

### 4. Sky as a CSS ramp with value zones (RAN: capture.py contrast, desktop fold)
**When:** ART-004 is satisfied (`sky_reason` written). The ramp is deep and saturated at the top, pale and less chromatic at the horizon, hue drifting a little toward cyan as it lightens. Value zones: white type only where the zone's lightest decile is dark enough; otherwise dark ink or a local scrim.
```css
.hero{position:relative;overflow:clip;color:#fff;
 background:linear-gradient(180deg,oklch(.45 .17 255) 0%,oklch(.58 .15 245) 45%,oklch(.93 .04 235) 100%)}
.hero::before{content:"";position:absolute;inset:0;pointer-events:none;   /* copy-lane scrim */
 background:linear-gradient(180deg,oklch(.2 .03 260/.35),transparent 55%)}
.hero>*{position:relative}            /* content above the scrim */
```
**Contrast lane (A11Y-002, COLOR-007):** white on a surface of relative luminance Y has ratio 1.05/(Y+0.05): 4.5:1 needs Y 0.183 or less, 3:1 needs Y 0.30 or less; do not trust OKLCH L alone for blues, measure. Fix order: dark ink; move the text into the deep zone; local scrim (a 20 % navy scrim lifts #66b6f5 to 3:1, 43 % to 4.5:1: computed, per the contrast study); never a glow. **Observed here:** the same 64 px white H1 at y=516 (mid-ramp) measured worst-decile 2.36 and median 2.57 (fail, need 3.0); moved to y=96 under the deep zone it produced no contrast flag. H1 over sky: aim 4.5:1 (COLOR-007 SHOULD), 3:1 is the MUST floor.
Layout: edge-load atmosphere, keep the centre lane calm, release to near-white below the hero.
**Perf:** zero bytes. **Cannot:** clouds, photographic haze, a painted sky (F3 only).

### 5. Baked sky from a fragment shader (SPECIALIST: Edge, 0 console errors; F3)
**When:** a sky with cloud banks is justified and no licensed photo exists. Bake once, ship an image, state F3: soft cumulus with directional shading, no billow detail or photographic haze. Do not ship SVG `feTurbulence` clouds at hero size (cotton-wool look, re-rasterises on resize).
```glsl
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*n(p);p=p*2.03+vec2(7.1,3.7);a*=.5;}return s;}
// main: q=uv*vec2(R.x/R.y,1.)*2.4; d=fbm(q); l=fbm(q+vec2(.06,.09));
// dens=smoothstep(.5,.78,d+(1.-uv.y)*.34+abs(uv.x-.5)*.125-.1); shade=clamp((d-l)*5.+.62,0.,1.);
// col=mix(skyRamp, mix(vec3(.62,.72,.88),vec3(1.),shade), dens*(1.-smoothstep(.55,.95,uv.y)*.9));
```
Bake: `getContext('webgl',{preserveDrawingBuffer:true})`, draw once, `canvas.toBlob(b=>save(b),'image/webp',.8)` without the headline in the frame. **Perf:** the bake is one image (27 KB at 1440x900 in the study, synthetic). Live rendering needs recipe 13's guards. **Cannot:** crisp billow edges; the mirrored-bank look appears if you duplicate a bank to fill the other side.

### 6. Licensed photograph, art-directed (RAN conversions on a stand-in image)
**When:** a real photo exists (supplied or from sourcing-and-licensing.md). IMG-006: choose the crop for the text lane, one shared grade, a separate mobile crop.
```python
from PIL import Image, ImageEnhance
im = Image.open(src).convert("RGB")
def crop(im, ratio, cx=.5):
    w, h = im.size; nw = min(w, int(h*ratio)); nh = int(nw/ratio); x = int((w-nw)*cx)
    return im.crop((x, 0, x+nw, nh))
for tag, ratio, widths in (("d", 16/9, (1600, 2400)), ("m", 4/5, (800, 1200))):
    c = ImageEnhance.Color(crop(im, ratio)).enhance(.9)          # same grade on every photo
    for w in widths:
        r = c.resize((w, int(w/ratio)), Image.LANCZOS)
        r.save(f"hero-{tag}-{w}.webp", quality=78); r.save(f"hero-{tag}-{w}.avif", quality=55)
```
```html
<picture><source media="(max-width:700px)" type="image/avif" srcset="hero-m-800.avif 800w, hero-m-1200.avif 1200w">
 <source type="image/avif" srcset="hero-d-1600.avif 1600w, hero-d-2400.avif 2400w">
 <img src="hero-d-1600.webp" width="1600" height="900" fetchpriority="high" decoding="async" alt="" style="background:#8a7a68"></picture>
```
**Perf:** PERF-002 (one `fetchpriority="high"`, never `loading="lazy"` on the LCP image, a same-hue background paints first, 200 KB or less at the largest rendered size, provisional). Downscale 8K sources first. Then the text lane: recipe 4's scrim, measured. **Cannot:** make stock look specific; the same photos live on other sites. Record row and desktop and mobile variants.

### 7. Light, glow, bloom (RAN: capture.py, 0 flags)
**When:** a lit object, emissive blue, a spot of light with a job (ILLUS-002: focus, depth, emphasis). Static only; blur at or below 20 px, animated blur at or below 5 px (MOTION-013).
```css
.glow{position:absolute;left:50%;top:48%;width:640px;height:420px;translate:-50% 0;border-radius:50%;
 pointer-events:none;background:radial-gradient(closest-side,oklch(.95 .06 75/.55),transparent);   /* hue 75 warm; 230 for cool */
 filter:blur(24px);mix-blend-mode:screen}
.hero>:not(.glow){position:relative;z-index:1}     /* a plain .hero>* rule would make .glow relative and push the layout */
.rim{box-shadow:inset 0 1px 0 #fff9,0 14px 30px #5a3c2a2e}         /* edge light on a surface */
```
**Perf:** one blurred layer is cheap; blur cost scales with area; do not stack full-screen layers. **Cannot:** real bloom or volumetric light (needs a render). Keep it out of the copy lane or re-measure contrast (A11Y-002). A beam at 5 % white with no job is deleted (ILLUS-002).

### 8. Grain and grid paper (RAN: renders, no console errors)
**When:** tactility on a gradient or CTA band; a drafting canvas with a metaphor (grid). Grain 4 to 8 % over the gradient only, never on text, never animated; grid hairlines about 3 % darker than the field with a job (callout alignment, canvas metaphor), not on a sky as decoration.
```css
.grain::after{content:"";position:absolute;inset:0;pointer-events:none;
 background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.06'/%3E%3C/svg%3E")}
.paper{background:linear-gradient(#0001 1px,transparent 1px) 0 0/25px 25px,
 linear-gradient(90deg,#0001 1px,transparent 1px) 0 0/25px 25px,#f6f5f0}
```
**Perf:** a 200 px tile rasterises once (no full-area filter, no re-filter on resize). **Cannot:** film grain that moves; a 25 px grid has no meaning unless the page is a canvas. Measure that text over either still passes A11Y-002.

### 9. SVG icon and illustration system from one grid (UNTESTED; sprite sizes from the pixel recipe's node run)
**When:** icons (ILLUS-001) and flat vignettes. One family (Lucide, Phosphor, Heroicons: licence notice kept), one stroke, one chip; illustrations share a grid (24 or 48), stroke, cap rule, a 4 to 6 colour palette in CSS variables, and one light direction (shadow shapes always lower right).
```html
<svg hidden><symbol id="i-bolt" viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></symbol></svg>
<svg class="ic" aria-hidden="true"><use href="#i-bolt"/></svg>
```
```css
:root{--ill-1:#d9774b;--ill-2:#e9b88f;--ill-3:#fbf1e4;--ill-ink:#2b2420}   /* warm; retint = four values */
.ic{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
```
**Perf:** inline SVG, bytes. **Cannot:** painterly art, expressive characters, 3D-style emoji tiles (supply or substitute with a CSS tile plus flat glyph, F3). Check: one `stroke-width` value across icons, a licence file in the repo.

### 10. Pixel world and sprite cast from one grid and palette (RAN: generator and dithered sky)
**When:** Playful World archetype whose whole page is pixel (ILLUS-003: at least three variants from one grid, used in at least two roles). Do not drop pixel art into a photo-led page.
```js
// node sprite.mjs > bot.svg : an ASCII map plus one palette becomes SVG rects
const pal={a:'#4a2a1b',b:'#e0904a',c:'#fff'};
const rows=['..aaaa..','.abbbba.','abcbbcba','abbbbbba','.abbbba.','..a..a..'];
const r=rows.flatMap((row,y)=>[...row].map((k,x)=>k==='.'?'':`<rect x="${x}" y="${y}" width="1" height="1" fill="${pal[k]}"/>`)).join('');
console.log(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 6" shape-rendering="crispEdges">${r}</svg>`);
```
Scene base (dithered ramp, then add hills, clouds and sprites on the same grid): 
```python
from PIL import Image
B=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
PAL=[(58,32,24),(140,76,40),(224,150,84),(250,226,196)]   # warm dusk; swap four tuples to retint
W,H=320,120; im=Image.new("RGB",(W,H))
for y in range(H):
    for x in range(W):
        t=y/H*3+(B[y%4][x%4]-7.5)/16; im.putpixel((x,y),PAL[max(0,min(3,round(t)))])
im.resize((W*4,H*4),Image.NEAREST).save("sky.png",optimize=True)
```
Display with `image-rendering:pixelated`; lossless PNG or WebP only. **Perf:** a 1280x480 ramp is 4 KB here (flat colour, synthetic). **Cannot:** the sprite cast and detail of a hand-drawn world (F3); painterly scenes.

### 11. CSS 3D glass wall (SPECIALIST; 3D-002; F3)
**When:** frosted tiles, no render available, a visible backdrop exists (the blur needs something behind it). Few blurred surfaces; report F3: flat, no thickness, refraction or caustics.
```css
.wall{transform-style:preserve-3d;transform:rotateY(-24deg) rotateX(6deg)}
.t{background:linear-gradient(135deg,#fffc,#f5e3cd40);border:1px solid #ffffffe6;backdrop-filter:blur(8px);
 box-shadow:inset 0 0 18px #ffffffb3,0 14px 30px #5a3c2a2e}
@supports not (backdrop-filter:blur(1px)){.t{background:#eef3fa}}
```
**Perf:** blur cost grows with area; test at 390 and under CPU throttling; see SURF-004 for reduced-transparency and forced-colours handling. **Cannot:** real glass. For thickness, render (recipe 12).

### 12. Blender headless render to WebP (RAN here: Blender 2.90, about 9.5 s wall time at 960x540, 32 samples; F2-F3)
**When:** a hero object, glass tile or device where CSS is too flat, and Blender is installed (probe first; it was found on the research machine only). Command: `blender.exe -b -P scene.py -- out.png`. Textures and HDRIs only from CC0 sources with provenance rows. Default colours are warm neutral (corpus bias, see Core idea); retint by editing `TINT`, the world triple and the backdrop triple.
```python
import bpy, math, sys
out = sys.argv[sys.argv.index("--") + 1]
TINT = (1.0, .93, .82, 1)        # glass tint; retint = these three triples only (TINT, world, backdrop)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 32; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 960, 540; sc.render.filepath = out
sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True
sc.world.node_tree.nodes['Background'].inputs[0].default_value = (.97, .95, .91, 1)
m = bpy.data.materials.new('glass'); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
p.inputs['Base Color'].default_value = TINT; p.inputs['Transmission'].default_value = .95; p.inputs['Roughness'].default_value = .12
bg = bpy.data.materials.new('bg'); bg.use_nodes = True; bg.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.72, .30, .16, 1)
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 4, 0), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(bg)   # saturated backdrop: glass on a flat world reads grey
bpy.ops.mesh.primitive_cube_add(size=1.6); o = bpy.context.object; o.data.materials.append(m)
b = o.modifiers.new('bevel', 'BEVEL'); b.width = .08; b.segments = 4; o.rotation_euler = (.35, .44, 0)
bpy.ops.object.light_add(type='AREA', location=(-3, -5, 5)); bpy.context.object.data.energy = 900
bpy.ops.object.camera_add(location=(3, -6, 2.5)); cam = sc.camera = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = o; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
bpy.ops.render.render(write_still=True)
```
Convert: `python -c "from PIL import Image;Image.open('out.png').convert('RGB').save('out.webp',quality=80)"` (and `.avif`, quality 60). Observed with the warm values: 562 KB PNG became 4.5 KB WebP (smooth synthetic scene; not a budget basis); the render showed a warm clear cube on a terracotta backdrop, not grey. **Lessons:** a Track To constraint keeps the object in frame (a hand-set camera cropped the object in the first try); glass on a flat world reads grey, so put a saturated object or gradient behind it (the 30-unit backdrop plane fills the frame edge; a 14-unit one left a bare strip). Blender 2.90 prints harmless `id_us_min` ID-user errors at startup; the render still writes. Input names in 2.90 (`Transmission`, `Specular`) are renamed in Blender 4.x: check the version. For compositing set `sc.render.film_transparent=True` and save RGBA PNG. **Cannot:** cloth, caustic-grade realism or people from primitives (F2-F3 ceiling). This script has no metal: a metal object needs `Metallic` 1 and a studio HDRI or area lights to reflect (recipe 17 does it in three.js, not tested in Blender). Disclose the render's fidelity and keep the script in the repo (3D-005).

### 13. Real-time three.js object with PBR, environment light and a poster (UNTESTED generic skeleton; the metal case is recipe 17, which ran)
**When:** the visitor must rotate or drag it (3D-001). Otherwise bake it (recipe 12). Pin the version (`npm i three@<x.y.z>`, or a CDN URL with the exact version as in recipe 17; never an unpinned import); verify the `addons` path against the pinned release. For a metal or jewellery object use recipe 17: `RoomEnvironment` plus a coloured clearcoat material reads as plastic.
```js
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
const el = document.querySelector('#stage'), canvas = el.querySelector('canvas');
const r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
r.setPixelRatio(Math.min(devicePixelRatio, 2)); r.toneMapping = THREE.ACESFilmicToneMapping;
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(30, 1, .1, 50); cam.position.z = 6;
scene.environment = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture;   // PBR needs light to reflect
const mesh = new THREE.Mesh(new THREE.TorusKnotGeometry(1, .34, 160, 24),
  new THREE.MeshPhysicalMaterial({ color: 0xd9a066, roughness: .2, clearcoat: 1 }));   // warm default; plastic-like by design
scene.add(mesh);
const size = () => { const w = el.clientWidth, h = el.clientHeight; r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); };
addEventListener('resize', size); size();
let on = false;
const frame = () => { if (!on) return; mesh.rotation.y += .004; r.render(scene, cam); requestAnimationFrame(frame); };
new IntersectionObserver(([e]) => { const was = on; on = e.isIntersecting; if (on && !was) frame(); }).observe(el);
r.render(scene, cam); canvas.hidden = false;                      // first frame replaces the poster
if (matchMedia('(prefers-reduced-motion: reduce)').matches) on = false;   // still frame only
```
```html
<div id="stage" style="aspect-ratio:16/10;background:url(stage-poster.webp) center/cover"><canvas hidden></canvas></div>
```
Load this module with `import()` when `#stage` nears the viewport (IMPL-005, MOTION-011); on `try/catch` failure or no WebGL the poster stays. The poster is a baked render of the same scene, not a flat slab. **Perf:** bundle size and GPU per frame NOT measured; DPR capped at 2, paused offscreen. **Cannot:** premium materials from a primitive; glass transmission is costly (a Blender render does it better). React Three Fiber adds the same cost plus React; use it only inside a React app.

### 14. Video with poster and a mobile source (RAN: ffmpeg encodes; markup UNTESTED in a browser)
**When:** a screen recording of the real product, a rendered turntable, an ambient loop (PERF-004; behaviour per MOTION-011, MOTION-012). The poster is the first frame of the real stage.
```bash
ffmpeg -i in.mp4 -an -c:v libx264 -preset slow -crf 28 -pix_fmt yuv420p -movflags +faststart hero.mp4
ffmpeg -i hero.mp4 -vf scale=-2:540 -an -c:v libx264 -crf 30 -pix_fmt yuv420p -movflags +faststart hero-m.mp4
ffmpeg -i hero.mp4 -c:v libvpx-vp9 -crf 36 -b:v 0 -an hero.webm
ffmpeg -i hero.mp4 -frames:v 1 poster.png      # then convert to AVIF/WebP
```
```html
<video autoplay muted loop playsinline preload="metadata" poster="poster.avif" width="1600" height="1000">
 <source src="hero-m.mp4" media="(max-width:700px)" type="video/mp4">
 <source src="hero.webm" type="video/webm"><source src="hero.mp4" type="video/mp4"></video>
```
**Perf:** ffmpeg ran: a 3 s loop of a still encoded to 10 KB MP4, 8 KB mobile, 5 KB WebM (static input; not a weight guide, real footage is far heavier). Loops longer than 5 s need a pause control (MOTION-012); under reduced motion show the poster. **Cannot:** exist without source footage; never invent product footage.

### 15. Rive or Lottie behind a poster (UNTESTED; IMPL-005, MOTION-011)
**When:** a small vector animation CSS cannot do. Licence row and credit first (Rive community CC BY). The poster `<img>` is a finished still, the runtime loads on approach.
```js
const box = document.querySelector('[data-lottie]');            // contains <img src="poster.webp" alt="">
const io = new IntersectionObserver(async ([e]) => {
  if (!e.isIntersecting) return; io.disconnect();
  const { default: lottie } = await import('lottie-web');         // MIT, pinned version
  const a = lottie.loadAnimation({ container: box, path: box.dataset.src, renderer: 'svg', loop: true,
    autoplay: !matchMedia('(prefers-reduced-motion: reduce)').matches });
  a.addEventListener('DOMLoaded', () => box.querySelector('img')?.remove());
}, { rootMargin: '200px' }); io.observe(box);
```
Rive: `new Rive({ src, canvas, autoplay, onLoad })` from `@rive-app/canvas`, same wrapper. **Perf:** runtime size not measured; lazy. **Cannot:** author `.riv` without the Rive editor; hand-written Lottie JSON is costly. No runtime for motion CSS can do.

### 16. Slot for a missing asset (ART-007; UNTESTED)
**When:** a needed asset cannot be sourced or built at the intended quality. Layout must not move when the real file arrives.
```html
<div data-asset-slot="hero-sky" data-placeholder style="aspect-ratio:16/9;background:#8a7a68"></div>
```
Provenance row `placeholder: true`. Report line: "Hero sky: baked cloud render, F3 (soft cumulus; lacks photographic billow and haze). Slot `hero-sky`, 16:9, same-hue fallback. To close the gap: supply a photo or approve a licensed source." **Cannot:** replace the disclosure; a code comment alone fails ART-007.

### 17. Jewellery-grade metal object in three.js: ring, three finishes, poster without Blender (RAN: three 0.170.0 from jsDelivr, headless Chrome via capture.py; grade F3, see below)
**When:** a metal product (ring, watch case, hardware) is the hero and Blender is absent or the visitor may turn it. Metal only looks like metal against a high-contrast environment: `metalness 1`, a dark room with bright rectangular panels, never a uniform or blue-grey fill. Pin the version in the URL; `three/addons/` paths and `anisotropy` (r153+) checked against 0.170.0 only.
```html
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js"}}</script>
```
```js
import * as THREE from 'three';
// F0 in linear sRGB; polished = low roughness, brushed = roughness plus a streaked roughnessMap
export const FINISHES = {
  titanium: { f0: [.62, .58, .54], roughness: .30, grain: .16 },   // natural titanium, brushed
  graphite: { f0: [.20, .205, .22], roughness: .24, grain: .10 },  // graphite, satin
  gold:     { f0: [.93, .70, .40], roughness: .10, grain: 0 } };   // sand gold, polished
export function bandGeometry({ inner = 8.6, width = 6, thick = 2.3, dome = .28, n = 6, pts = 220, seg = 256 } = {}) {
  const cx = inner + thick / 2, a = thick / 2, b = width / 2, p = [], sg = v => Math.sign(v) * Math.abs(v) ** (2 / n);
  for (let i = 0; i <= pts; i++) {                                 // superellipse section, clockwise = outward normals
    const t = -(i / pts) * Math.PI * 2, c = Math.cos(t), y = b * sg(Math.sin(t));
    p.push(new THREE.Vector2(cx + a * sg(c) + (c >= 0 ? 1 : -1) * dome * (1 - (y / b) ** 2), y));   // comfort-fit: domed outside and inside
  } return new THREE.LatheGeometry(p, seg); }
export function studioEnvironment(renderer) {                      // softboxes baked through PMREM: no HDR download
  const s = new THREE.Scene(), ramp = (() => { const c = document.createElement('canvas'); c.width = 4; c.height = 256; const g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 256);
    gr.addColorStop(0, '#fff'); gr.addColorStop(1, '#3a3a3a'); g.fillStyle = gr; g.fillRect(0, 0, 4, 256); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  s.add(new THREE.Mesh(new THREE.BoxGeometry(40, 30, 40), new THREE.MeshBasicMaterial({ color: new THREE.Color(.16, .155, .15), side: THREE.BackSide })));
  const panel = (w, h, pos, k, tint = [1, 1, 1], map = null) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h),
    new THREE.MeshBasicMaterial({ color: new THREE.Color(tint[0] * k, tint[1] * k, tint[2] * k), map, side: THREE.DoubleSide })); m.position.set(...pos); m.lookAt(0, 0, 0); s.add(m); };
  panel(14, 10, [0, 11, 2], 4.5, [1, 1, 1], ramp);  panel(2.2, 16, [-12, 1, 3], 8, [1, 1, 1], ramp);    // key above, left strip
  panel(2.2, 16, [12, 1, -2], 5, [1, .93, .86], ramp);  panel(16, 3, [0, -4, 11], 1.4, [1, .95, .9]);    // warm right strip, low fill card
  panel(10, 6, [0, 2, -14], 1);                                    // back panel for edge light
  const pm = new THREE.PMREMGenerator(renderer), tex = pm.fromScene(s, .02).texture; pm.dispose(); return tex; }
export function brushMap(base, spread) {                           // rows constant around the band, random across it; read as roughness
  const c = document.createElement('canvas'); c.width = 4; c.height = 1024; const g = c.getContext('2d');
  for (let y = 0; y < 1024; y++) { const v = Math.max(0, Math.min(1, 1 + (Math.random() - .5) * 2 * spread / base)) * 255 | 0; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(0, y, 4, 1); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; }
export function mountRing(el, { finish = 'titanium', animate = true, dist = 78 } = {}) {   // el holds <canvas hidden>; dist 66 fills a hero stage
  const r = new THREE.WebGLRenderer({ canvas: el.querySelector('canvas'), antialias: true, alpha: true }), f = FINISHES[finish];
  r.setPixelRatio(Math.min(devicePixelRatio, 2)); r.toneMapping = THREE.NeutralToneMapping;   // ACES shifts gold toward orange-grey
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(24, 1, 1, 200); cam.position.set(0, dist * .05, dist); cam.lookAt(0, 0, 0);
  scene.environment = studioEnvironment(r);
  const mat = new THREE.MeshPhysicalMaterial({ metalness: 1, roughness: f.roughness }); mat.color.setRGB(...f.f0, THREE.LinearSRGBColorSpace);
  if (f.grain) mat.roughnessMap = brushMap(f.roughness, f.grain);
  const ring = new THREE.Mesh(bandGeometry(), mat); ring.rotation.x = Math.PI / 2;               // axis toward the camera
  const pivot = new THREE.Group(); pivot.rotation.y = .95; pivot.add(ring);                      // turntable axis, 3/4 view
  const tilt = new THREE.Group(); tilt.rotation.x = .28; tilt.add(pivot); scene.add(tilt);
  const size = () => { r.setSize(el.clientWidth, el.clientHeight, false); cam.aspect = el.clientWidth / el.clientHeight; cam.updateProjectionMatrix(); r.render(scene, cam); };
  new ResizeObserver(size).observe(el); size(); el.querySelector('canvas').hidden = false;
  let on = false; const frame = () => { if (!on) return; pivot.rotation.y += .0035; r.render(scene, cam); requestAnimationFrame(frame); };
  if (animate && !matchMedia('(prefers-reduced-motion: reduce)').matches)                         // turntable only when motion is allowed, paused offscreen
    new IntersectionObserver(([e]) => { const was = on; on = e.isIntersecting; if (on && !was) frame(); }).observe(el);
  return { renderer: r, scene, cam, ring, pivot, mat }; }
```
Wrap `<div id="stage" style="background:url(poster.webp) center/cover"><canvas hidden></canvas></div>`; load the module through `import()` near the viewport (recipe 13 guards: `try/catch`, no WebGL keeps the poster).
**Poster without Blender:** `python <skill>/killer-landing/scripts/capture.py page.html out --viewports desktop --frames ""`, then `Image.open('out/desktop-fold.jpg').crop((200,0,1240,900)).save('poster.webp',quality=80)`. Observed: a 1040x900 hero poster of the titanium ring is 21 KB WebP; capture.py reports 210 KB initial-load transfer for the page, nearly all the CDN-compressed three.js module (cache disabled, no throttling). The desktop capture is 1x; a retina slot needs a larger stage or the mobile viewport (2x): NOT MEASURED. **Tests:** `--reduced-motion` left the pivot at 0.95 rad; with motion it read 2.89 rad after 1.5 s (`--eval`).
**Findings:** `anisotropy` on a LatheGeometry in 0.170.0 produced stepped bands across the band (headless software GL; not re-tried on a GPU), so the brushed finish uses the streaked roughness map above. A uniform dark room with one softbox gave a black or foggy ring; panels with a falloff ramp and a lit room (0.16) fixed it. Gold held its colour under Neutral tone mapping.
**Honest fidelity (my own captures, contact sheet `evidence/recipe17-ring-fold.jpg`, hero poster `ring/poster.webp`): F3.** Polished sand gold at 250 px is the most convincing: readable rim highlights, soft strips, a believable comfort-fit profile. At 1000 px the titanium reads as brushed metal but not as jewellery: reflections have hard rectangular edges, the outer wall is a flat grey, there is no micro-scratch, edge chamfer wear, contact shadow, engraving or caustic, and the profile is a mathematical superellipse. F2 needs a Blender render with a real studio HDRI, or a supplied product photo. Disclose F3 (ART-007); do not call it a product photograph.
**Fallback, F3 at icon size and F4 at hero size (RAN, `ring/outfb/desktop-fold.jpg`):** a flat conic-gradient annulus.
```css
.ring{aspect-ratio:1;border-radius:50%;--w:22%;background:conic-gradient(from 200deg,#8d857b,#efe8db 12%,#5f5951 30%,#d3c9b8 46%,#8d857b 58%,#efe8db 72%,#5f5951 88%,#8d857b);
 mask:radial-gradient(closest-side,transparent calc(100% - var(--w)),#000 calc(100% - var(--w) + 1px));filter:drop-shadow(0 18px 24px #0008)}
```
Acceptable at 140 px or less as a glyph or list marker, or as the no-WebGL fallback under a poster at small size: it reads as a metal washer. It is the CSS orb trap (ANTI-003) the moment it stands in for the product at hero size: no thickness, no perspective, no profile. **Perf:** 210 KB first load with three.js, GPU per frame NOT measured. **Cannot:** engraving, gemstones (refraction is a different, costly material), people wearing it.

### 18. Vector character with state variants from custom properties (RAN: capture.py, 4 states at 220 px and 48 px; F3)
**When:** a consumer app needs a mascot that reacts to product state (Playful World, onboarding, empty states). One grid (64), one stroke (2.5, round caps), one palette, five primitives (pot trapezoid, stem path, leaf path mirrored, ellipse eyes, one mouth arc) plus a state prop (sparkle, drop, cross). States change custom properties only: leaf angle, bend, scale, leaf colour, eye openness, mouth `scaleY` (1 smile, 0 flat, negative frown), blush.
```html
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="pip" viewBox="0 0 64 64">
 <g class="plant"><path class="nofill" d="M32 35C32 29 32 25 32 20"/>
  <path class="fill-leaf leaf-r" d="M0 0C6-1 15-4 17-14C8-15 1-9 0 0Z"/><path class="fill-leaf leaf-l" d="M0 0C6-1 15-4 17-14C8-15 1-9 0 0Z"/></g>
 <path class="fill-pot" d="M13.5 35.5h37l-1.5 5h-34z"/><path class="fill-pot" d="M16.5 40.5h31l-2.4 16.2a3 3 0 0 1-3 2.5H21.9a3 3 0 0 1-3-2.5z"/>
 <ellipse class="ink eye" cx="26" cy="47.5" rx="2" ry="2.6"/><ellipse class="ink eye" cx="38" cy="47.5" rx="2" ry="2.6"/>
 <circle class="cheek" cx="22.2" cy="52" r="2.6"/><circle class="cheek" cx="41.8" cy="52" r="2.6"/><path class="nofill mouth" d="M29 51.5q3 3.4 6 0"/>
 <path class="nofill extra-a" d="M52 12v7M48.5 15.5h7"/><path class="nofill extra-b" d="M52 10c2.4 3.4 3.6 5.4 3.6 7.2a3.6 3.6 0 0 1-7.2 0c0-1.8 1.2-3.8 3.6-7.2z"/>
 <path class="nofill extra-c" d="M9 20h6M12 17v6" transform="rotate(45 12 20)"/></symbol></svg>
<div data-state="thirsty"><svg viewBox="0 0 64 64" role="img" aria-label="Pip, thirsty"><use href="#pip"/></svg></div>
```
```css
#pip *{stroke:var(--ink);stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}     /* never ".pip *": see Failure modes */
#pip .fill-pot{fill:var(--pot)} #pip .fill-leaf{fill:var(--leaf)} #pip .nofill{fill:none} #pip .ink{fill:var(--ink);stroke:none} #pip .cheek{fill:var(--blush);stroke:none;opacity:var(--blushA)}
#pip .plant{transform-origin:32px 34px;transform:rotate(var(--bend)) scale(var(--grow))}
#pip .leaf-r{transform:translate(32px,22px) rotate(var(--lr))} #pip .leaf-l{transform:translate(32px,24px) scaleX(-1) rotate(var(--ll)) scale(.86)}   /* left leaf smaller: asymmetry */
#pip .eye,#pip .mouth{transform-box:fill-box;transform-origin:center} #pip .eye{transform:scaleY(var(--eye))} #pip .mouth{transform:scaleY(var(--smile))}
#pip .extra-a{opacity:var(--sparkle,0)} #pip .extra-b{opacity:var(--drop,0)} #pip .extra-c{opacity:var(--cross,0)}
:root{--ink:#2b2420;--pot:#d9774b;--blush:#f08f7a}
[data-state=thriving]{--leaf:#79b857;--bend:0deg;--grow:1;--lr:-38deg;--ll:-30deg;--eye:1;--smile:1;--blushA:.9;--sparkle:1}
[data-state=thirsty]{--leaf:#9cbf5a;--bend:7deg;--grow:.96;--lr:4deg;--ll:12deg;--eye:.75;--smile:-.45;--blushA:.35;--drop:1}
[data-state=unwell]{--leaf:#cdb25a;--bend:16deg;--grow:.92;--lr:62deg;--ll:70deg;--eye:.12;--smile:-.8;--blushA:0;--cross:1}
[data-state=new]{--leaf:#9ad07a;--bend:-4deg;--grow:.62;--lr:-55deg;--ll:-40deg;--eye:1;--smile:.7;--blushA:.9}
```
Observed (`evidence/recipe18-pip-fold.jpg`): thriving, thirsty, unwell and a "new" sprout (`--grow:.62`) differ at a glance, also at 48 px. **Why it avoids clip-art:** state is carried by posture (bend, leaf angle) and eyes before props, one leaf is smaller, blush drops with health, and every state shares the same outline. **Cannot:** be painterly or animate through custom properties for free (add CSS `transition` on the three transforms, gated by reduced motion, to tween states); a first draft with `.pip *` selectors rendered black fills. It is a polished flat pot-plant in the common kawaii mould: F3, recognisable genre, not a commissioned character. A brand that needs a distinctive character commissions art (ART-007 disclosure).

### 19. Spec-sheet drawing of a device with no photos (RAN: capture.py desktop and mobile; F3)
**When:** a hardware or device product has no photographs and no render (an e-paper writing tablet), Swiss/Blueprint or Night Stage archetype. Orthographic front and side views at one scale from a few helpers, dimension lines, numbered callouts, one section detail and a title block. State "illustrative dimensions" unless the user supplied real ones (ANTI-006): the numbers below were invented for the test.
**What makes it read as engineered:** three line weights only (object 1.6, detail 0.9, dimension, extension, leader and centre lines 0.5 to 0.6, all `vector-effect:non-scaling-stroke`); dash-dot centrelines, dashed hidden lines, dotted projection lines between views; monospace uppercase labels with tabular numerals at 11 to 12 px; one accent (callouts only) on warm paper; a title block with scale, units and a drawing number; arrowed dimension lines whose text sits above the line.
```python
K = 2.2                                           # px per mm, same for every view
def dim_h(x1, x2, y, txt, ext=(None, None)):      # extension lines, arrowed line (marker "ar"), text above
    for x, e in zip((x1, x2), ext):
        if e is not None: add(f'<path class="ext" d="M{x} {e}V{y+6}"/>')
    add(f'<path class="dim" d="M{x1} {y}H{x2}" marker-start="url(#ar)" marker-end="url(#ar)"/>')
    add(f'<text class="num" x="{(x1+x2)/2}" y="{y-6}" text-anchor="middle">{txt}</text>')
def call(n, px, py, tx, ty, label):               # dot on the part, leader, numbered ring, label
    add(f'<circle class="dot" cx="{px}" cy="{py}" r="2.4"/><path class="lead" d="M{px} {py}L{tx} {ty}"/><circle class="ring" cx="{tx}" cy="{ty}" r="9"/>'
        f'<text class="cn" x="{tx}" y="{ty+3.6}" text-anchor="middle">{n}</text><text class="lbl" x="{tx+15}" y="{ty+4}">{label}</text>')
# front view: <rect rx=9*K>, active area inset 9 mm, dashed EPD edge inset 12 mm; side view: <rect width=5.8*K>; detail A at 20:1 as stacked rects
```
```css
svg{--paper:#f3f0e8;--ink:#1c2631;--accent:#c4412b}
.obj{fill:#fbfaf6;stroke:var(--ink);stroke-width:1.6;vector-effect:non-scaling-stroke}
.dim,.ext,.lead{fill:none;stroke:var(--ink);stroke-width:.6;vector-effect:non-scaling-stroke} .cl{stroke-dasharray:14 3 2 3;stroke-width:.5}
text{font-family:"IBM Plex Mono",ui-monospace,Consolas,monospace;fill:var(--ink);letter-spacing:.02em} .num{font-size:11px;font-variant-numeric:tabular-nums} .lbl{font-size:12px;text-transform:uppercase;letter-spacing:.08em}
```
Observed (`evidence/recipe19-spec-fold.jpg`): reads as a drawing sheet, not an icon; first layout collided the detail with the side view and a leader crossed the labels, fixed by moving the detail into the free column and dropping the leader (circle letter `A` matches the detail title, as on real drawings). **Mobile (`out3/mobile-fold.jpg`):** at 390 px the sheet scales to about 4 px type: wrap the SVG in `overflow-x:auto` with `min-width:900px` or crop a separate front-view-only viewBox for mobile. Add `role="img"` with an `aria-label` that names the views, callouts and dimensions, and put the callout list in HTML text if it is content. **Cannot:** show real surface finish, light or feel; it explains the object and says nothing about how it looks in the hand. IBM Plex Mono was not loaded in the test, the fallback stack rendered; self-host the font if the exact face matters.

## Failure modes
| Failure | Fix |
|---|---|
| H1 over mid-ramp sky fails (2.36 observed) | recipe 4 fix order, remeasure |
| `.hero>*{position:relative}` pushes the glow into the layout | `:not(.glow)` (recipe 7) |
| Hand-set Blender camera crops the object | Track To constraint (recipe 12) |
| Glass looks grey on a flat world | something saturated behind it |
| Hero photo `loading="lazy"` | PERF-002 |
| Blur layers everywhere, janky mobile | fewer, smaller, static; test at 390 |
| Autoplay loop with no pause or poster | recipe 14 |
| Unpinned CDN import of three.js | pin; lazy `import()` |
| Metal ring reads as plastic or grey slab | recipe 17: metalness 1, softbox environment with bright panels against a dark room, never a flat or uniform env |
| Anisotropic highlight bands on a LatheGeometry (three 0.170.0, headless) | brushed look from a streaked roughness map instead (recipe 17) |
| SVG `<symbol>` styled by `.parent *` selectors shows black fills | style the symbol by its own ids and classes; pass state in through inherited custom properties (recipe 18) |
| Spec-sheet text unreadable at 390 px | do not shrink the whole sheet; scroll horizontally or crop to the front view (recipe 19) |

## Checks
- capture.py desktop and mobile: `contrast[].worst` passes under every hero line, h1Count 1, no overflow, no layout shift, hero priority fields, no console errors.
- `--reduced-motion` and `--no-js` captures show the poster or still (MOTION-011).
- DOM check of mocks per A11Y-008; mock text 11 px or more (IMG-002).
- Computed rotations 12 degrees or less (IMG-003); grain 8 % or less, no grain over text (ILLUS-004).
- Provenance rows complete, including script paths for renders (IMG-004, 3D-005).
- Recipe 17: capture shows the ring on desktop; `--reduced-motion` leaves the pivot rotation unchanged (measured 0.95 rad static against 2.89 after 1.5 s with motion); poster present before the module loads.
- Recipe 18: one `stroke-width` in the symbol; every state differs in at least two of eyes, mouth, leaf angle, leaf colour; check at 48 px.
- Recipe 19: three line weights only; text 11 px or more at the sheet's native width; every callout number has a label.
- UNRESOLVED: mobile GPU and battery cost of blur, shader and WebGL surfaces; a throttled or real-device capture would settle it. One local mobile capture of the test page reported a lab LCP of 24 s (cause not isolated, possibly browser contention from an earlier timed-out run); not re-measured.
