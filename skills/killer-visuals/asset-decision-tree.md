# Asset decision tree
> **Read when:** choosing how each important visual is produced (real, built, sourced, rendered, or disclosed as missing). **Rules:** ART-001, ART-002, ART-003, ART-004, ART-007; IMG-001, IMG-003; ILLUS-002; 3D-001 to 3D-005; ANTI-003, ANTI-005, ANTI-006. **Evidence:** ../killer-landing/references-db/research/assets.md (sections 1-3, 5-7, 9, 10).

## Core idea
Choose the method by the asset's job, then by honesty: real material beats built material beats licensed material beats a disclosed approximation. The strongest corpus pages hold one medium and one light across every asset; the budget is secondary (REF-018 pixel everywhere, REF-015 chrome on grey, REF-001 ice glass in studio light). Corpus bias: 28 independent curated software and app pages, centred, blue, glassy; counts below describe that gallery, not what makes a page work.

Fidelity scale (study s.2): **F1** indistinguishable from the reference class at 1x; **F2** convincing, a trained eye sees the difference; **F3** recognisable approximation, simplification visible; **F4** placeholder. Anything below F2 is disclosed (ART-007).

## Decisions

### 1. Probe the environment first (30 seconds)
| Probe | Command | Opens |
|---|---|---|
| Blender | `"C:/Program Files/Blender Foundation/Blender 2.90/blender.exe" --version` (or `where blender`) | offline renders (3D-005). Found on the research machine only; absent elsewhere until checked |
| ffmpeg | `ffmpeg -version` | MP4/WebM loops, frame encoding |
| Pillow + WebP/AVIF | `python -c "from PIL import features as f;print(f.check('webp'),f.check('avif'))"` | grade, crop, convert |
| Node | `node -v` | SVG/sprite generators |
| Image generator | assume NONE (survey: no working generator) | painterly, photoreal, characters, lifestyle, hand-in-phone are out unless the user supplies them |

### 2. Five-field art direction (ART-001, MUST), before any asset
One sentence each in the ledger; every asset row cites how it fits (`art_direction_fit`).
`art_direction: {light: "soft top-left, low contrast", material: "frosted glass + matte paper", era: "3D render + flat UI", palette: "ice #eef3fa, one royal blue #0a3fff", camera: "three-quarter, 20 deg"}`
A typographic page may set material and camera to "none", never light and palette. Check across assets: the same light direction, one non-UI medium (ART-003: at most 1, or 2 with a written shared treatment: same grade, palette family, light, grain).

### 3. Essential vs decorative
| Test | Essential | Decorative |
|---|---|---|
| Delete it | the identity or the product explanation changes | hierarchy, depth and metaphor unchanged (ILLUS-002: delete it) |
| Swap test (ART-002) | hero with wordmark and headline masked serves at most one category | serves three other categories unchanged |
| If missing | stop, ask for real material, then build honestly or disclose (ART-007) | remove |
Corpus: 78 of 126 asset entries were marked essential (62 %, curated gallery). Never substitute an essential asset silently: a gradient for a 3D product, a mock for a photograph (ANTI-006). A decorative asset needs a one-line job (metaphor, depth, guidance, emphasis, tactility); a maximalist or retro archetype states its world as the job.

