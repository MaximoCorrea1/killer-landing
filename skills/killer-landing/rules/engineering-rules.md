# Engineering, accessibility and performance rules (IMPL, PERF, A11Y)

Scope: how the page is built (content as data, tokens, CSS structure, libraries, heavy runtimes, stack idioms), what it weighs and how it loads, and the accessibility gates (headings and landmarks, contrast, focus, names, target size, mocks, readable text). Source study: `references-db/research/engineering.md` (`study §n`; `OBS-<ref>-EN-n` are engineering's, `OBS-TOOL-EN-n` concern `scripts/capture.py`; other `study §n`, `OBS-...` and `A1..A6 principle n` citations resolve to `references-db/research/<domain>.md`). All byte budgets are PROVISIONAL `baseline` numbers justified in the rule; none is a corpus law or validated against a measured LCP. Survivorship: the corpus is a curated, survivorship-biased sample of premium English software pages; the five measured sites are funded brands with no mediocre pages, so counts of what they do are SHOULD-grade evidence at most. Capture facts come from `scripts/capture.py` (`report.json` fields `contrast[].worst`, `focus_pass`, `landmarks`, `smallTargets`, `lazyAboveFold`, `heroImage.fetchpriority`, `imgsWithoutDimensions`, `videos`, `vitals_lab_unthrottled`, `transfer_initial_load`; flags `--reduced-motion`, `--no-js`, `--dark`, `--forced-colors`).

Retired: IMPL-006 → RESP-006 (bleeds, grid breaks and the overflow gate live with the responsive rules)
Retired: IMPL-007 → QA-003 (the capture report as exit gate is a QA rule; the two-round cap is dropped)
Retired: PERF-005 → MOTION-013 (compositor-only animation and the blur budget live with motion)
Retired: A11Y-004 → MOTION-012 (reduced motion and the 5 s pause control live with motion)
Retired: A11Y-005 → SURF-004 (translucent-surface fallbacks live with glass)
Added: A11Y-009 (text size floors, zoom and reflow).
Absorbed: TYPO-017, COLOR-006 and ART-005 → A11Y-002 (one contrast gate) · INTERACT-003 → A11Y-003 (focus ring) · MOTION-014 → IMPL-004 (library choice) · IMG-007 → PERF-002 and PERF-003 (image delivery).

---

## IMPL

### IMPL-001 · Hold copy as data; build sections as distinct templates from shared primitives
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Keep every string, image path, alt, dimension and link in one content object (or one front-matter block per section) and render each section from its own template built from shared primitives (Container, Stack/Grid, Media, Heading, Button). Do not drive all sections through one generic `Section(eyebrow, title, body)` component.
- **When to apply:** Any page of more than five sections, or any build that will be re-skinned or translated.
- **Why:** Content-as-data makes copy review, translation and the skill's own audit possible (grep one file). A single master section component forces one anatomy on every section, the failure the unguided baseline showed in 2 of 2 runs (RED R3 eyebrow-title-body, R4/R5 numbered 3-grids), against COMP-003 (no run of three sections in one anatomy). Slots let the art-directed asset change without touching layout. Grade note: The structure is a general recommendation; the repeated baseline anatomy was verified in 2 of 2 runs. Curated sample, not a base rate.
- **Implementation:** `content.sections = [{id, kind:'hero', heading, body, media:[{src, alt, width, height, poster}], cta:{label, href}, variant}]`; `registry = {hero: Hero, proof: ProofStrip, ...}`; `sections.map(s => registry[s.kind](s))`. Named slots (`media`, `aside`, `actions`). In static HTML with fewer than ~10 repeated items write the markup directly and keep copy in one `content.js` only if it is reused.
- **Constraints:** No build step for a one-page static site (benchmark environment). Do not abstract a section used once. Heading `level` is a prop separate from visual size (A11Y-001).
- **Anti-pattern:** One `<Section>` component with `eyebrow`/`number` props repeated 7 times; copy typed inside CSS `content:`; image alt text defined in three places.
- **Validation:** Count distinct section templates: at least 4 for a page of 8 or more sections, and no component accepts both `eyebrow` and `title` as its main API. All visible strings are found in the content file (grep a headline: one hit in source besides the render).
- **Evidence:** RED-baseline R3, R4, R5 · COMP-003 · study §4.1 · general
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on IMPL-002 · supports COMP-003 · related TYPO-012

### IMPL-002 · Define all design values as tokens in one place, derived from the chosen direction
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Declare colour, type, space, radius, shadow, motion and z-index as CSS custom properties in a single `:root` block with a primitive layer and a semantic layer; components use semantic tokens only. The token file's header comment names the direction it implements.
- **When to apply:** Every page, before any component CSS.
- **Why:** A token file makes the skin swappable and the page auditable; it is the engineering lever against the single default taste of the baseline (same Fraunces + warm paper signature for opposite briefs, RED R1 and R2). When values are written inline the direction cannot be changed or checked.
- **Implementation:**
  ```css
  :root{
    --c-ink:oklch(0.2 0.02 260); --c-paper:oklch(0.98 0.005 90); --c-accent:oklch(0.62 0.19 255);
    --color-bg:var(--c-paper); --color-text:var(--c-ink); --color-accent:var(--c-accent);
    --font-display:"..."; --font-text:"..."; --step-5:clamp(2.75rem,1.6rem + 4.6vw,6.5rem);
    --space-4:1rem; --space-section:clamp(4rem,2rem + 8vw,9rem); --radius-m:20px;
    --shadow-1:0 1px 2px oklch(0 0 0/.06),0 8px 24px oklch(0 0 0/.08);
    --dur-m:240ms; --ease-out:cubic-bezier(.23,1,.32,1);
  }
  ```
- **Constraints:** Numeric values come from the typography, colour, layout and motion rule files; this rule fixes where they live, not what they are. Component tokens only where a component truly needs its own (`--btn-radius`). If dark mode is in scope, the dark values live in one override block of semantic tokens (Dockset ships 8 `prefers-color-scheme: dark` rules and Cap 4; the other four sites read ship none). The dark palette itself is COLOR-012's.
- **Anti-pattern:** `#2b2a33` and `14px` repeated across component CSS; two near-identical radii; shadows defined per component.
- **Validation:** `grep -E "#[0-9a-fA-F]{3,8}\b|rgb\(|hsl\("` outside the `:root` block returns 0 matches in component CSS; changing `--color-accent`, `--font-display` and `--radius-m` re-skins every instance in one capture.
- **Evidence:** RED-baseline R1, R2 · emil:emil-design-eng (radius/shadow values) · study §4.2 · general
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on BRAND-002 · supports TYPO-001, IMPL-001

### IMPL-003 · Structure CSS with cascade layers, logical properties, container queries and clamp()
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Declare `@layer reset, tokens, base, layout, components, utilities;` once, write spacing and alignment with logical properties, make components respond to their container with `@container` and page chrome to the viewport with media queries, and size type and section gaps with `clamp()` that has a rem floor.
- **When to apply:** Any hand-written CSS (static and Astro); in Tailwind/React projects apply the same intent through config and component boundaries.
- **Why:** Layers remove specificity fights so overrides are deterministic; logical properties make translated and RTL copy survive (better-layout); container queries keep a card or pricing block correct wherever it is placed, so one component serves hero, grid and aside; rem-floored `clamp()` scales with zoom, whereas `vw`-only type fails zoom.
- **Implementation:** `@layer reset,tokens,base,layout,components,utilities;` `.card-wrap{container-type:inline-size}` `@container (min-width:36rem){.card{grid-template-columns:1fr 1fr}}` `margin-inline:auto; padding-block:var(--space-section);` Put the `prefers-reduced-motion` and `hover:hover` blocks next to the animation they guard.
- **Constraints:** Check support of any newer feature with the `modern-web-guidance` skill before use (support NOT re-checked this session). Do not nest more than two layers deep. A global `@layer` can hide media queries from tools that scan only top-level rules (OBS-TOOL-EN-2): that is a tool limit, not a reason to skip layers.
- **Anti-pattern:** `!important` to win specificity; `padding-left/right` everywhere; `font-size: 5vw`; a 12-breakpoint media-query cascade for one card.
- **Validation:** Source contains one `@layer` order statement; `grep -c "!important"` is 0 outside the reduced-motion reset; no `font-size` in `vw` without `clamp()` or `rem`; at 390, 834 and 1440 card grids reflow without a viewport query inside the component (inspect the CSS).
- **Evidence:** skill:better-layout (logical properties, container queries) · skill:emil:emil-design-eng (guards ship with the animation) · study §4.3 · general
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on IMPL-002 · supports RESP-006 · related TYPO-018

### IMPL-004 · Use the smallest tool that makes the visual; justify each dependency in the file
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Climb this ladder and stop at the first rung that makes the intended visual: CSS transition/keyframes/`@starting-style` plus one IntersectionObserver for entrances, reveals, hover and marquees; Web Animations API when JS must sequence, await or cancel; Motion (motion.dev) only for spring physics with velocity handoff, drag or gesture, layout or shared-element and React exit animations; GSAP + ScrollTrigger only for pinned or scrubbed timelines (MOTION-010); a small library such as Embla for a real swipe carousel; Rive/Lottie/WebGL for state-machine or 3D visuals. Add no library without a named visual: write each dependency, the visual it buys and its transfer size in a comment at the top of the page, and load libraries only on pages that need them. A smooth-scroll library is allowed only inside a MOTION-010 scrubbed story.
- **When to apply:** Any motion, carousel, scroll story or interactive illustration.
- **Why:** In the 15 live sites with forensics, 7 show only CSS keyframes plus IntersectionObserver and no library, 3 use Framer's runtime, 1 uses GSAP + ScrollTrigger + Lenis, 2 Rive, 1 Embla, 1 unidentified; Bevel (GSAP, Lenis, GTM) carries 769 KB of first-load script. The premium sites in this corpus get their effect from asset quality and restraint, not libraries. A library you did not need is cost (bytes, main-thread time, reduced-motion branches) with no visual return. CSS/WAAPI stay smooth under main-thread load; Motion 14.2+ accelerates x/y/scale but layout, inertia and motion-value animations stay on the main thread (emil-design-eng L500-516). No corpus site was proven to ship framer-motion/Motion (bundles not read); Tripsy's spring comes from Framer, a builder. Grade note: Bundles of Next/Astro sites were not read.
- **Implementation:** IO reveal (Artec, VERIFIED: `threshold .2`, `rootMargin "0px 0px -10% 0px"`, `unobserve` after first hit): `new IntersectionObserver((es,o)=>es.forEach(e=>{if(e.isIntersecting){e.target.dataset.in="";o.unobserve(e.target)}}),{threshold:.2,rootMargin:"0px 0px -10% 0px"})`. GSAP's plugins are free per the gsap-core skill; use `gsap.matchMedia()` for the reduced-motion branch. Sequencing: `el.animate(keyframes,{duration:700,easing:'cubic-bezier(.22,1,.36,1)',fill:'both'})`. Spring: `import {animate} from 'motion'` with `type:'spring', bounce:0, duration:.4`.
- **Constraints:** A scrubbed pinned sequence or timeline choreography is the legitimate trigger for GSAP; a real swipe carousel for Embla; a state-machine illustration for Rive. When the brief or stack mandates a library (Framer, Webflow), keep to its idiom. Inside a React/Framer project already using Motion, use it consistently rather than mixing.
- **Anti-pattern:** Lenis or a parallax library "for feel"; GSAP for fade-ins; three.js for a static glass object that could be a pre-rendered WebP; a dependency with no stated reason.
- **Validation:** The page's top comment lists every `<script src>`/`import` with the visual it buys; `transfer_initial_load.by_type_kb.Script` in the single-viewport capture is within PERF-001; for each library, removing it must lose a named visual; no animation library on a page without a pin, spring or gesture.
- **Evidence:** live-site:forensics cross-site finding 2 · live-site:bevel (GSAP 3.15.0, Lenis 1.3.23, Script 769 KB: OBS-013-EN-1) · live-site:artec (IO values) · skill:emil:animate ("cheapest tool that works") · skill:gsap-skills:gsap-core · live-site:tripsy (FX Framer spring) · skill:emil:emil-design-eng L500-516 · skill:emil:apple-design L96-105
- **Confidence:** STRONG INFERENCE
- **Relations:** supports PERF-001, MOTION-010 · conflicts-with skill:motion-design "always three motion layers" (resolution: the smallest tool that makes the intended visual)

### IMPL-005 · Load Rive, Lottie, 3D and other heavy runtimes on demand, with a poster that is already a finished image
- **Priority:** MUST
- **Scope:** context: page uses a Rive/Lottie/WebGL/canvas asset or a script-driven illustration
- **Instruction:** Put a raster poster in the markup with its final width and height (poster behaviour, off-screen pause and reduced motion follow MOTION-011); load the runtime and the asset only when the container is within about 200 px of the viewport; create the instance once and destroy it on removal; leave the poster in place on failure, `Save-Data`, or when WebGL is unavailable.
- **When to apply:** Every asset that needs a runtime above ~30 KB or a file above ~100 KB.
- **Why:** Calendly's hero is a `.riv` inside an Astro island with WebP posters and Vovy imports Rive from a vendor chunk (forensics): both keep a poster. A runtime in the entry bundle blocks first paint; an empty container is read as broken (6 of 18 captures contain blank runs of 700 px or more, MOTION-001). Grade note: The loading pattern is inferred from markup; bundles were not read. Curated sample, not a base rate.
- **Implementation:** `<div class="stage" style="aspect-ratio:16/10"><img src="poster.webp" width="1600" height="1000" alt="..."></div>`; `new IntersectionObserver(async ([e],o)=>{if(!e.isIntersecting)return;o.disconnect();if(matchMedia("(prefers-reduced-motion:reduce)").matches||navigator.connection?.saveData)return;const {Rive}=await import("https://cdn.jsdelivr.net/npm/@rive-app/canvas@2.56.0/+esm");...},{rootMargin:"200px"}).observe(stage)`.
- **Constraints:** Above-the-fold hero art may load with the page if its bytes are inside the PERF-001 critical budget. If a pre-rendered video or WebP sequence gives the same visual, use it instead. Pin every CDN import to an exact version (the example pins `@rive-app/canvas@2.56.0`, looked up on the npm registry on 2026-12-02; re-check at build time), never `@latest` or an unversioned path, and write the version in the page's top comment (IMPL-004). Prefer self-hosting the file when the page must work offline or the CDN is a single point of failure.
- **Anti-pattern:** `import` of the runtime at the top of the entry file; a `<canvas>` with no fallback; autoplaying a 3D scene on a phone with reduced motion on.
- **Validation:** `--no-js` capture (or a capture with the runtime URL blocked): the stage shows the poster, `errors` is empty of runtime errors; `transfer_initial_load.by_type_kb.Script` before scrolling excludes the runtime; the fold image contains the poster, not an empty box. Machine-checkable: every `import(` or `<script src>` URL on a CDN host (`jsdelivr`, `unpkg`, `esm.sh`) contains `@<major>.<minor>.<patch>`; `grep -nE "(jsdelivr|unpkg|esm\.sh)[^\"' ]*" -r .` lists none without it.
- **Evidence:** live-site:calendly (`.riv` in `astro-island`, WebP posters) · live-site:vovy (`vendor-rive`) · REF-010/013/011 voids · MOTION-001 · general
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on IMPL-004, MOTION-011 · supports PERF-004

### IMPL-008 · Match the build target to the brief and use that stack's native loading idioms
- **Priority:** CONSIDER
- **Scope:** context: brief names a framework or builder, or the output is not plain static HTML
- **Instruction:** Default to static HTML + one token/layers CSS file + one ES-module script. If the brief fixes the stack, use its idioms: Next.js `next/font` and `next/image` (priority/preload prop on the hero, `sizes`), server components for static sections; Astro static output with `client:visible` islands and `astro:assets`; Framer/Webflow with fixes for alt, links, focus and dimensions.
- **When to apply:** Brief or repository names Next, Astro, React, Framer, Webflow; otherwise default static.
- **Why:** The corpus shows competent work in each idiom: Next sites render `X Fallback` font faces (Raycast, WorkOS), Astro Calendly uses 45 islands and Rive posters, Framer Rayon gives every one of 201 images width and height and a mobile video source. The same stacks also show their defects: Raycast 2 `h1` (one inside an HTML-built product mock, A11Y-008), Rayon 11 links without href, Bevel 1 of 146 images with dimensions. Grade note: Idioms are inferred from rendered output. Curated sample, not a base rate.
- **Implementation:** see study §4.8 table (per-stack do/watch).
- **Constraints:** The `next/image` prop name has changed across majors (NOT CHECKED against the current version); read the installed version's documentation. Benchmark environment forbids build steps: static only.
- **Anti-pattern:** Importing a framework for a one-page marketing site; making every Astro component an island; Webflow with 19 autoplay videos and no preload control.
- **Validation:** The page's top comment names the stack; framework-specific hero image has the priority/preload mechanism present in the rendered `<img fetchpriority="high">` (PERF-002 snippet); the capture FLAGS line is clean or justified (QA-003).
- **Evidence:** live-site:forensics builders table · OBS-010-EN-1, OBS-012-EN-1/EN-2, OBS-013-EN-2, OBS-017-EN-1, OBS-002-EN-1 · general
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** related IMPL-004, PERF-002, TYPO-020, QA-003


---

## PERF

### PERF-001 · Hold the cold initial load to a stated, provisional budget, measured per viewport in its own run
- **Priority:** SHOULD
- **Scope:** universal (numbers PROVISIONAL `baseline`, two tiers; adjust for heavy-asset archetypes)
- **Instruction:** Static tier (a hand-built page without a framework): keep the single-viewport capture's `transfer_initial_load` at or below total 1500 KB, Script 250 KB, Font 150 KB (TYPO-021), CSS 80 KB, requests 60, with the above-the-fold critical path (HTML, CSS, one font file, hero image) near 350 KB. Framework tier (Next, Astro, Framer, Webflow): total 1500 KB, Script 350 KB, requests 100, calibrated to the lightest measured reference (WorkOS: 909 KB, 326 KB script, 99 requests). A page that needs more (video hero, many photos) states the overage and loads the extra bytes only after first paint or interaction. Re-set both tiers after an LCP measurement (study §7 question 1).
- **When to apply:** Every build; read the number from a run with one viewport only.
- **Why:** PROVISIONAL (review 2, G13): these numbers are not derived from a measured LCP or from the corpus distribution. Measured references (study §1.1): lightest WorkOS 909 KB / 99 requests / 326 KB script; median 2771 KB / 126 / 769 KB; heaviest Calendly 4162 KB / 196 / 1601 KB. No reference meets 60 requests or 250 KB script, so the static tier is stricter than any funded site and is justified only by the unguided baselines (175 and 194 KB, 6-7 requests) and Lighthouse arithmetic (default mobile simulation about 1.6 Mbps with 150 ms RTT, general knowledge, not re-checked: 1500 KB is about 7.5 s of transfer but only the critical path blocks LCP, roughly 350 KB for a 2.5 s target). The framework tier sits just above the lightest reference so it is reachable by a real stack. The sample is five funded sites (survivorship), so neither tier is a corpus norm. Grade note: The budgets are provisional; the reference measurements and the cache effect are verified.
- **Implementation:** `python scripts/capture.py <url> out --viewports mobile` then read `transfer_initial_load.total_kb`, `.by_type_kb`, `.requests`. Heavy-asset exception: Image + Media up to 3000 KB total only if every byte beyond the first 500 KB is lazy, deferred or user-triggered, and the exception is written in the delivery notes.
- **Constraints:** Do NOT read mobile transfer from a two-viewport run: the shared cache reported 55 KB where the same page run alone was 909 KB (OBS-TOOL-EN-1). Numbers are provisional baselines; they are not field Core Web Vitals: `vitals_lab_unthrottled` gives an unthrottled lab LCP and CLS only.
- **Anti-pattern:** One 4 MB hero photo; autoplay video at load with no `preload` control (Bevel Media 1194 KB); 15 scripts; reporting "mobile transfer 55 KB".
- **Validation:** One single-viewport run per viewport (`--viewports desktop`, then `tablet`, then `mobile`): read `transfer_initial_load` total, Script, Font, CSS and requests against the tier named in the notes; the notes quote both lines. Provisional baselines, never a gate on their own.
- **Evidence:** study §1.1, §1.7 (OBS-013-EN-1, OBS-012-EN-2, OBS-017-EN-1, OBS-010-EN-1, OBS-002-EN-1, OBS-TOOL-EN-1) · benchmarks BM-A 175 KB, BM-C 194 KB · general (Lighthouse profile, LCP threshold)
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on QA-001, IMPL-004 · supports PERF-002, PERF-003, PERF-004

### PERF-002 · Make the hero image the prioritised LCP resource
- **Priority:** MUST
- **Scope:** universal (page with an image or poster in the first viewport)
- **Instruction:** The first-viewport image is never `loading="lazy"`; give it `fetchpriority="high"`, explicit `width` and `height`, AVIF (with a WebP fallback in `<picture>`) or WebP with a `srcset` and a `sizes` that matches the layout, and at most 200 KB at the largest rendered size (PROVISIONAL baseline, inside the PERF-001 350 KB critical path; not measured against LCP). Paint a same-hue CSS gradient behind it so the first paint is not empty. If it is a CSS background or script-inserted, add a `<link rel="preload" as="image" imagesrcset imagesizes>`.
- **When to apply:** Any page with a hero image, product shot or video poster.
- **Why:** The browser cannot know the LCP candidate before layout; `fetchpriority` and no-lazy tell it early. Corpus: `fetchpriority="high"` present on 1-2 images at 2 of 5 sites (Rayon, Bevel); WorkOS marks all 92 images `lazy` and has 75 `rel=preload` links in raw HTML (targets not itemised), so the pattern differs by stack. Dimensions prevent layout shift: Rayon 201 of 201, WorkOS 92 of 92 have them, Bevel 1 of 146. Sites in the corpus deliver predominantly WebP/AVIF/PNG and short MP4 (Portal 114 `.webp`, Artec 91 `.webp` + 8 `.mp4`, Bevel `.avif` posters). Weights measured here are synthetic and not a budget basis (baked WebGL sky 27 KB WebP; one recompressed capture REF-029 at 1199x666: 52 KB WebP, 42 KB AVIF); Poly Haven 8K JPGs are 4-6 MB and must be downscaled. Grade note: The counts are verified; the 200 KB budget is provisional. Curated sample, not a base rate.
- **Implementation:** `<img src="hero-1600.avif" srcset="hero-800.avif 800w, hero-1600.avif 1600w, hero-2400.avif 2400w" sizes="(min-width:1200px) 1160px, 100vw" width="1600" height="1000" fetchpriority="high" decoding="async" alt="...">`. Console check: `[...document.querySelectorAll('img')].filter(i=>i.getBoundingClientRect().top<innerHeight).map(i=>[i.currentSrc.split('/').pop(),i.loading,i.fetchPriority,i.width&&i.height])`. Conversion with PIL (AVIF and WebP are available locally): `python -c "from PIL import Image; Image.open('in.png').save('out.avif', quality=60)"`.
- **Constraints:** Only one `fetchpriority="high"` image (two at most when two hero assets share a split). Art-directed crops use `<picture>`; otherwise `srcset`. Without a raster tool, size originals to the displayed width x2 and convert only if a converter exists.
- **Anti-pattern:** `loading="lazy"` on the hero (a common default of image components); 4000 px original with `width:100%`; no dimensions so the layout jumps.
- **Validation:** `report.json`: `heroImage.fetchpriority == "high"`, `lazyAboveFold == 0`, `imgsWithoutDimensions == 0`; `vitals_lab_unthrottled.lcp_ms` is at most 2500 as a lower bound (a lab pass proves nothing on throttled mobile; a lab fail is a fail). Real LCP on throttled mobile is NOT measured by the tool.
- **Evidence:** OBS-012-EN-1, OBS-013-EN-2, OBS-002-EN-1 (raw-HTML counts, study §1.5) · general (web.dev guidance, recalled, not fetched) · live-site-forensics.md media column · assets.md s.4.3, s.7 (measured weights) · PIL feature check
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on PERF-001 · supports A11Y-006 · related QA-003

### PERF-003 · Lazy-load everything below the fold, give every media box its dimensions, serve right-sized files
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Below-the-fold `<img>` get `loading="lazy" decoding="async"`, `width` and `height` (or CSS `aspect-ratio`), and a `srcset`; no image is served larger than 2x its displayed width. Reserve space for every media box so lazy content causes no layout shift.
- **When to apply:** Every image and video box outside the first viewport.
- **Why:** In the five measured pages images are 415-1723 KB, the largest block of bytes (median 1270 KB of 2771). Dimensioned and lazy images are the cheap fix: Rayon 201 of 201 and WorkOS 92 of 92 declare dimensions; Calendly 28 of 139, Raycast 74 of 92, Bevel 1 of 146 do not. Mobile at 2x DPR costs more bytes, not fewer: Rayon mobile alone loaded Image 2188 KB vs 1723 KB on desktop (study §1.7). Grade note: The counts are verified. Curated sample, not a base rate.
- **Implementation:** Same markup as PERF-002 without `fetchpriority`, with `loading="lazy"`. Console check: `[...document.images].filter(i=>!(i.getAttribute('width')&&i.getAttribute('height'))).length` must be 0; `[...document.images].filter(i=>i.naturalWidth>i.clientWidth*2.2&&i.clientWidth).length` counts oversize images.
- **Constraints:** Do not lazy-load images in the first viewport or in a carousel's first slide; decorative sprites inlined as SVG are exempt from dimensions if the SVG has a `viewBox`. Pixel art: use lossless PNG/WebP and `image-rendering: pixelated`, not lossy AVIF.
- **Anti-pattern:** All images lazy including the hero; CSS background images for content art (no `srcset`, no lazy, no alt); original 3000 px screenshots shown at 600 px.
- **Validation:** `report.json` at 390 and 1440: `imgsWithoutDimensions == 0` and `brokenImages` empty; the oversize count `[...document.images].filter(i=>i.naturalWidth>i.clientWidth*2.2&&i.clientWidth).length` is 0; the full-page image shows no blank media box of 600 px or more.
- **Evidence:** study §1.5, §1.7 · OBS-012-EN-1 · OBS-002-EN-1 · general
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on PERF-001 · supports MOTION-001 · related PERF-002

### PERF-004 · Ship video as muted, inline, posterised, deferred and viewport-specific
- **Priority:** MUST
- **Scope:** context: page uses video
- **Instruction:** Every ambient `<video>` has `muted`, `playsinline`, `loop` (when ambient) and a `poster` in the markup, carries no audio track, and uses `preload="none"` or `"metadata"` unless it is the hero. Provide a smaller mobile file chosen by script or `<source media>`. Start, pause, the poster under reduced motion and lazy loading follow MOTION-011.
- **When to apply:** Hero loops, background video, product demo clips.
- **Why:** Autoplay is only permitted for muted inline video on iOS and Chrome. Rayon's verified markup is `muted loop playsinline preload="metadata"` with a `<source media="(max-width: 809.98px)">` mobile file, and `preload="none"` on the other two videos; Bevel serves 1194 KB of video at load, 17 `autoplay` against 9 `muted` attributes in server HTML, and logged a `play()` AbortError. A looping clip is a decorative asset: it must not be the only carrier of the claim. Grade note: The reference markup is verified; the numeric file sizes are general.
- **Implementation:** `<video muted loop playsinline preload="metadata" poster="hero.avif" width="1280" height="720"><source src="hero-m.mp4" media="(max-width:810px)"><source src="hero.mp4"></video>` plus, for safety across browsers, choose the source in script: `v.src = matchMedia("(max-width:810px)").matches ? m : d`. Always `.catch` the `play()` promise; the start/pause and reduced-motion logic is MOTION-011's.
- **Constraints:** Baseline file size: hero loop 4-8 s, mobile clip <= 600 KB, desktop <= 1.5 MB (GENERAL RECOMMENDATION, no corpus measure). `<source media>` support across browsers NOT CHECKED. A user-initiated demo video with sound is a different case: controls, captions, no autoplay.
- **Anti-pattern:** `autoplay` without `muted`; no poster (blank rectangle until the first frame); one 8 MB file for all viewports; unhandled `play()` rejection logged as an error (Bevel).
- **Validation:** `report.json` `videos[]`: every autoplaying entry has `muted`, `playsinline` and `poster`; `errors` has no `play()` exception; the mobile-only run shows Media bytes at or below the stated mobile budget; the `--reduced-motion` fold shows the poster.
- **Evidence:** OBS-012-EN-1 (Rayon markup) · OBS-013-EN-1/EN-2 (Bevel) · live-site:artec (8 `.mp4`) · skill:emil:apple-design (full-viewport moving backgrounds, reduced-motion) · general
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on PERF-001, MOTION-011 · related IMPL-005

### PERF-006 · Load third-party tags after first paint and keep the console clean of your own errors
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Analytics, chat widgets, tag managers and embeds load with `async` or `defer`, or after the `load` event, and never block first paint. The capture's `errors` list must be empty for first-party code; any third-party error is named in the notes.
- **When to apply:** Any page with a tag manager, analytics, chat, video embed or social script.
- **Why:** Bevel's tag manager threw `ReferenceError: singularSdk is not defined` in both viewports and a `play()` AbortError, and 769 KB of its load is script; Calendly's mobile run logged two DNS failures. A clean console is the cheapest signal that nothing the user depends on is broken, and 3 of 5 references pass it, so it is a reachable bar. Grade note: The errors were observed; the rule is general. Curated sample, not a base rate.
- **Implementation:** `<script src=... defer>`; `window.addEventListener('load',()=>setTimeout(loadTag,1200))`; wrap optional tags in a try so a 404 does not throw into the page.
- **Constraints:** Consent-gated tags load only after consent; a static benchmark page should have none.
- **Anti-pattern:** Synchronous tag manager in `<head>`; a `play()` call with no `.catch`.
- **Validation:** `results[].errors` is empty on desktop and mobile single-viewport runs (or each entry attributed to a named third party); no third-party script appears in the first 10 requests of the Network panel.
- **Evidence:** OBS-013-EN-1 · OBS-017-EN-1 · study §1.3 · general
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** supports QA-003 · related PERF-001


---

## A11Y

### A11Y-001 · One h1, ascending headings, real landmarks, language, title and a skip link
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Exactly one `<h1>` (the hero headline, as live text), `<h2>` per section and `<h3>` beneath without skipped levels; separate heading level from visual size with a class. Use `<header>`, `<nav>`, one `<main>`, `<footer>`, and `<section aria-labelledby>`. Set `<html lang>`, a descriptive `<title>`, the viewport meta, and a visible-on-focus skip link to `#main`.
- **When to apply:** Every page.
- **Why:** Screen-reader users navigate by landmarks and headings; a second h1 or a missing `main` removes the page outline. A live reference trips the gate: Raycast has 2 `<h1>` in both its raw HTML and its DOM, the second being `<h1>Meeting notes</h1>` inside its HTML-built product editor demo (A11Y-008), and its server HTML has no `main`/`nav`/`footer`; a pattern search finds a skip link in 0 of 5 sites' raw HTML. The rule is cheap and is machine-checked by `h1Count`. Grade note: The Raycast mock-h1 case is verified. Curated sample, not a base rate.
- **Implementation:** `<a class="skip" href="#main">Skip to content</a>` (hidden until `:focus`), `<main id="main" tabindex="-1">`, `<h1>` with a visual class `.display`, and `<section aria-labelledby="feat-h">`. Landmark console check: `['header','nav','main','footer'].map(t=>[t,document.querySelectorAll(t).length])`.
- **Constraints:** Where a design wants a small heading above a large one, keep source order and style the sizes; do not invert levels. Decorative eyebrow text is not a heading (and is discouraged elsewhere). Product mocks built in HTML never contain an `<h1>` or landmark of their own (A11Y-008), so the single-h1 gate stays machine-checkable on the whole DOM.
- **Anti-pattern:** Two h1 (logo and headline); `<div class="h2">`; h3 first in a section; headline rendered as an image or SVG without live text.
- **Validation:** `report.json` per viewport: `h1Count == 1`, `headingSkips == 0`, `landmarks.main == 1`, `landmarks.footer >= 1`, `landmarks.skipLink` true; `lang` non-null, `title` non-empty, `metaViewport` true (these are not in FLAGS); `headings` lists no H3 before its parent H2; Tab once and the skip link appears.
- **Evidence:** OBS-010-EN-1, OBS-010-EN-2 (Raycast h1 = 2, second inside a mock) · study §1.3, §5 Q4, Q7, Q16 · general (WCAG 1.3.1, 2.4.1, 2.4.2, 3.1.1)
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** supports IMPL-001 · related TYPO-006, IMG-002, A11Y-008

### A11Y-002 · Meet WCAG AA contrast for all text, UI and focus, measured at the worst decile of the rendered background
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Every text element, every UI-component boundary or meaningful icon, and every focus ring meets AA: normal text at least 4.5:1; large text (24 px or more, or 18.66 px or more at weight 700+) at least 3:1; UI boundaries, meaningful icons and focus rings at least 3:1. Measure over a flat background from the resolved colours; over a photograph, gradient, video, mesh or glass take the worst decile (10th percentile nearest the text colour) of the rendered background behind the text box, at every viewport where the text appears (desktop and 390). Placeholder, caption, footer and disabled-looking text obey the same numbers. Text-shadow, glow and blur never count.
- **When to apply:** Every text and control; mandatory for text over atmospheric sky, photograph, video, gradient, mesh or glass.
- **Why:** The corpus fails here repeatedly: white text on sky measures 1.5-3.7:1 (5 of 8 sky concepts fall under 3:1; 6 of 6 independent sky concepts fail 4.5:1: 019, 027, 028, 029, 031, 033), REF-005 unread text is 1.41:1, REF-011 footer about 1.7:1, REF-012 nav pill 1.06:1 against its page; dark-ink heroes reach 12.9-18.9:1 (REF-021, 022, 023, 024, 032). One pixel or the median misleads: REF-029's three lines measure 4.54 / 3.63 / 3.46 at the median and 4.29 / 3.41 / 3.09 at the worst decile (line 3 passes 3:1 by 0.09); REF-008 (Cluely) fails 3:1 at the worst decile (2.92 and 2.43; an earlier reading that it passes was wrong); a median fail is always a decile fail, so median counts understate failures; the sub measures lower than its own H1 in all 6 measured pairs. References that pass: REF-017 (H1 5.39, sub 4.75); REF-033's sub fails at 1.43. Low contrast also disappears in sunlight and on cheap screens, so it is a conversion risk, not only a compliance one. Curated sample, not a base rate.
- **Implementation:** Fix order: (1) dark ink or the zone's ink instead of white (ink gives 7.9-9.5:1 on the failing skies); (2) move the text into the deeper zone of the ramp (COLOR-007); (3) a local scrim under the text only, for example `linear-gradient(180deg, oklch(.2 .03 260/.45), transparent 55%)` (20 % navy lifts #66b6f5 to 3:1, 43 % to 4.5:1); (4) never a glow. PIL helper for a text box: split glyph and background pixels by distance from the text luminance, take the 10th percentile of the farthest 60 % as background. Decorative unread-word states (colour that turns dark on scroll) need a legible static fallback (SECT-009).
- **Constraints:** Pure logos, disabled controls and decorative text (watermarks, ghost cards, texture) are exempt (WCAG) only if no information is lost; state it. Dark-scheme text is measured again in the dark palette (COLOR-012, `--dark` run). A hero H1 over imagery aims for 4.5:1 under COLOR-007 (SHOULD); this rule is the floor. The quiet half of a two-tone headline needs 3:1 at 24 px or more and 4.5:1 below (TYPO-009). Measurement error is about +-0.3 (JPEG, decile estimate, a line that wraps differently at another width).
- **Anti-pattern:** White 300-weight headline with a cyan glow on #82a9fe (2.3:1); white 80 px headline on #5aaaed (2.5:1); grey `#a9abad` captions (2.3:1); placeholder text lighter than its field; checking the average colour or one pixel only; a glow or text-shadow standing in for contrast.
- **Validation:** `report.json` for desktop, tablet and mobile: no `contrast[]` entry with `fail: true`; every entry with `note` ("gradient/transparent text: check manually") is judged by eye on the fold crop and written down; text the tool does not sample (nav states, footer, hover/focus states) is computed with the QA-006 snippet; the dark scheme is sampled by a `--dark` run. NOT VERIFIED if the capture could not run.
- **Evidence:** REF-019 (030 is its re-crop), 027, 028, 029, 031, 033 (OBS-019-004, OBS-027-005, OBS-028-013, OBS-029-004, OBS-030-014, OBS-031-009, OBS-033-003) · REF-005 (OBS-005-008, OBS-005-026) · REF-011 (OBS-011-035) · REF-012 (OBS-012-001) · REF-021, 022, 023, 024 ink heroes (OBS-021-008, OBS-022-005, OBS-023-004, OBS-024-003) · colour study T5, recomputed with one method (OBS-029-CS-2, OBS-033-CS-1, OBS-019-CS-3, OBS-007-CS-2, OBS-008-CS-1, OBS-017-CS-1) · OBS-029-AS-2, OBS-031-AS-1, OBS-027-AS-1 · A6 candidate 1 · hero.md Section 8 · general (WCAG 1.4.3, 1.4.11)
- **Confidence:** VERIFIED
- **Relations:** depends-on QA-001 · related COLOR-007, HERO-012, NAV-004, SURF-004, TYPO-009, A11Y-003 · overrides every other file's contrast threshold

### A11Y-003 · Give every interactive element a visible, high-contrast focus state and a logical tab order
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Style `:focus-visible` on links, buttons, inputs, toggles and custom controls with a 2 px or thicker ring (or equivalent change) offset from the element, at least 3:1 contrast against the adjacent colours, drawn with `outline` (a `box-shadow` ring alone is not painted in forced-colors mode; pair it with an `outline` that is transparent in normal mode), in the page's accent. Never remove `outline` without a replacement. Tab order equals visual order; no control is only reachable by hover; modals and menus trap and return focus. The ring appears instantly (no delay, no scale) and is exempt from reduced-motion removal; on dark UI use a light ring plus an inner dark ring.
- **When to apply:** Every interactive element, including cards used as links and custom switches.
- **Why:** Keyboard users cannot see where they are without a ring. Presence is common but not sufficient: all six sites whose CSS was read (WorkOS, Cap, Artec, Cluely, Raycast, Dockset) ship `:focus-visible` rules (7-73 each), yet WorkOS's connect button ring is `outline:2px solid #0003` (1.61:1 on white, fails 3:1), its blurple ring at 30 % is 1.48:1, and Cluely's ring token (#a3c7fa) is 1.73:1 on white (study §4.9; background of use not verified). Raycast draws its rings with `box-shadow` (15 of 28 rules) and ships no forced-colors rule. Framer Rayon has only 2 occurrences in raw HTML. Browser default rings often fail on dark or tinted fields. Grade note: Rule counts and ring values were read from CSS; ring contrast was computed against an assumed white or stated dark field. Curated sample, not a base rate.
- **Implementation:** `:where(a,button,input,select,textarea,[tabindex]):focus-visible{outline:2px solid var(--color-focus);outline-offset:3px;border-radius:inherit}` with `--color-focus` chosen to hit 3:1 on both light and dark bands (source examples that pass: Dockset `#3974d5` on light 4.53:1 and `#8bbcff` on dark 9.07:1; Artec `#5364a1` 5.67:1; WorkOS `#2b333b` 12.8:1); for a ring made of `box-shadow`, add `outline:2px solid transparent` (Tailwind `outline-hidden`) so forced colours paints it; `:focus:not(:focus-visible){outline:none}` is allowed only with the rule above present.
- **Constraints:** Do not hide the focus ring on hover-only designs; do not rely on colour change alone for the ring.
- **Anti-pattern:** `*{outline:none}`; ring with the same colour as the button fill; sticky header covering the focused element (scroll-padding missing).
- **Validation:** `report.json` `focus_pass[]` (first 12 Tab stops): no stop without `outline` or `shadow`; every stop with an outline has `ring_contrast` of at least 3 (FLAGS lists weak rings); the tool does not measure a `box-shadow`-only ring: compute it against the adjacent computed backgrounds (A11Y-002 formula) and require at least 3:1 against both the control fill and the page. `grep -c ":focus-visible"` >= 1 and no `outline:none` outside the paired selector; `scroll-padding-block-start` set when a sticky header exists; one crop per section group.
- **Evidence:** study §4.9 (CSS of six sites) · OBS-002-EN-2 (WorkOS #0003) · OBS-010-EN-3 (Raycast box-shadow rings) · motion.md six-site counts (focus-visible 6 of 6) · live-site:rayon (2 in raw HTML, OBS-012-EN-2) · skill:better-layout (scroll-padding) · general (WCAG 2.4.7, 2.4.11, 1.4.11) · live-site:dockset, cluely, cap, workos, raycast, artec (focus-visible counts 6 of 6; Dockset `outline:2px solid var(--focus-ring); outline-offset:3px; border-radius:6px`)
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on A11Y-002 · related COLOR-013, HERO-019, INTERACT-004

### A11Y-006 · Name every control and image; decorative images get an empty alt, never a missing one
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Every `<a>` has an `href` and discernible text; every `<button>`, icon-only control and toggle has a text label, `aria-label` or `aria-labelledby`; every form input has a `<label>` (or `aria-label` for a one-field hero form) and the right `type`/`autocomplete`; informative images get a specific alt; decorative images get `alt=""`. Controls built from non-buttons get role, name, key handling.
- **When to apply:** Every page, especially hero email inputs, icon buttons, carousels and logo walls.
- **Why:** Names are how assistive tech and voice control find controls. References fail the cheap checks: Raycast 3 buttons without accessible name; Rayon 11 links without a real href (desktop) and 12 images without an alt attribute in its server HTML; Bevel 2 images missing alt in the capture. Good pattern: WorkOS `alt=""` on 92 of 92 decorative images, Rayon `role="tablist" aria-label="Video chapters"` for its video control. An email-in-hero CTA (REF-011) is exactly the case where a missing label makes the primary action unusable by voice or screen reader. Grade note: The failures are verified. Curated sample, not a base rate.
- **Implementation:** `<button type="button" aria-label="Open menu"><svg aria-hidden="true">...</svg></button>`; `<img src alt="">` for ornament; `<label class="sr-only" for="email">Email</label><input id="email" type="email" autocomplete="email" required>`; error text in a node referenced by `aria-describedby`. Dead link: replace `href="#"` with the real target or a `<button>`.
- **Constraints:** Logo walls: a group `aria-label` with one list item per brand or a single alt covering the strip, not 12 identical alts. Do not duplicate visible text in `aria-label` when it differs from the visible label (voice control).
- **Anti-pattern:** `<a>` without href styled as a button; icon button with no name; `alt="image"`; placeholder as the only label; missing `alt` attribute (reads the file name).
- **Validation:** `results[].unlabeledButtons == 0`, `deadLinks` empty, `imagesMissingAlt == 0` on each viewport; every `<input>` in the console list `[...document.querySelectorAll('input,select,textarea')].filter(i=>!i.labels?.length&&!i.getAttribute('aria-label')).length` is 0.
- **Evidence:** OBS-010-EN-1 · OBS-012-EN-2 · OBS-013-EN-1 · OBS-002-EN-1 · OBS-012-EN-1 · REF-011 (OBS-011-005) · general (WCAG 1.1.1, 2.4.4, 4.1.2, 3.3.2)
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on A11Y-001 · supports QA-003

### A11Y-007 · Keep interactive targets at least 24 px, and 44 px for primary actions on touch
- **Priority:** MUST
- **Scope:** universal (WCAG 2.2 AA minimum 24 px); 44 px for primary mobile actions
- **Instruction:** No interactive element is smaller than 24x24 CSS px except inline text links, and the primary CTA, nav toggle and form controls are at least 44 px tall at 390 px. Space adjacent small targets so a 24 px circle around each does not overlap another target.
- **When to apply:** Pills, icon buttons, nav items, footers, social icons, carousel dots.
- **Why:** 24 px is the WCAG 2.2 AA floor (2.5.8) and 44 px the Apple HIG and AAA (2.5.5) comfort size, both general knowledge not re-checked here; this rule owns the numbers (24 px floor, 44 px primary on touch); RESP-005, TYPO-014 and HERO-019 point here. Dense pill nav and footer link rows in the corpus are 13-15 px type (TYPO-014) and need padding to reach the target.
- **Implementation:** `.btn,.nav a{min-block-size:44px;padding-inline:1rem;display:inline-flex;align-items:center}` ; console: `[...document.querySelectorAll('a,button,input,select,[role=button]')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.width<24||r.height<24)}).length`.
- **Constraints:** Inline links inside sentences and elements whose click area is extended by a pseudo-element are exempt if the extended box measures at least 24 px. CTA height is 44-56 px (48 px baseline) with a 44 px hit area; a nav CTA may look 36-44 px tall if its hit area is 44 px.
- **Anti-pattern:** 16 px icon buttons side by side; carousel dots 8 px apart; footer link list with 14 px line pitch.
- **Validation:** `report.json` `smallTargetCount == 0` at every viewport (24 px floor; `smallTargets` lists offenders); DOM: the primary CTA, the menu button and the form controls at 390 have `height` of at least 44 or a pseudo-element hit area of at least 44 (or `--eval review/qa-snippets.js`, `eval.ctaSmallOnTouch` empty).
- **Evidence:** RESP-005 · TYPO-014 · general (WCAG 2.5.8, 2.5.5; Apple HIG)
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on RESP-005 · supports A11Y-006, HERO-018, NAV-007

### A11Y-008 · HTML-built product mocks expose no headings, landmarks or interactive roles of their own
- **Priority:** MUST
- **Scope:** context: the page contains an HTML-built product mock (editor, dashboard, chat, window, device screen)
- **Instruction:** Wrap the mock in one element with `role="img"` and an `aria-label` (or `aria-hidden="true"` when an adjacent caption already describes it), and build its inner titles as styled `<div>` or `<p>`. Never use `<h1>`, `<main>`, `<nav>` or a link or button element with a role inside a mock; demoted headings (`<h3>` or lower) are allowed only when the mock is not `role="img"` and the page outline stays ascending. Fake controls are not focusable (`inert` on the mock, no `tabindex`).
- **When to apply:** Every HTML-built mock, including hero stages (IMG-002).
- **Why:** Raycast's live page has two `<h1>`: the hero "Your shortcut to everything." and `<h1>Meeting notes</h1>` inside `div.AyiUca_editor`, the HTML-built product editor demo (fetched HTML, raw and DOM; OBS-010-EN-2). The `h1Count == 1` gate (A11Y-001) flags it correctly, and a screen reader would announce a second page title. IMG-002 asks for mocks as semantic DOM; this rule reconciles the two: semantic structure inside, none of it exposed as page structure. `role="img"` makes descendants presentational for assistive tech but does not change the DOM h1 count the capture tool reads, so the mock must not contain an `<h1>` element at all. Grade note: The Raycast case is verified; the rule is general.
- **Implementation:** `<figure role="img" aria-label="Sample notes editor: Meeting notes with a task list"><div class="mock-title">Meeting notes</div> ... </figure>` with `<div inert>` around fake toolbars; decorative duplicates `aria-hidden="true"`.
- **Constraints:** Real interactive demos (hero tabs, REF-018 "click around") are controls, not mocks, and follow INTERACT-004 and A11Y-006. If mock text must be selectable or translated, keep it as text inside the `role="img"` wrapper rather than rasterising it.
- **Anti-pattern:** An `<h1>`, `<nav>` or `<main>` inside a demo; focusable fake buttons inside an `aria-hidden` container (focus lands on hidden content); a 12-heading mock that pollutes the page outline.
- **Validation:** `results[].h1Count == 1` in `report.json`; console `document.querySelectorAll('[role=img] h1,[role=img] main,[role=img] nav,[aria-hidden=true] a[href],[aria-hidden=true] button,[aria-hidden=true] input').length` is 0; Tab does not enter the mock.
- **Evidence:** OBS-010-EN-2 (Raycast fetched HTML) · IMG-002 · general (WCAG 1.3.1, 4.1.2; aria-hidden content must not be focusable)
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on A11Y-001, IMG-002

### A11Y-009 · Keep text readable: size floors, zoom and reflow
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Body copy and the hero sub are at least 16 px at 390 px (15 px is allowed for secondary desktop text); no visible text is under 12 px except logo marks and decorative micro-labels whose content also appears in adjacent text; sizes are in `rem` (no fixed root size); the viewport meta has no `maximum-scale` and no `user-scalable=no`; at 200 % zoom and at 320 CSS px content reflows without horizontal scrolling or clipped text; body line-height is at least 1.4.
- **When to apply:** Every page; checked in the mobile run.
- **Why:** Tier 1 includes readable sizes; review 1 listed minimum type size and text resize as a coverage gap. Source CSS shows 14 px hero subs at 390 px on some reference sites, below this floor.
- **Implementation:** `html{font-size:100%} body{font-size:1rem;line-height:1.5}` and `<meta name="viewport" content="width=device-width, initial-scale=1">`. Console: `[...document.querySelectorAll("p,li,a,button,span,label,td")].filter(e=>e.textContent.trim()&&parseFloat(getComputedStyle(e).fontSize)<12).length`.
- **Constraints:** Tracked uppercase meta labels at 12 px are allowed (TYPO-011) when contrast passes; readable text inside an HTML mock is at least 11 px (IMG-002).
- **Anti-pattern:** 13 px grey body copy; `user-scalable=no`; `font-size: 5vw` with no rem bound.
- **Validation:** Mobile run: the console count is 0 (listed exceptions aside) and body `font-size` is at least 16 px; grep the viewport meta; the 320 px and 200 % zoom checks are not covered by `capture.py` (390 only): run them in DevTools or mark NOT VERIFIED.
- **Evidence:** WCAG 1.4.4, 1.4.10, 1.4.12 (general, not re-fetched) · references-db/research/typography.md section 6 (source mobile subs) · references-db/research/research-review-1.md coverage gaps · rules/precedence.md tier 1
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on TYPO-018 · supports TYPO-008, RESP-005, HERO-018 · related A11Y-007, A11Y-002
