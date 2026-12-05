# Frontend implementation, accessibility and performance
> **Read when:** planning the build (Stage 4), writing markup, CSS and loading code, choosing a stack or a dependency, or running exit QA. **Rules:** IMPL-001 to 005 and 008, PERF-001 to 004 and 006, A11Y-001, 002, 003, 006 to 009, plus RESP-006, MOTION-001/011/012/013, SURF-004, QA-001/003/004. **Evidence:** references-db/research/engineering.md (corrections log first; sections 1, 4, 5).

**Corpus bias.** Five measured sites (Bevel, Calendly, Rayon, Raycast, WorkOS) and six CSS files are funded brands chosen for looks; the corpus holds no mediocre page, and the two baselines (n=2) are light only because they ship no imagery. Payloads and hygiene describe what these sites ship. **The references are not an engineering bar:** 1 of 5 passes the capture tool's own flags on both viewports. Rules come from standards and measured need; every budget below is provisional.

## Core idea
- Build the smallest page that makes the chosen look: content as data, design values as tokens, distinct section templates from shared primitives, the lowest dependency that works.
- Load by priority: the hero is eager and sized; everything else is lazy, dimensioned and right-sized; heavy runtimes load on demand behind a finished poster.
- Accessibility and performance are exit gates, read from the capture report, not claims (QA-003).

## Decisions

### 1. Component architecture (IMPL-001)

| Layer | Holds | Rule |
|---|---|---|
| content (data) | One object per section: `id`, `kind`, `heading`, `body`, `media[]` (src, alt, width, height, poster), `cta`, `variant` | Every string, path, alt, dimension, link lives here; no copy in CSS pseudo-content |
| primitives | `Container`, `Stack`/`Grid`, `Media` (img/video/rive wrapper), `Heading` (level separate from visual size), `Button`/`Link` | Small, shared |
| sections | `Hero`, `ProofStrip`, `FeatureShowcase`, `Pricing`, `Faq`, `FinalCta`, bespoke ones | Each its own markup; registry maps `kind` to template; page = `sections.map(render)` |
| slots | `media`, `aside`, `actions` | Swap the art-directed asset without touching layout |
| skin | Tokens | A direction change is a token change plus different `kind`/`variant` |

- Never one generic `Section(eyebrow, title, body)` feeding every block: it produces the baseline's identical anatomy (RED R3, R4, R5). At least 4 distinct section templates on a page of 8+ sections (COMP-003).
- Static HTML default: `index.html`, `css/`, `js/main.js` as an ES module, `assets/`; `<section aria-labelledby>` blocks written directly; a `content.js` plus template function only past about 10 repeated items. No build step for a one-page site. Do not abstract a section used once.
- Check: grep a headline string; one hit in source besides the render.

### 2. Tokens (IMPL-002)
- One `:root` block. Layers: primitive (`--blue-600: oklch(...)`) then semantic (`--color-bg/-text/-text-muted/-accent/-focus/-scrim`) then component only where needed (`--btn-radius`). Components consume semantic tokens only.
- Groups: colour, type (`--font-display/-text/-mono`, fluid scale), space (4/8 scale `--space-1..10`, `--space-section: clamp()`), radius family, shadow, motion (`--dur-fast/-med/-slow`, `--ease-out`; values from `../killer-motion/motion-system.md`), z-index. Dark values: one override block of semantic tokens, if dark is in scope (COLOR-012).
- Header comment names the direction it implements. Values come from the typography, colour, layout and motion docs; this fixes where they live.
- Check: `grep -E "#[0-9a-fA-F]{3,8}\b|rgb\(|hsl\("` outside the token block returns 0 in component CSS; changing accent, display font and radius re-skins the page.