### 4. Need to best method to fallback
| Need | Best | Fallback 1 | Fallback 2 |
|---|---|---|---|
| Product visual, real material exists | user screenshots or recording, framed on an image plane (F1) | HTML rebuild of one panel beside it | none |
| Product visual, none | HTML-built UI with specific sample data, staged (F2) | same in a CSS device frame | floating rotated product cards (F2) |
| Physical device, no photos, no render | user photo or supplier render | orthographic spec-sheet drawing in SVG with dimensions and callouts (F3), recipe 19, labelled illustrative | CSS device frame (F3) |
| Device in hand | user photo | CSS phone, no hand (F3) | cropped HTML phone at the fold |
| Hero atmosphere with a sky reason (ART-004) | licensed photo, graded, with a text lane (F1) | baked WebGL sky (F3) | CSS ramp plus grain (F3) |
| Hero atmosphere without one | gradient mesh plus grain, or paper/grid canvas with a metaphor (F2) | flat field plus one object | typographic hero (TYPO-019) |
| Focal 3D object (glass, matte, plastic) | Blender render to AVIF/WebP (F2-F3), recipe 12 | CSS 3D glass (F3), recipe 11 | flat vector object plus grain (F3) |
| Metal or jewellery object (ring, watch, hardware) | user product photo (F1), else Blender with a metal material and a studio HDRI (F2, not run here) | three.js metal ring with softbox environment and a captured WebP poster (F3), recipe 17 | SVG or CSS conic ring: glyph size only (F3 at 140 px, F4 at hero size = CSS orb) |
| Interaction is the product (rotate, drag) | three.js, lazy, with a still | pre-rendered turntable video | image sequence on scroll |
| Icons | one family: Lucide, Phosphor or Heroicons (ILLUS-001) | hand SVG, same stroke | none |
| 3D-style icon tiles | user or licensed set | CSS glass tile plus flat glyph (F3) | none |
| Mascot / cast | user art | vector character from one grid with state variants (F3), recipe 18; or pixel sprites from one grid, recipe 10 | omit, never fake |
| Painted or photographic world | user art or licensed photo | pixel scene by code if the brand allows | omit |
| People, testimonials, logos | user-supplied, real | initials in a labelled mock | omit the section (COPY-007) |
| Texture | SVG noise grain, hairline grid with a job (ILLUS-004) | none | none |
| Charts, gauges | SVG | canvas | none |
| Short animation | CSS/SVG keyframes | Lottie/Rive file with licence and poster | MP4 loop |

### 5. Method sheet
| Method | Fidelity here | Cost: author / runtime | Licence | Performance | Maintenance | Dishonest when |
|---|---|---|---|---|---|---|
| Real product material | F1 | low / medium | the user's | heavy PNG unless converted | stale as the product moves | cropped to hide the product's real state |
| HTML-built UI | F1-F2 | medium / KB of markup | own code | cheap; text crisp | edit as code | invented round numbers shown as proof; fake "live" demo (ANTI-006) |
| CSS/SVG device frame | F2 flat, F3 angled | medium / light | own code | cheap | low | shows features the product lacks |
| Licensed photograph | F1-F2 | low / heavy | table in sourcing-and-licensing.md | largest weight; downscale; PERF-002 | re-source rarely | stock faces as "customers"; same photo as everyone |
| SVG / vector illustration | F3 | high / light | own or CC0 | tiny | easy | passed off as a bespoke commission when it is a pack |
| Pixel world by code | F3 (F2 for sprites) | medium / light | own code | 5 KB-class PNG (synthetic) | easy | on a page whose other assets are photo |
| CSS/canvas gradients, glow, grain | F2 static | low / light | own code | `backdrop-filter` and blur cost scale with area | low | a gradient orb standing in for a 3D object (ANTI-003) |
| CSS 3D glass | F3 | low / medium | own code | blur area; test at 390 and throttled | low | called "3D render" |
| Baked WebGL/shader sky | F3 | medium / light as image | own code | one image after the bake | rebake on palette change | sold as photographic |
| Blender render | F2-F3 | high / light as image | Blender output is yours; textures CC0 only | lightest 3D delivery | rerun a script | primitive-only scene sold as premium (3D-005) |
| three.js / R3F | F2-F3; metal ring built here F3 | high / heavy | MIT | 210 KB first load with the pinned module (capture.py); GPU per frame not measured | highest | decorative object that needs no interaction (3D-001); called a product photo |
| SVG vector character | F3 | medium / light | own code | bytes | easy | passed off as a commissioned mascot |
| SVG spec-sheet drawing | F3 | medium / light | own code | bytes | edit numbers as the product changes | invented dimensions shown as real |
| Spline | F2 | needs GUI and account | CC BY 4.0 community; watermark on free web export | runtime weight not measured | tied to the user's account | free-plan watermark on client work; missing credit (3D-004) |
| Video loop | F1-F2 with source footage | medium / medium | per source | poster plus mobile source (PERF-004) | re-encode | autoplay with sound, no pause past 5 s (MOTION-012) |
| Rive / Lottie | F2 | `.riv` needs the editor / small | CC BY (Rive community), per-file (Lottie) | lazy, poster (IMPL-005) | runtime upgrades | a runtime for a motion CSS can do |
| AI-generated | unknown | none here (no generator) | UNVERIFIED (see sourcing-and-licensing.md) | as raster | n/a | shipped as final without user confirmation |