### 3. CSS architecture (IMPL-003)
- `@layer reset, tokens, base, layout, components, utilities;` once at the top; at most two layers deep.
- Logical properties (`margin-inline`, `padding-block`, `inset-inline`, `text-align: start`) so translation and RTL need no rewrite.
- Container queries for components that change by their own width (card grids, pricing, proof strips): `container-type: inline-size`; media queries for page chrome (nav, section padding).
- `clamp()` with a rem floor and a vw slope for display type and section gaps (TYPO-018); never `vw` alone (zoom breaks).
- Overflow-proof primitives (RESP-006): grid `minmax(0, 1fr)`, `min-width: 0` on flex/grid children, `max-width: 100%` on media, `100svh` not `100vh`, no `width: 100vw`, bleeds clipped with `overflow-x: clip` on the containing band, never `body{overflow-x:hidden}`.
- `prefers-reduced-motion` and `hover: hover` blocks sit beside the animation they guard (MOTION-012). No `transition: all` (MOTION-013).
- Check newer features with the `modern-web-guidance` skill (support not re-checked here).

### 4. Images (PERF-002 MUST, PERF-003)
- Hero image: never `loading="lazy"`; one `fetchpriority="high"` (two only for a split with two hero assets); explicit `width` and `height`; AVIF or WebP with `srcset` and a truthful `sizes`; at most 200 KB at the largest rendered size (provisional). CSS- or script-inserted hero: add `<link rel="preload" as="image" imagesrcset imagesizes>`.
- Below the fold: `loading="lazy" decoding="async"` plus width and height (or `aspect-ratio`); never larger than 2x the displayed width; lazy media keeps its box (MOTION-001, QA-004).
- Decorative `alt=""`; informative alt specific; never a missing attribute (A11Y-006). `<picture>` only when the crop differs by viewport.
- Pre-render large glass, sky or blur atmospheres as one image instead of stacking live `backdrop-filter` (MOTION-013).
- Without a raster tool: size to displayed width x2, convert only if a converter exists.
- Corpus (n=5, raw HTML): width+height on every image at 2 sites, 1 of 146 at Bevel; `fetchpriority=high` at 2; AVIF at 1, WebP at 4.

### 5. Video (PERF-004 MUST)
- Ambient video: `muted`, `playsinline`, `loop`, `poster`, no audio track; `preload="metadata"` for the hero, `"none"` below the fold; start on IntersectionObserver, pause off screen; reduced motion shows the poster (MOTION-012).
- Mobile variant: smaller file chosen by script before assigning `src` (safe) or `<source media>` (Rayon uses it; cross-browser support NOT CHECKED).
- File sizes (general recommendation, no corpus measure): loop 4-8 s, mobile clip at most 600 KB, desktop at most 1.5 MB. Video is a layer, never the only carrier of the claim or CTA.
- `autoplay` without `muted` fails on iOS and Chrome; `play()` always gets `.catch(()=>{})` (Bevel logged an AbortError).

### 6. Rive, Lottie, 3D, canvas (IMPL-005 MUST, MOTION-011)
- A finished raster poster is in the DOM at first paint with final dimensions. Runtime and asset load when the container is within about 200 px of the viewport (IntersectionObserver); create once, pause off screen, destroy on removal.
- Failure leaves the poster: no WebGL, `Save-Data`, runtime 404, reduced motion, no-JS. The poster is a legible image, never a flat slab.
- Never import the runtime in the entry bundle. If a pre-rendered video or sprite sequence gives the same visual, use it (3D appears as pre-rendered images on 13 of 18 captures, live scenes rarely).
- Pin every CDN import to an exact version, written in the page's top comment (the registry lookup on 2026-12-02 gave `@rive-app/canvas@2.56.0`; re-check at build time). Machine check: every `import(` or `<script src>` on jsdelivr, unpkg or esm.sh contains `@x.y.z`.

### 7. Dependency policy (IMPL-004 MUST)
Climb the ladder, stop at the first rung that makes the visual; write each dependency, the visual it buys and its transfer size in the page's top comment.

| Rung | Tool | Use when |
|---|---|---|
| 1 | CSS transitions, keyframes, `@starting-style` | Default |
| 2 | IntersectionObserver + class toggle | Reveals (Artec: `threshold .2`, `rootMargin 0 0 -10% 0`, unobserve after first hit) |
| 3 | Web Animations API | Sequencing |
| 4 | Motion, Embla | Springs, gestures, a real swipe carousel |
| 5 | GSAP + ScrollTrigger | Scrubbed, pinned timelines (MOTION-010) |
| 6 | Rive, Lottie, WebGL | The asset is the visual |

7 of 15 identified sites show only CSS keyframes and IntersectionObserver; 1 uses GSAP plus Lenis. No smooth-scroll library outside a MOTION-010 scrubbed story. Test: removing a library must lose a named visual.

### 8. Fonts (TYPO-020 owns; TYPO-021 budget)
- Verify the rendered family, not the stylesheet: `fontsLoaded` lists the declared faces, `fontsFailed` is empty, `computedFamilies.h1/body` are not a generic fallback (Bevel declares three faces and loads one).
- Self-host, preload the one face used above the fold, `font-display: swap`, a metric-adjusted fallback (next/font names it `X Fallback`; Framer `X Placeholder`; `size-adjust` on these was NOT VERIFIED). Real faces on the five references: median 3 (1-5); font bytes 18-349 KB; budget 150 KB total.

### 9. Accessibility (A11Y-001, 002, 003, 006, 007, 008, 009: all tier 1, never excepted)

| Area | Do |
|---|---|
| Structure (A11Y-001) | One `<h1>` (the hero headline, live text), `<h2>` per section, no skipped levels, heading level separate from visual size; `<header>`, `<nav>`, one `<main id="main" tabindex="-1">`, `<footer>`, `<section aria-labelledby>`; `<html lang>`, descriptive `<title>`, viewport meta, skip link visible on focus |
| HTML product mocks (A11Y-008) | Wrap in one element with `role="img"` and `aria-label` (or `aria-hidden="true"` when a caption describes it); inner titles are styled `div`/`p`; never `<h1>`, `<main>`, `<nav>`, links or buttons inside; `inert` on fake controls; no `tabindex`. Raycast ships two h1 because its editor mock holds `<h1>Meeting notes</h1>`. Real interactive demos are controls, not mocks (INTERACT-004, A11Y-006) |
| Names (A11Y-006) | Every `<a>` has `href` and text; icon-only buttons `aria-label`; inputs have labels; logo wall: one group label, not 12 identical alts |
| Contrast (A11Y-002) | Text 4.5:1, large (24 px, or 18.66 px bold) 3:1, UI and focus 3:1; over imagery measure the lightest 5-10 % of the background behind the text; add a scrim, never glow. A single sampled pixel misleads (REF-029: 4.2:1 at a pixel, 3.30 at p95) |
| Focus (A11Y-003) | `:focus-visible` ring of 2 px or more, offset, at least 3:1 against both control and page, drawn with `outline`. A `box-shadow` ring is not painted in forced colors: pair it with `outline: 2px solid transparent`. Instant, exempt from reduced-motion removal; light ring plus inner dark ring on dark UI. Tab order equals visual order |
| Targets (A11Y-007 MUST) | At least 24 px for every interactive element except inline links; primary CTA and nav toggle at least 44 px at 390 |
| Text size (A11Y-009 MUST) | Body and hero sub at least 16 px at 390 (15 allowed for secondary desktop text); no visible text under 12 px except logos and decorative micro-labels; `rem` sizes; no `maximum-scale` or `user-scalable=no`; reflow at 200 % zoom and 320 px; body line-height at least 1.4 |
| Reduced motion, transparency (MOTION-012, SURF-004) | Quieter state beside every animation; content visible; pause control for auto-motion over 5 s; solid fallback under reduced transparency, forced colors, no `backdrop-filter` |