## How it changes by archetype
| Archetype | Asset emphasis | Do not |
|---|---|---|
| Quiet Product Stage | HTML UI, staged on a plane or tilt | show it bare on flat white (ANTI-005) |
| Sky and Glass | sky only with a reason, text lane first | default sky for payments/B2B (ART-004) |
| Scene as Place | licensed or user image, crop for the lane and mobile | fake the painting; fall back to wallpaper |
| Night Stage | product UI, isometric lines, one lit render; colour only as light | drop shadows as depth |
| Flat Slab and Paper | real work and photography, grid with a job | decorative grid |
| Object Stage | one owned render (recipe 12, or recipe 17 for metal) or product-derived floaters, one light | many objects, mixed materials |
| Playful World | pixel or vector world from one grid and palette (ILLUS-003); recipes 10, 18 | one lone mascot |
| Editorial / Documentary | photography plates, one grade; needs supplied or licensed images | stock people |
| Swiss / Blueprint | type, diagrams of the real system, grid with a job; recipe 19 for a device without photos | decoration |
| Editorial Luxury, photo-free form | typographic plates, labelled slots, one drawn or spec-sheet depiction (recipe 19), captions as texture | an empty "image goes here" frame; the warm-paper-and-serif costume with nothing in it |
| Typeset / Printed Ephemera | the page as printed matter: rules, type specimens, menu/label/receipt layouts in HTML and SVG, one ornament system | clip-art ornaments; fake paper textures with no job |
With no generator, photographer or Blender: Scene as Place, Documentary and render-led Object Stage need supplied assets (say so, ART-007); Editorial Luxury survives in its photo-free form, and Typeset / Printed Ephemera and Swiss need no imagery at all.

## Recipes
Implementation lives in recipes.md (metal object 17, mascot 18, device without photos 19, three.js generic 13); licences and provenance in sourcing-and-licensing.md.

## Failure modes
| Failure | Fix |
|---|---|
| Sky, glass card, mascot chosen because each looked good alone | write the five fields first (ART-001) |
| Gradient blob stands in for the 3D object | Blender render, CSS 3D labelled F3, or change the concept (ANTI-003) |
| Metal product shown as a blue TorusKnot or a conic-gradient disc | recipe 17 (metalness 1, softbox environment), disclosed F3 |
| Three mediums in the hero and next three sections | one medium or a stated shared grade (ART-003) |
| White H1 over unmeasured sky | measure per A11Y-002; dark ink or deeper zone |
| Heavy 3D runtime for a decorative object | pre-render (3D-001) |
| Rebuilt UI with invented proof | specific sample data, labelled (IMG-002) |
| Reference screenshots cropped into the build | never (IMG-005) |
| Substitute shipped without a note | fidelity line and `data-asset-slot` (ART-007) |

## Checks
- Ledger holds five fields, a `signature:` row, per-asset `job`, `class`, `fidelity_vs_intent` (ART-001, ART-002, ILLUS-002, ART-007).
- Every `delivery: webgl` row names its interaction (3D-001).
- Non-UI mediums in hero plus next three sections: at most 1 or 2 with a treatment (ART-003).
- `sky_reason` sentence or no sky (ART-004).
- Final report lists each asset below F1 with its F level; `data-asset-slot` count equals `placeholder: true` rows (ART-007).
- capture.py `contrast[].worst` at desktop and 390, no layout shift flags, hero priority fields.