Focus corpus (six CSS files, ring colours computed on white, adjacent colour not sampled): all six ship `:focus-visible`, but WorkOS's connect button `#0003` is 1.61:1 and Cluely's ring token 1.73:1, so a rule-count check passes rings that fail 3:1. Raycast (15 of 28 rules) and Cap draw rings with `box-shadow` only and ship no `forced-colors` rule. Rings that pass: Dockset `#3974d5` 4.53:1 light, `#8bbcff` 9.07:1 dark; Artec `#5364a1` 5.67:1; WorkOS `#2b333b` 12.8:1.

### 10. Provisional performance budgets (PERF-001 SHOULD, PERF-002 MUST, PERF-004 MUST)
Read each from a single-viewport run. Calibration, measured cold desktop: **WorkOS 909 KB / 99 requests / 326 KB script is the lightest reference**; median 2771 KB / 126 / 769 KB; heaviest Calendly 4162 KB / 196 / 1601 KB; the unguided baselines 175-194 KB with 6-7 requests (no imagery). None of the references meets the static-tier request or script numbers.

| Tier | Total | Script | Font | CSS | Requests | Critical path |
|---|---|---|---|---|---|---|
| Static hand-built | 1500 KB | 250 KB | 150 KB | 80 KB | 60 | about 350 KB (HTML, CSS, one font, hero image) |
| Framework (Next, Astro, Framer, Webflow) | 1500 KB | 350 KB | 150 KB | n/a | 100 | about 350 KB |

- Hero image at most 200 KB at its largest rendered size. A page that needs more (video hero, many photos) states the overage, loads the extra bytes after first paint or on interaction; heavy-asset exception: Image + Media up to 3000 KB only if every byte past the first 500 KB is lazy, deferred or user-triggered.
- Third-party tags load with `async`/`defer` or after `load`; none in the first 10 requests; the console is clean of first-party errors (PERF-006; 3 of 5 references pass).
- Targets: CLS at most 0.1, LCP at most 2.5 s on throttled mobile. UNRESOLVED: a throttled Lighthouse or DevTools run on the references would turn these budgets from general recommendation into (bytes, LCP) pairs; `capture.py` measures only unthrottled lab values.

## How it changes by archetype

| Archetype / context | What differs |
|---|---|
| Type-led, flat, editorial | Lightest tier; fonts are the biggest bytes (TYPO-021); no hero image, so LCP is text |
| Atmospheric, glass, sky | Pre-render the field as one image (at most 200 KB); `backdrop-filter` at most 20 px on small surfaces; solid fallbacks (SURF-004) |
| 3D or Rive hero | Poster first, runtime on demand; heavy-asset exception written down |
| Video hero | Poster is the LCP; mobile clip; reduced-motion poster; `preload` control |
| Demo-led, pinned story | Static stacked fallback; hero complete without JS (MOTION-001, MOTION-011) |
| Brief fixes the stack | Use that stack's idiom (below) |

### Stack notes (IMPL-008)

| Stack | Do | Watch |
|---|---|---|
| Static HTML (default) | One `index.html`, layered CSS, token file, ES-module script, `preconnect` for one CDN origin with pinned versions | No build, no npm |
| Next.js / React | `next/font` (self-host, fallback face); `next/image` with the priority prop on the hero and `sizes` (prop name has changed across majors: read the installed version's docs, NOT CHECKED); server components for static sections, client components only for interactive islands | One h1 per route, none in mocks (A11Y-008); hydration weight (Raycast 998 KB script) |
| Astro | Static by default; `client:visible` or `client:idle` islands for Rive, carousels, forms; `astro:assets` Image | Not every component an island (Calendly has 45) |
| Framer | Accept its output, fix: `<a>` without href (Rayon 11 dead links), alt on all images, a focus style, reduced-motion branches | Appear animations on every element (Tripsy 60); keep to the hero |
| Webflow | Tokens and layers in a custom-code embed; CSS in place of Webflow interactions; set image dimensions (Bevel 1 of 146) | Third-party tags (Bevel GTM threw in 2 of 2 viewports, Script 769 KB) |

## Recipes

**Hero image and below-fold image.**
```html
<img src="/img/hero-1600.avif" width="1600" height="1000" alt="..."
     srcset="/img/hero-800.avif 800w, /img/hero-1600.avif 1600w, /img/hero-2400.avif 2400w"
     sizes="(min-width: 1200px) 1160px, 100vw" fetchpriority="high" decoding="async">
<!-- below the fold: same, without fetchpriority, plus loading="lazy" -->
```

**Ambient video.**
```html
<video muted loop playsinline preload="metadata" poster="hero.avif" width="1280" height="720">
  <source src="hero-m.mp4" media="(max-width:810px)"><source src="hero.mp4">
</video>
<script>/* safe selection + start */
const v=document.querySelector("video"), m=matchMedia("(max-width:810px)").matches;
if(!matchMedia("(prefers-reduced-motion:reduce)").matches){ v.src=m?"hero-m.mp4":"hero.mp4";
 new IntersectionObserver(([e])=>e.isIntersecting?v.play().catch(()=>{}):v.pause()).observe(v);}</script>
```

**Heavy runtime on demand.**
```js
new IntersectionObserver(async ([e], o) => {
  if (!e.isIntersecting) return; o.disconnect();
  if (matchMedia("(prefers-reduced-motion:reduce)").matches || navigator.connection?.saveData) return;
  const { Rive } = await import("https://cdn.jsdelivr.net/npm/@rive-app/canvas@2.56.0/+esm");
  /* create once; pause off screen */
}, { rootMargin: "200px" }).observe(document.querySelector(".stage")); // .stage keeps aspect-ratio + poster <img>
```

**Focus ring that survives forced colors.**
```css
:where(a,button,input,select,textarea,[tabindex]):focus-visible{
  outline:2px solid var(--color-focus); outline-offset:3px; border-radius:inherit}
.btn:focus-visible{ box-shadow:0 0 0 4px var(--color-focus-halo); outline:2px solid transparent } /* forced colors paints the transparent outline */
```

**IO reveal armed by the observer, not by CSS (MOTION-001).** Hidden state is set only after JS runs and only under `prefers-reduced-motion: no-preference`; first callback adds `data-in` and `unobserve`s. A page whose script fails shows everything.

## Failure modes

| Failure | Fix |
|---|---|
| One master `<Section>` component; page cannot vary form | Distinct section templates (IMPL-001) |
| Colour and size literals in components | Tokens only; grep gate |
| `body{overflow-x:hidden}` for a rotated or negative-margin band (BM-C: scrollWidth 1469 at 1440, clean at 390) | `overflow-x: clip` on the band (RESP-006); check every viewport |
| "Done" without reading FLAGS; trusting a mobile-only look | QA-003: copy FLAGS lines into the report |
| Mobile transfer read from a two-viewport run (WorkOS 55 KB vs 909 KB alone) | One viewport per invocation |
| Hero lazy or undimensioned; every image lazy | PERF-002 snippet; eager first view |
| Runtime in the entry bundle, no poster, no failure state | IMPL-005 |
| Autoplay video without `muted`/`playsinline`; one 8 MB file | PERF-004 |
| Hidden-until-script content; blank runs | Arm hidden states from the observer (MOTION-001, QA-004) |
| Ring rule exists but fails 3:1, or box-shadow-only ring | Compute the ring colour; paired transparent outline |

## Checks
Run each viewport in its own invocation (QA-001): `python scripts/capture.py <entry> .landing-qa/self-1-d --viewports desktop`, repeat for laptop, tablet, mobile. Read `report.md` FLAGS, then `report.json`. A clean FLAGS line does not prove everything below the table.

| Check | Pass | report.json field / flag | Run mode | Rule |
|---|---|---|---|---|
| Overflow | `horizontalOverflow` false at 1440, 1280, 834, 390 | `horizontalOverflow`, `scrollWidth`, `overflowOffenders` (the boolean is the gate; offender lists can be off-canvas drawers) | per viewport | RESP-006 |
| Errors, broken media, fonts | `errors` empty or named third party; `brokenImages`, `fontsFailed` empty | FLAGS | per viewport | PERF-006, TYPO-020 |
| h1, headings, links | `h1Count` 1; `headingSkips` 0; `deadLinks` empty; `unlabeledButtons` 0; `imagesMissingAlt` 0 | FLAGS | per viewport | A11Y-001, 006, 008 |
| Landmarks | `landmarks.main` 1, `footer` 1, `skipLink` true | `landmarks` (FLAG only if main != 1 or no footer; skip link is read from JSON) | desktop | A11Y-001 |
| Language, title, viewport | `lang`, `title`, `metaViewport` set | JSON only, not in FLAGS | desktop | A11Y-001, A11Y-009 |
| Hero image | `heroImage.fetchpriority` = `high`; `lazyAboveFold` 0 | FLAG "lacks fetchpriority=high"; a CSS-background hero gives `heroImage: null` and is not checked | desktop, mobile | PERF-002 |
| Dimensions | `imgsWithoutDimensions` 0 | FLAG | per viewport | PERF-003 |
| Video | `videos[]` each `muted`, `playsinline`, `poster` true | FLAG for autoplay without muted+playsinline; poster and mobile bytes read by eye | per viewport | PERF-004 |
| Transfer budget | within section 10 tier | `transfer_initial_load.total_kb`, `.by_type_kb`, `.requests`; never in FLAGS | single viewport | PERF-001 |
| Lab vitals | CLS at most 0.1 | `vitals_lab_unthrottled.cls` (FLAG), `.lcp_ms` (unthrottled, not field CWV) | per viewport | PERF-001, 002 |
| Contrast | `contrast[].fail` false for every sample | `contrast[].worst`, `.need`, `.mode`; over imagery it is the 10th-percentile background, a heuristic: verify each | per viewport; add `--dark`, `--forced-colors` when the page ships those rules | A11Y-002 |
| Focus visible | every tab stop has outline or shadow; outline ≥ 3:1 against its background | `focus_pass[]` (presence) and `focus_pass[].ring_contrast` (outline colour vs the parent's opaque background; FLAG below 3:1). Box-shadow-only rings and forced-colors paint: check by eye in the capture | desktop | A11Y-003 |
| Targets | `smallTargetCount` 0 at 390 and 1440; primary CTA at least 44 px high | `smallTargets` | mobile, desktop | A11Y-007 |
| Text floor | console count of text under 12 px is 0; body at least 16 px at 390 | not in capture.py; 200 % zoom and 320 px are NOT covered (DevTools) | mobile | A11Y-009 |
| Reduced motion | `reducedMotionCss` or `reducedMotionJs` true; fold and full show all content, no run of 600 px empty | `--reduced-motion` run; the CSS walker recurses into @layer/@supports/@media blocks but cannot read cross-origin sheets (`crossOriginSheetsUnreadable` > 0 means: on a false value grep the CSS) | desktop and mobile | MOTION-012, QA-004 |
| No-JS | hero, H1, CTA, nav readable; heavy stage shows its poster | `--no-js` run (shoots with scripts disabled, then re-enables them only to read the DOM; writes fold + full, no frame strips) | desktop | MOTION-001, IMPL-005, QA-001 |
| Forced colors | focus ring and button borders visible | `--forced-colors` run | desktop | A11Y-003, SURF-004, COLOR-013 |
| Dark | contrast and focus hold | `--dark` run | desktop | COLOR-012 |
| LCP, CLS on throttled mobile | LCP at most 2.5 s | NOT measured by capture.py (DevTools or Lighthouse) | manual | PERF-002 |

Delivery notes quote the FLAGS line for every viewport, the `transfer_initial_load` line and the fonts line (QA-003). Console snippets for hero images, dimensions, video, landmarks and targets are given in the PERF and A11Y rules.
