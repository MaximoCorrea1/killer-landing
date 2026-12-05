# Design engineering, accessibility and performance: domain study

Specialist: engineering. Written 2026-12-02. Companion file: `engineering-rules.md` (IMPL-001..008, PERF-001..006, A11Y-001..008).
Scope boundary: fonts are owned by TYPO-020/021/023 and hero-headline contrast by TYPO-017 (typography specialist); void/overflow layout rules by SPACE-004/RESP-005/RESP-006 (layout specialist); motion timing by the motion specialist. This study adds the measured payload tables, the implementation architecture, the QA mapping and the engineering side of those rules.

Observation IDs here use `OBS-<ref#>-EN-<n>` (E = engineering) (EN = engineering; renamed in review 2 from the earlier `-SE<n>` so each specialist has its own suffix: `-HE-` hero, `-EN-` engineering). `OBS-TOOL-EN-<n>` are findings about `tools/capture.py`.

**Survivorship and scope limits (review 2, G9/G13).** The five measured sites are funded brands picked for visual quality; the corpus holds no mediocre or generic page, and the two baselines (n=2) are light only because they have no imagery. Payload and hygiene figures describe what these sites ship, not a distribution of landing pages, so every budget in `engineering-rules.md` is provisional. There is no mobile hero evidence beyond source CSS read for four sites (hero.md Section 1b); mobile transfer was measured on five sites only and, per OBS-TOOL-EN-1, was cache-contaminated unless run alone.

## 0. Method, tools and honesty limits

- Captures: `python tools/capture.py <url> <out> --viewports desktop,mobile --frames ""`, 2026-12-02, Windows, headless Chromium-family browser from `find_browser()`. Desktop = 1440x900 at 1x, mobile = 390x844 at 2x with iPhone UA and touch. Output kept in the scratchpad, not the project. At 09:50 another session was editing `tools/capture.py` (a `--no-js` option) and left a syntax error for a few minutes; the raycast and workos runs were made with a scratch copy of the then-current file with only the broken string literal repaired (`scratchpad/engineering/bin/capture_s.py`). The measuring code (transfer, fonts, overflow, headings) is unchanged between the copies.
- Raw-HTML counts (image attributes, video attributes, landmarks) come from `urllib` fetches of the same five URLs with a generic desktop UA, same day. They describe **server HTML, not the rendered DOM**: Raycast shows 0 `<main>`/`<nav>` in raw HTML and 2 `<h1>` (corrected in review 2: the first version said the second h1 appeared only in the rendered DOM; the raw HTML already contains both, the second inside the HTML-built editor demo, OBS-010-EN-2). Linked CSS was not fetched in the first pass, so `@layer` and `@container` counts from raw HTML are NOT used; in review 2 the CSS of six sites was fetched and scanned for focus rings, forced colours and dark overrides (Section 4.9).
- JS bundles were not read. Whether a site uses framer-motion, GSAP etc. inside a Next/Astro bundle stays UNKNOWN (as in live-site-forensics.md).
- Corpus statistics use the 18 live captures (REF-001..018). REF-019..021, 024..033 are design concepts: no payload, no responsive proof, no a11y proof.

## 1. Verified measurements (capture.py, 2026-12-02)

### 1.1 Initial-load transfer, cold, desktop 1440x900 (first viewport of each run)

| Site | Total KB | Requests | Image | Script | Font | CSS | Media (video) | Other | Console errors | h-overflow |
|---|---|---|---|---|---|---|---|---|---|---|
| Bevel (Webflow) | 3304 | 95 | 1276 | 769 | 18 | 0 | 1194 | Doc 46 | 2 (GTM `singularSdk is not defined`; `play()` AbortError) | no |
| Calendly (Astro) | 4162 | 196 | 568 | 1601 | 349 | 49 | 0 | Fetch 1522, Doc 70 | 0 | no |
| Rayon (Framer) | 2470 | 126 | 1723 | 472 | 198 | 0 | 0 | Doc 78 | 0 | no |
| Raycast (Next) | 2771 | 143 | 1270 | 998 | 335 | 109 | 0 | Doc 51, Fetch 8 | 0 | no |
| WorkOS Atlas (Next) | 909 | 99 | 415 | 326 | 72 | 41 | 0 | Doc 55 | 0 | no |
| **Median / range** | **2771 / 909-4162** | **126 / 95-196** | **1270 / 415-1723** | **769 / 326-1601** | **198 / 18-349** | | | | 3 of 5 clean | 0 of 5 overflow |
| BM-A baseline (unguided, local static) | 175 | 7 | – | 3 | 144 | 14 | – | | 0 | no |
| BM-C baseline (unguided, local static) | 194 | 6 | – | 5 | 138 | 25 | – | | 0 | **yes, desktop 1469** |

Reading: the reference sites are 5-24x heavier than the unguided baselines. Premium look in this corpus is bought with 0.9-4.2 MB, 100-200 requests and 330-1600 KB of script; the baselines are light because they have no imagery and no libraries (RED R10). The skill must not copy reference weight as a norm: it is evidence of cost, not of necessity (see PERF-001 for the budget and the exceed procedure). **Calibration (review 2, G13):** the lightest measured reference is WorkOS (909 KB, 99 requests, 326 KB script, 72 KB font, 41 KB CSS). None of the five references meets PERF-001's static-tier request (60) or script (250 KB) targets, so those numbers are provisional targets for a hand-built page, and PERF-001 adds a framework-calibrated ceiling just above WorkOS. Bevel's 1194 KB "Media" is a hero background video (live-site-forensics: hero `tunnel` mp4). Calendly's 1522 KB "Fetch" is not itemised; `.riv` files are plausible per forensics but NOT VERIFIED.

### 1.2 Fonts actually loaded (document.fonts status=loaded), desktop

| Site | Real faces loaded | Fallback faces listed | Font KB | H1 computed family |
|---|---|---|---|---|
| Bevel | 1 (Inter 600) | 0 | 18 | `-apple-system, ..., Inter, "Segoe UI"` (forensics lists Graphik, Gilroy, Archivo: declared but not loaded in this capture) |
| Calendly | 3 (Geist var, Calendly Sans var, Wulkan Text 500) | 0 | 349 | `"Calendly Sans", system-ui` |
| Rayon | 5 (Geist Mono 600, KMR Waldenburg Regular/Medium/Bold/Halbfett) | 4 `... Placeholder` | 198 | `"KMR Waldenburg Bold", "KMR Waldenburg Bold Placeholder", sans-serif` |
| Raycast | 3 (Inter var, GeistMono var, jetBrainsMono var) | 1 `Inter Fallback` | 335 | `Inter, "Inter Fallback"` |
| WorkOS | 2 (untitledSans 400, 500) | 1 `untitledSans Fallback` | 72 | `untitledSans, "untitledSans Fallback", Arial` |
| BM-A / BM-C | 8 faces (Fraunces 3, Inter 3, JetBrains Mono 2) / 4 faces | 0 | 144 / 138 | – |

Real faces: median 3 (1-5). 3 of 5 references ship a named metric fallback face (`X Fallback` is the `next/font` naming; `X Placeholder` is Framer's). Whether `size-adjust` is set on them is NOT VERIFIED here. Bevel shows that "declared in CSS" and "loaded" differ: check the loaded list, not the stylesheet (TYPO-023).

### 1.3 Flags raised by the tool on reference sites (the references are not an engineering bar)

| Site | Desktop FLAGS | Mobile FLAGS |
|---|---|---|
| Bevel | 2 console/network errors; 2 images missing alt | 2 console/network errors |
| Calendly | none | 2 errors (`ERR_NAME_NOT_RESOLVED`); 5 overflow offenders at right=398 but `horizontalOverflow` false (off-canvas nav; offender list can false-positive, the boolean is the gate) |
| Rayon | 11 links without a real href | 9 links without a real href |
| Raycast | **h1 count = 2** (hero "Your shortcut to everything." plus `<h1>Meeting notes</h1>` inside the HTML-built editor mock, class `AyiUca_editor`; see A11Y-008); 3 buttons without accessible name; 1 link without href | same |
| WorkOS | none | none |

Only 1 of 5 live reference sites passes the tool's own hygiene flags on both viewports. Therefore engineering and accessibility rules must come from standards and measured need, not from imitating the references. This is the main reason A11Y rules are scoped `universal` with GENERAL RECOMMENDATION confidence in most cases.

### 1.4 Page height

18 live captures at 1920: 6946-19185 px, median 11 615 px (refq `identity.page_height_px`). At capture.py widths: desktop 1440 / mobile 390: Bevel 13627/12581, Calendly 11314/18807 (1.66x on mobile), Rayon 12737/13129, Raycast 16032/16026, WorkOS 7564/7976. Page length is not smaller on mobile: do not assume a stacked layout shortens the page.

### 1.5 Server-HTML counts (raw HTML, not DOM)

| Site | `<img>` | w+h attrs | `loading=lazy` | `eager` | `fetchpriority=high` | srcset | alt="" | no alt | `<video>` | autoplay | muted | poster | preload | AVIF / WebP refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bevel | 146 | 1 | 120 | 26 | 2 | 19 | 74 | 0 | 19 | 17 | 9 | 12 | none set | 186 / 0 |
| Calendly | 139 | 28 | 18 | 61 | 0 | 31 | 126 | 0 | 0 | – | – | – | – | 0 / 79 |
| Rayon | 201 | 201 | 4 | 1 | 1 | 152 | 0 | 12 | 3 | 0 | 3 | 1 | 2 none, 1 metadata | 0 / 52 |
| Raycast | 92 | 74 | 39 | 35 | 0 | 63 | 47 | 0 | 0 | – | – | – | – | 0 / 11 |
| WorkOS | 92 | 92 | 92 | 0 | 0 | 0 | 92 | 0 | 0 | – | – | – | – | 0 / 106 |

- Explicit width+height on every image: Rayon (201/201), WorkOS (92/92); partial: Raycast 74/92, Calendly 28/139, Bevel 1/146 (Webflow relies on CSS aspect). Layout stability is a hygiene item at the better-built sites.
- `fetchpriority="high"` appears on 1-2 images at only 2 of 5 sites (Rayon, Bevel). The other three either use framework preload links (Raycast 57 `rel=preload`, WorkOS 75, incl. 3 font preloads) or nothing.
- AVIF is used by 1 of 5 (Bevel, 186 refs, posters); WebP by 4 of 5; none uses `<picture>` (0 in all five). Format choice is made at the CDN/`srcset` level.
- Decorative images carry `alt=""` (WorkOS 92 of 92): the pattern for decorative art is the empty alt, not a missing attribute.
- Bevel: 17 of 19 videos have `autoplay` but only 9 have a `muted` attribute in server HTML (muting may be set by script: NOT VERIFIED); the capture logged a `play()` AbortError.

### 1.6 Rayon video (VERIFIED from raw HTML)

```html
<video muted loop playsinline preload="metadata">
  <source src="https://files.rayon.design/Video/hero-video-mobile.mp4" media="(max-width: 809.98px)">
  <source src="https://files.rayon.design/Video/hero-video-desktop.mp4">
</video>
```
Two other `<video>` elements use `preload="none"`, `muted loop playsinline`, one with a `poster`. No `autoplay` attribute in markup (playback is started by script; not inspected). Next to the hero is `role="tablist" aria-label="Video chapters"`, i.e. the video has a labelled control. Whether `<source media>` selection works in every browser is NOT CHECKED (MDN documents `media` for `<picture>`; the HTML spec's media-element source selection does evaluate it, support has been uneven): a script-selected `src` is the safe equivalent. Mobile-only capture of Rayon transferred no `Media` bytes at load (video deferred by preload), and 2188 KB of images.

### 1.7 Tool findings that change how QA must be run

- **OBS-TOOL-EN-1 mobile transfer is cache-contaminated.** WorkOS in a desktop+mobile run: desktop 909 KB, mobile 55 KB (Font 0, Image 0, Script 0). Run alone: mobile 909 KB, identical to desktop. Rayon: mobile in a two-viewport run 836 KB; alone 2934 KB (Image 2188 KB, more than desktop's 1723 KB because of 2x DPR). So every "mobile" transfer figure in a multi-viewport `report.md` understates cost by up to 16x. In all five two-viewport runs the mobile Font bytes are 0, and Script is 0 on three of five (Rayon, Raycast, WorkOS). QA must run each viewport in its own invocation to read a transfer budget (PERF-001).
- **OBS-TOOL-EN-2 `reducedMotionCss` has false negatives.** A page with `@media (prefers-reduced-motion: reduce)` nested inside `@layer base{}` reports `reduced-motion CSS: False` (local test t3). WorkOS reports False although live-site-forensics counted 7 occurrences in its raw CSS. The check reads only top-level `CSSMediaRule`s. Consequence: use the flag as a positive signal only; confirm negatives with `--reduced-motion` captures and a CSS grep.
- **OBS-TOOL-EN-3 `--no-js` timed out** on a 3-line local page (asyncio `TimeoutError` at the scroll eval, `capture.py` line ~261) on 2026-12-02 10:0x. The feature was being added by another session; treat as unproven until re-tested. No JS-off check could be completed here.
- The `FLAGS:` line does not include `lang`, `title`, `metaViewport`, missing reduced-motion support, transfer budget, or heading order; those are in `report.json` only (or not captured at all). Exit code is always 0.

## 2. The baseline defect: overflow missed by self-QA (RED R11)

Evidence in the project: `benchmarks/runs/BM-C-baseline/capture/report.md` line 7 reads `FLAGS: horizontal overflow (scrollWidth 1469)` with offender `div.ticker right=1469`, mobile `FLAGS: none`, and the page's NOTES.md claims "Checked in headless Edge ... a desktop screenshot at 1440 wide and a mobile layout at 390" without mentioning it. The CSS (`site/css/styles.css:109`): `.ticker{overflow:hidden;transform:rotate(-1deg);margin:0 -2%}` with `body{overflow-x:hidden}` (line 12).

Reproduction (OBS-BM-EN-1, VERIFIED, scratch pages t1/t2, 2026-12-02):

| Page | CSS | desktop 1440 | mobile 390 |
|---|---|---|---|
| t1 | ticker rotated -1deg, `margin:0 -2%`, `body{overflow-x:hidden}` | FLAGS: horizontal overflow (scrollWidth **1469**), offender `div.ticker right=1469` | FLAGS: none |
| t2 | same ticker, no negative margin, wrapper `.band{overflow-x:clip}` | FLAGS: none | FLAGS: none |

Mechanism: 1440 x 1.02 = 1468.8, and rotation grows the box further; `body{overflow-x:hidden}` did not stop the root scrollWidth from growing at desktop; at 390 with mobile emulation the same CSS reported no overflow (the reason was not investigated). Two process failures, not one: (1) the defect appears at one width only, so a builder who checks mobile alone, or looks at a screenshot where the scrollbar is not visible, never sees it; (2) the tool printed the flag and the agent did not read or act on it, because nothing in the process made the FLAGS line a gate and the tool exits 0. The fixes are RESP-006 (construction) and IMPL-006 / IMPL-007 here (gate that reads `horizontalOverflow` from `report.json` on three widths and refuses "done" while any flag stands).

## 3. Corpus patterns (live sites, forensics)

### 3.1 Builders and tooling (live-site-forensics.md, 15 identified sites)

| Builder | Sites | Count |
|---|---|---|
| Next.js | WorkOS, Cap, Cluely, Raycast, Butter | 5 |
| Astro | Artec, Appdeck, Calendly | 3 |
| Framer | Portal, Rayon, Tripsy | 3 |
| Static / custom | Dockset, dusk bot | 2 |
| Webflow | Bevel | 1 |
| Vite | Vovy | 1 |

(The forensics text says "14 sites" in places; its table has 15 rows with data.) Reduced-motion CSS is listed for 12 of 15 (002, 003, 004, 007, 008, 010, 011, 012, 015, 016, 017, 018); absent from the table for 009, 013, 014 (013 Bevel has it in script per capture: `reducedMotionJs` True). The corpus counts as stated in forensics: 12 of 14.

Motion engine, from forensics (HTML/CSS only): 7 of 15 show only CSS keyframes and IntersectionObserver with no library (WorkOS, Cap, Artec, Cluely, Appdeck, Butter, Dockset); 3 are Framer, whose runtime supplies the appear animation (Portal, Rayon, Tripsy); 1 GSAP+ScrollTrigger+Lenis (Bevel; first-load Script 769 KB including GTM); 2 Rive (Calendly, Vovy); 1 Embla carousel (Raycast); 1 unidentified motion script (dusk bot). Total 15. Bundles of Next/Astro sites unread. **Implication for the skill: the default ladder is CSS, then IO, and a library needs a named visual that the lower rung cannot make** (IMPL-004).

Hosting of heavy interactive: Calendly hero is a `.riv` Rive file inside an Astro island with WebP posters (forensics); Vovy imports Rive from a vendor chunk. Both keep a raster poster in the DOM. That is the loading pattern to reuse: poster first, runtime on demand (IMPL-005).

Where the work sits when the brief names a stack: Astro islands (Calendly 45 `astro-island`), `next/font` + `next/image` (WorkOS `X Fallback` faces), Framer (Rayon `Placeholder` faces, 201 images all with width/height, `<source media>` mobile video), Webflow (Bevel with GSAP via CDN). Each produced competent engineering in its own idiom; the skill should use the idiom of the chosen stack rather than force one.

### 3.2 Heavy-asset prevalence

13 of 18 live captures contain 3D renders, glass-3d or 3D icon sets (refq `visual_assets.type`); 10 contain photography; 15 contain product UI built in HTML or as screenshots; 8 device mockups; only 1 record lists `video`, yet raw HTML shows videos on Bevel (19) and Rayon (3) and forensics lists 8 `.mp4` on Artec: video is under-recorded in the image corpus because stills cannot show it. Consequence: the payload risk is in images of 3D/photo/UI mockups (Image median 1270 KB), more than in libraries.

### 3.3 Voids and unfired states (links to SPACE-004)

6 of 18 live captures contain blank runs of 700 px or more (001, 005, 011, 015, 016, 017) and A4/A5 list further unrendered media (010, 013). From the engineering side these are three causes: reveal state armed by CSS before the script runs, lazy media with no placeholder, and pinned runways with no static fallback. Each has an implementation guard in this domain: gate the hidden state behind the observer's own first callback (Artec pattern, motion.md), set `width`/`height` or `aspect-ratio` on every media box, give pinned stages a stacked fallback.

### 3.4 Contrast corpus (links to TYPO-017)

| Group | Headline/body contrast | REFs |
|---|---|---|
| White text on sky/gradient concepts | 1.5-3.7:1 (headline), body 2.1-2.8:1 | 019, 027, 028, 029 (4.2 to 2.0 across 3 lines), 031, 033 (030 is a re-crop of 019 and is not counted twice): 6 of 6 independent designs fail 4.5:1; 4 of 6 (019, 027, 029, 033) fail 3:1 in at least one headline line; only 028 (3.3) and 031 (3.7) clear 3:1 |
| Dark ink on light | 12.9-18.9:1 headline, sub 4.3-7.2:1 | 021, 023, 024, 032 (022 is the live WorkOS hero, the same design as 002) |
| Live sites, low-contrast pieces | 1.06:1 (REF-012 nav pill vs page), 1.38-1.41:1 (REF-005 titles and unread words), ~1.7:1 (REF-011 footer white on grey), ~4.3:1 (REF-012 orange on maroon) | 005, 011, 012 |

OBS-029-EN-1 (own measurement, REF-029 original 1199x666, headline box x370-835, WEAK: box assumed from OBS-029-003): contrast of the white `#fefeff` text against the **background luminance percentiles** behind each line (pixels with luminance below 0.6, excluding glyphs): L1 median 4.45:1, p95-lightest background 3.30:1; L2 median 3.95 / p95 2.67; L3 median 3.29 / p95 2.12. A single sampled pixel (OBS-029-004: 4.2:1 on #087ddd) says the headline passes; the distribution says it fails on the lighter third of the text box. A text-over-image check must use the lightest 5-10 % of the background under the text box, not one point (A11Y-002).

## 4. Implementation recipes

### 4.1 Component architecture for landing pages

Principle: **sections are authored as distinct templates built from shared primitives, with content held as data.** Two failure modes pull opposite ways. (a) Everything inline, tokens scattered: cannot be re-skinned, cannot be audited. (b) One generic `<Section eyebrow title body>` component fed by a content array: forces the identical anatomy the baseline produced (RED R3: eyebrow, serif H2, body, block in every section; R4/R5 numbered 3-card and 3-step grids). The corpus contradicts (b): COMP-003 and TYPO-012 (other specialists) require at most three consecutive sections in one anatomy; REF-018, REF-012, REF-007 vary the section form.

Structure that satisfies both:

- `content` (data): one object per section: `id`, `kind` (a key into the section registry), `heading`, `body`, `media[]` (src, alt, width, height, poster), `cta`, `variant` (layout flag). Copy lives only here. No copy in CSS pseudo-content.
- `primitives` (shared, small): `Container` (one max-width), `Stack`/`Cluster`/`Grid` (gap from tokens), `Media` (img/video/rive wrapper with the dimensions, poster, loading mode), `Heading` (level prop separate from visual size), `Button`/`Link`.
- `sections` (distinct): `Hero`, `ProofStrip`, `FeatureShowcase`, `Pricing`, `Faq`, `FinalCta`, and any number of bespoke ones; each is its own markup, not a prop of one master. The registry maps `kind` to a template; the page is `sections.map(render)`.
- `slots`: a section exposes named slots (`media`, `aside`, `actions`) so the art-directed asset is swapped without touching layout. In static HTML this is a `<template>` or a function returning a string; in React/Astro it is `children`/`<slot name>`.
- `skin` (tokens): see 4.2. A direction change is a token file change plus a different `kind`/`variant` choice, not a rewrite.

Static HTML default (the benchmark environment is `index.html` + `css/` + `js/` + `assets/`, no build): author sections as plain `<section aria-labelledby>` blocks; keep copy in one `content.js` object and render with a tiny template function only if the page has more than ~10 repeated items; otherwise write HTML directly. Do not introduce a build step for a one-page site.

### 4.2 Design tokens as CSS custom properties

Layers: **primitive** (raw values: `--blue-600: oklch(...)`), **semantic** (roles: `--color-bg`, `--color-text`, `--color-text-muted`, `--color-accent`, `--color-focus`), **component** (only where a component needs its own: `--btn-radius`). Components consume semantic tokens only. Groups to define: colour (bg, surface, text, muted, accent, border, focus, scrim), type (families as `--font-display/--font-text/--font-mono`, a fluid scale with `clamp()`, line-heights, tracking), space (a 4/8 base scale `--space-1..10` and section gap `--space-section: clamp()`), radius (a family: `--radius-s/m/l/pill`; concentric rule from better-ui), shadow (`--shadow-1/2/3` plus an image outline token), motion (`--dur-fast/med/slow`, `--ease-out`, `--ease-in-out`, with values from the motion specialist; the plugin copy emil:emil-design-eng states `cubic-bezier(0.23, 1, 0.32, 1)`), z-index layers. One `:root` block, one `@media (prefers-color-scheme)` or `[data-theme]` override block if dark is in scope.

Validation: a grep for hex/rgb literals outside the token block returns nothing in component CSS; changing three tokens (accent, display font, radius) visibly re-skins the page. This is also the lever against the baseline's single-taste problem (RED R1, R2): token values are derived from the chosen direction and named in a comment, not defaulted.

### 4.3 CSS architecture

- `@layer reset, tokens, base, layout, components, utilities;` declared once at the top so the order is explicit and specificity fights vanish. Browsers: cascade layers have been interoperable since 2022 (general knowledge, support NOT re-checked in this session; run the `modern-web-guidance` skill before relying on newer features).
- Logical properties (`margin-inline`, `padding-block`, `inset-inline`, `text-align: start`) so RTL and translated copy do not need a rewrite (better-layout skill).
- Container queries for components that change shape by their own width (card grids, pricing, proof strips): `container-type: inline-size` on the wrapper, `@container (min-width: 36rem)`. Media queries only for page-level chrome (nav, section padding). Reference: Calendly's HTML mentions `@container` (10 occurrences in raw HTML) but linked CSS was not read, so no corpus claim is made.
- `clamp()` with a rem floor and a vw slope for display type and section gaps (TYPO-018); never `vw` alone (zoom breaks).
- Layout primitives that cannot overflow: grid tracks `minmax(0, 1fr)`, `min-width: 0` on flex/grid children, `max-width: 100%` on media, `overflow-wrap: anywhere` on headings that hold long words, `100svh`/`dvh` instead of `100vh`, no `width: 100vw` (scrollbar width), decorative bleed clipped with `overflow-x: clip` on the band that holds it (IMPL-006).
- `prefers-reduced-motion` and `hover: hover` are written next to the animation they affect, not in a trailing block, so deleting the animation deletes the guard (emil-design-eng: "Reduced motion and hover gating ship with the animation").
- No `transition: all`; list properties (better-ui, emil).

### 4.4 Responsive images

```html
<img src="/img/hero-1600.avif" width="1600" height="1000" alt="..."
     srcset="/img/hero-800.avif 800w, /img/hero-1600.avif 1600w, /img/hero-2400.avif 2400w"
     sizes="(min-width: 1200px) 1160px, 100vw" fetchpriority="high" decoding="async">
```
- Hero (the likely LCP element): not lazy, `fetchpriority="high"`, explicit dimensions, `sizes` that match the layout, one `<link rel="preload" as="image" imagesrcset imagesizes>` only if the image is CSS- or JS-discovered. Corpus: `fetchpriority=high` on 2 of 5 (Rayon 1, Bevel 2).
- Below the fold: `loading="lazy" decoding="async"` with width+height. Corpus: WorkOS 92/92, Rayon 201 with dimensions.
- Format: AVIF with WebP fallback via `<picture><source type="image/avif">` when the CDN cannot negotiate (0 of 5 reference sites use `<picture>`; Bevel serves AVIF directly, 4 of 5 serve WebP). In the benchmark environment (no raster tool, photos only from provenance-clear sources) the practical rule is: ship what you have, at the displayed size x2, as WebP/AVIF if converters exist, else a right-sized JPEG/PNG; never a 4000 px original.
- Art direction: `<picture>` with `media` sources only when the crop differs by viewport (device mockup tall on mobile); otherwise `srcset`.
- Decorative art: `alt=""` (WorkOS 92/92). Informative art: a specific alt. Never a missing attribute (`imagesMissingAlt` counts missing, not empty).
- Atmospheric/glass/blur layers: pre-render as one image (gradient-mesh, sky) rather than stacking live `backdrop-filter` layers; blur radius cost grows with area (emil-design-eng line 322 warns of Safari; apple-design plugin copy 193).

### 4.5 Video

- Background/ambient: `<video muted loop playsinline preload="metadata" poster="...">` + `autoplay` only when it is above the fold and the file is small; `muted` must be in the markup for autoplay to be allowed on iOS and Chrome (Bevel: 8 of 17 autoplay videos lack the attribute in server HTML, cause not verified); no audio track in the file; `disablepictureinpicture` optional.
- Mobile variant: a smaller file for narrow screens, chosen by `<source media>` (Rayon, as above) or by script with `matchMedia` before assigning `src` (safer). Target: mobile clip a fraction of desktop bytes, 4-8 s loop, H.264 baseline/main for compatibility; WebM/AV1 as an optional first `<source>`. File-size numbers are in PERF-004 as GENERAL RECOMMENDATION.
- Lazy: below-the-fold videos use `preload="none"` + poster (Rayon 2 of 3) and start on IntersectionObserver; pause when off screen to save battery.
- Reduced motion: show the poster, do not autoplay; offer a play control (A11Y-004).
- Never the only carrier of content: the claim and CTA are live text; the video is a layer.

### 4.6 Rive, Lottie, 3D, canvas

Pattern from Calendly (Rive in an Astro island with WebP posters) and Vovy (Rive vendor chunk): a raster **poster is in the DOM at first paint** with the final dimensions; the runtime and the asset are fetched when the container nears the viewport (IntersectionObserver, `rootMargin: "200px"`), the animation instance is created once, paused when off screen, destroyed on unmount; failure (no WebGL, `Save-Data`, runtime 404, reduced motion) leaves the poster, which must itself read as a finished image. Do not import the runtime in the entry bundle. Libraries named here are options, not defaults: Rive and Lottie suit illustrative product loops; three.js/WebGL costs hundreds of KB and a GPU, and in this corpus 3D appears as pre-rendered images (13 of 18 captures) far more than as live scenes. If a pre-rendered video or sprite sequence gives the same visual, use it.

### 4.7 Dependency policy (smallest tool that achieves the visual)

Ladder, stop at the first rung that works: (1) CSS transitions/keyframes/`@starting-style`; (2) IntersectionObserver + class toggle (Artec: `threshold .2`, `rootMargin 0 0 -10% 0`, VERIFIED); (3) Web Animations API; (4) a small library (Motion/`motion`, Embla for a real carousel); (5) GSAP + ScrollTrigger (free, incl. plugins per the gsap-core skill; Bevel uses 3.15.0) when scrubbed pinning or timeline choreography is the actual visual; (6) Rive/Lottie/WebGL when the asset is the visual. Smooth-scroll libraries (Lenis on Bevel) are never needed for the visual and add scroll-jank risk; AVOID unless the brief demands it. Every added dependency is written in the page's comment with the visual it buys and its transfer size. In the benchmark environment libraries load from a CDN as ES modules only if justified (benchmarks/README), pinned to an exact version. Evidence base: 7 of 15 sites show CSS+IO only and no library; 1 of 15 uses GSAP+Lenis. Native scroll-driven animation (`animation-timeline`) appeared 0 of 6 in the motion specialist's CSS counts; use it as progressive enhancement only.

### 4.8 Stack notes

| Stack | Do | Watch |
|---|---|---|
| Static HTML (default for the benchmarks) | One `index.html`, `css/` with layers, tokens file, `js/main.js` as ES module, `<template>` or plain HTML sections, inline critical CSS only if measured | No build step; no npm; keep imports from one CDN origin with `preconnect`, each pinned to an exact version (IMPL-005) |
| Next.js / React | `next/font` (self-host, adjusted fallback shown as `X Fallback` in 3 of 5 captures) ; `next/image` with the priority/preload prop on the hero (the prop name has changed across majors: check the installed version's docs, NOT CHECKED) and `sizes`; server components for static sections, client components only for interactive islands; `useReducedMotion` for motion | Raycast's second h1 is inside an HTML-built editor mock: one h1 per route and no h1 in mocks (A11Y-008); hydration cost: 998 KB script on Raycast |
| Astro | Static by default; `client:visible` / `client:idle` islands for Rive, carousels and forms (Calendly 45 islands); `astro:assets` Image for srcset | Do not make every component an island |
| Framer | Accept its output but fix: nav items that are `<a>` without href (Rayon 11 dead links), alt on all 201 images, a focus style (2 `:focus-visible` occurrences in Rayon's raw HTML), reduced-motion branches (13 present) | Appear animations run on load for every element (Tripsy 60 `data-framer-appear-id`); keep to the hero |
| Webflow | Custom code embed for tokens/layers; replace Webflow interactions with CSS where possible; set image dimensions (Bevel 1 of 146 has them) | Third-party tags (Bevel GTM threw a ReferenceError in 2 of 2 viewports); Bevel Script 769 KB |

### 4.9 Focus rings, forced colours and dark overrides, read from fetched CSS (review 2)

Method: the CSS of six sites (WorkOS 002, Cap 004, Artec 007, Cluely 008, Raycast 010, Dockset 016), fetched 2026-12-02, was scanned for `:focus-visible` rules, `forced-colors`, `prefers-color-scheme: dark` and `prefers-reduced-transparency`. Contrast is the WCAG formula against white (or the dark colour named); the real adjacent colour on the page was not sampled, so a ring marked "on white" is an assumption.

| Site | `:focus-visible` rules | Ring recipe and colours | Computed contrast | `forced-colors` rules | `prefers-color-scheme: dark` |
|---|---:|---|---|---:|---:|
| WorkOS | 30 | `outline:2px solid`, offset 1-4 px; #2b333b; #0a84ff; black at 50 %; `ring-blurple/30` (#6366f14d); **connect button `outline:2px solid #0003`** | 12.8; 3.65; 3.98; 1.48; **1.61 (fails 3:1)** on white | 0 | 0 |
| Cap | 73 | Tailwind `ring-2` (a box-shadow) in `--blue-9` #0090ff, gray-12, and `#e8ecf4b3` | 3.26 on white; 8.4 on #0a0a0a (assumed) | 0 | 4 |
| Artec | 7 | outline 2 px #0b78fd; 3 px `var(--app-focus-ring-color)` offset 3 px; 2 px #5364a1 | 4.10; 5.67 on white | 2 | 0 |
| Cluely | 24 | outline 2 px offset 2 px #0b0c0e; Tailwind ring with `--ring: 215 90% 81%` (#a3c7fa) | 19.6; **1.73** on white (background of use not verified) | 3 (`outline-hidden`) | 0 |
| Raycast | 28 | `box-shadow:0 0 0 2px #ffffff80` with `outline:none` (15 of 28 rules); one `outline:2px solid #ffc53199` | 5.3 on #08090b (assumed) | 0 | 0 |
| Dockset | 50 | `outline:2px solid var(--focus-ring)`, offset 2-4 px or -2 px inset; `--focus-ring:#3974d5` (light), `#8bbcff` (dark); 6 `outline:none` rules (one is the `:focus:not(:focus-visible)` pair; the others sit on inputs, their replacement style was not checked) | 4.53 on white; 9.07 on #101828 | 2 | 8 (and `prefers-reduced-transparency` 5; WorkOS 1) |

What it shows.
- All six sites ship `:focus-visible` rules, but the presence check passes sites whose ring fails 3:1: WorkOS's connect button (1.61:1) and 30 % blurple ring (1.48:1), Cluely's ring token (1.73:1 on white). Only a computed-contrast check catches this, which is why A11Y-003 validates the ring colour, not the rule count.
- Rings drawn only with `box-shadow` (Raycast 15 rules, Cap's Tailwind rings, Cluely's `ring`) are not painted in forced-colors mode; `outline` is. Raycast and Cap ship no forced-colors rule, so their keyboard focus very likely disappears in Windows High Contrast (inferred from the CSS, not tested in a forced-colors browser). Cluely pairs rings with `outline-hidden` (a transparent outline that forced colours paints), the pattern to copy.
- Forced colours appears on 3 of 6 sites (Artec, Cluely, Dockset), for gradient text, switches and form-control appearance, not for focus. Reduced transparency appears on 2 of 6 (Dockset 5, WorkOS 1).
- Dark mode: Dockset (8 rules) and Cap (4) ship `prefers-color-scheme: dark` overrides; the other four do not. This study has no dark-mode rule beyond the token-layer note in 4.2; colour for dark belongs to the colour specialist.

## 5. QA checks and capture.py mapping

Run order: `python tools/capture.py <site> <out> --viewports desktop` and a **separate** run for `tablet` and `mobile` (OBS-TOOL-EN-1), plus `--reduced-motion` once. Read `report.md` FLAGS, then `report.json`.

| # | Check | Pass threshold | capture.py report field | Covered by tool? | Rule |
|---|---|---|---|---|---|
| Q1 | No horizontal overflow at 1440, 834, 390 | `horizontalOverflow` false and `scrollWidth <= innerWidth` for every viewport; `overflowOffenders` explained | `results[].horizontalOverflow`, `scrollWidth`, `overflowOffenders` | yes (FLAGS) | IMPL-006, IMPL-007 |
| Q2 | No console/network errors from own code | `errors` empty (third-party errors named and justified) | `errors[]` | yes | PERF-006, IMPL-007 |
| Q3 | No broken images, no failed fonts | `brokenImages` empty, `fontsFailed` empty | `brokenImages`, `fontsFailed` | yes | PERF-003 |
| Q4 | Exactly one h1; headings ascend | `h1Count == 1` (counted on the whole DOM, mocks included: A11Y-008); in `headings` no H3 before the first H2 of its block, no level skipped | `h1Count`, `headings` (h1-h3 only) | partial (order is read by eye; h4+ not captured) | A11Y-001 |
| Q5 | Alt on every image | `imagesMissingAlt == 0` (empty alt allowed for decoration) | `imagesMissingAlt` | yes | A11Y-006 |
| Q6 | Accessible names | `unlabeledButtons == 0`, `deadLinks` empty | `unlabeledButtons`, `deadLinks` | yes (buttons, links; not inputs or icon links) | A11Y-006 |
| Q7 | Page language, title, viewport meta | `lang` non-null, `title` non-empty, `metaViewport` true | `lang`, `title`, `metaViewport` | in JSON only, not in FLAGS | A11Y-001 |
| Q8 | Reduced motion handled | `reducedMotionCss` or `reducedMotionJs` true, and the `--reduced-motion` fold/full show all content, no void >=600 px | `reducedMotionCss`, `reducedMotionJs`, `prefersReducedMotion`, images | partial (OBS-TOOL-EN-2 false negatives) | A11Y-004 |
| Q9 | Transfer budget per viewport | `total_kb`, `by_type_kb` and `requests` within PERF-001, from a single-viewport run | `transfer_initial_load.total_kb`, `.by_type_kb`, `.requests` | yes, never in FLAGS | PERF-001 |
| Q10 | Fonts resolve to the intended web fonts | `fontsLoaded` lists the declared families; `computedFamilies.h1/body` not generic | `fontsLoaded`, `computedFamilies` | yes (read by eye) | TYPO-020, TYPO-023 |
| Q11 | Content visible without scroll triggers | full-page image has no run of 600 px of empty rows; fold frame has the H1 and CTA | `*-full.jpg`, `*-fold.jpg`, `*-scroll-motion.jpg`, `truncated` | image review | SPACE-004, IMPL-005 |
| Q12 | JS-off content | with `--no-js` the hero, H1, CTA, nav are readable | `no_js` capture | tool mode unproven (OBS-TOOL-EN-3) | IMPL-005 |
| Q13 | Image/video hygiene | hero has `fetchpriority=high`, no lazy; all `<img>` have width+height; videos muted+playsinline+poster | none | **no**: console snippet in PERF-002/003/004 | PERF-002..004 |
| Q14 | Contrast of text over imagery and UI | body >= 4.5:1, large >= 3:1, UI/focus >= 3:1 at the lightest 5 % of the background under the text | none | **no**: sample the capture with PIL or DevTools | A11Y-002 |
| Q15 | Focus visible and keyboard order | every interactive element shows a >= 3:1 ring when tabbed (computed outline or box-shadow colour, Section 4.9); no trap; order = visual order | none | **no**: manual Tab pass + one screenshot | A11Y-003 |
| Q16 | Landmarks | one `main`, one `nav`/`header`, one `footer`; skip link present | none | **no**: DevTools accessibility tree or console snippet | A11Y-001 |
| Q17 | Target size | interactive boxes >= 24 px (AA), 44 px primary on mobile | none | **no**: console snippet | A11Y-007 |
| Q18 | Layout shift and LCP | CLS <= 0.1, LCP <= 2.5 s on throttled mobile | `load_ms` only (coarse, unthrottled) | **no**: DevTools Performance or Lighthouse | PERF-001, PERF-002 |

Tool extension request for the orchestrator (not done here): add to `CHECKS_JS` image dimension/lazy/fetchpriority counts, landmark counts, `focus-visible` rule presence, interactive target boxes under 24 px, and add `lang`, `title`, `metaViewport` and `reducedMotion` absence to the `FLAGS` line; walk `@layer` and nested rules in the reduced-motion scan; make the `FLAGS` outcome produce a non-zero exit code behind an option (`--strict`); and flush the cache between viewports. These close Q4, Q7, Q8, Q9, Q13, Q16, Q17 at source.

**Extension request for hero checks (review 2, G9; not done here).** The hero rules validate on the rendered DOM; the report has none of these fields yet. Proposed `report.json` fields: `h1: {fontSizePx, lineCount, lineHeightRatio, rect}` at each viewport; `heroPrimaryCta: {rect, backgroundColor, borderRadius, labelContrast}`; `heroButtons` (count of filled hero-body actions); `focusRing[]` (computed outline or box-shadow colour and contrast at each Tab stop); `foldCrossers[]` (hero elements whose rect crosses `innerHeight`, the container edge or the lane edge); `textOverlap[]` (non-text hero objects intersecting text line boxes). Until then each hero rule's Validation is a console snippet or a DOM measurement in the page under test.

## 6. Anti-patterns specific to this domain

1. One master `<Section>` component with eyebrow/title/body props, so the page cannot vary section form (RED R3, R4, R5).
2. Raw colour and size literals across components; a re-skin means a rewrite.
3. `body{overflow-x:hidden}` as the fix for overflow, and a rotated or negatively-margined band outside a clipping container (OBS-BM-EN-1).
4. Declaring done without reading `report.md` FLAGS; trusting a mobile-only look; trusting mobile transfer from a two-viewport run.
5. A 3D/Rive/Lottie runtime in the entry bundle, with no poster and no failure state.
6. Hero image lazy-loaded, or without dimensions; all-lazy pages (WorkOS has 92 lazy images; the first-view ones should be eager).
7. Autoplaying video without `muted`/`playsinline`, no poster, one 8 MB file for every viewport.
8. `will-change` everywhere, `transition: all`, animating `width/top/box-shadow` (emil-design-eng; apple-design).
9. Glass/blur stacks over large areas with no opaque fallback (A11Y-005, PERF-005).
10. Third-party tags that throw errors (Bevel GTM `singularSdk`) or load before first paint.
11. Hiding content by CSS until a script arms it; the page is empty when the script fails (SPACE-004).
12. White text over a sky gradient measured at one pixel (OBS-029-EN-1).
13. A smooth-scroll library added for "feel" with no visual that needs it.

## 7. Open questions

1. **Real-device payload and LCP.** Evidence needed: Lighthouse or DevTools Performance on a throttled mobile profile for the five references (not available here). It would turn the byte budgets in PERF-001 from GENERAL RECOMMENDATION into measured pairs of (bytes, LCP).
2. **Does `<source media>` on `<video>` work in Safari and Firefox?** Evidence: a cross-browser test or current MDN/caniuse (not fetched). Until then PERF-004 recommends script selection.
3. **`prefers-reduced-transparency` support in 2026.** Evidence: current caniuse (not checked). A11Y-005 is CONSIDER until then and keeps a feature-query fallback.
4. **Is `size-adjust` set on Framer `Placeholder` and next/font `Fallback` faces?** Evidence: read the `@font-face` rules in the linked CSS (not fetched).
5. **What are Calendly's 1522 KB of `Fetch`?** Evidence: itemise the request list (capture.py reports only totals by type). If `.riv` files, Rive costs roughly 1.5 MB at load on that page.
6. **`--no-js` mode.** Evidence: re-run after the other session's change is finished.
7. **Are the Bevel mobile/desktop images different files?** Bevel mobile-in-run transferred 3 KB images (cache); a mobile-only run would settle it.
8. **Next `next/image` prop name for the hero in the current major.** Evidence: the installed version's documentation.
9. **Do the focus rings that fail 3:1 sit on a background where they pass?** Evidence: sample the adjacent colour behind WorkOS's connect button and Cluely's `ring-ring` uses in a keyboard-focused capture.
10. **Does focus vanish in forced-colors mode on Raycast and Cap?** Evidence: a forced-colors emulated Tab pass (not run).
11. **Survivorship.** Would a non-curated sample of landing pages show the same payload ranges and hygiene failures? Needs a random draw; until then budgets stay provisional.

## 8. Observations (engineering)

- OBS-013-EN-1 | Bevel | VERIFIED | desktop cold 3304 KB / 95 requests: Image 1276, Media 1194, Script 769, Font 18; 2 console exceptions (GTM `singularSdk`, `play()` AbortError); only Inter 600 loaded.
- OBS-013-EN-2 | Bevel | VERIFIED (raw HTML) | 146 `<img>` (120 lazy, 1 with width+height, 74 `alt=""`), 19 `<video>` (17 autoplay, 9 muted attr, 12 poster), 186 `.avif` refs, 0 `<picture>`.
- OBS-017-EN-1 | Calendly | VERIFIED | desktop 4162 KB / 196 requests (Script 1601, Fetch 1522, Image 568, Font 349); mobile run flagged 2 DNS errors; H1 `"Calendly Sans"`.
- OBS-012-EN-1 | Rayon | VERIFIED (raw HTML) | `<video muted loop playsinline preload="metadata">` with `<source media="(max-width: 809.98px)">` mobile file then desktop file; 201/201 images with width+height; 12 without alt.
- OBS-012-EN-2 | Rayon | VERIFIED | desktop 2470 KB / 126 requests; 4 `... Placeholder` font faces; 11 links without href.
- OBS-010-EN-2 | Raycast | VERIFIED (fetched HTML, review 2) | the second h1 is `<h1>Meeting notes</h1>` inside `div.AyiUca_editor`, the HTML-built product editor demo; the hero h1 is "Your shortcut to everything." (`data-analytics-section="hero"`). Raw HTML and DOM both hold 2 h1.
- OBS-002-EN-2 | WorkOS Atlas | VERIFIED (CSS) | `.g68_qq_connectButton:focus-visible{outline-offset:2px;outline:2px solid #0003}`: black at 20 % on white = #cccccc, 1.61:1 against white, fails 3:1 (WCAG 1.4.11).
- OBS-010-EN-3 | Raycast | VERIFIED (CSS) | 15 of 28 `:focus-visible` rules set `outline:none` and draw the ring as `box-shadow:0 0 0 2px #ffffff80`; 0 `forced-colors` rules.
- OBS-010-EN-1 | Raycast | VERIFIED | `h1Count = 2` (see OBS-010-EN-2), 3 buttons without accessible name; desktop 2771 KB / 143 requests (Script 998, Font 335); `Inter Fallback` face; no `main`/`nav` in raw HTML.
- OBS-002-EN-1 | WorkOS Atlas | VERIFIED | desktop 909 KB / 99 requests; FLAGS none on both viewports; 92/92 images lazy with width+height and `alt=""`; 3 font preloads.
- OBS-029-EN-1 | REF-029 | measured, WEAK box | white headline vs background percentiles: median 4.45 / 3.95 / 3.29, p95 3.30 / 2.67 / 2.12 by line.
- OBS-BM-EN-1 | BM-C baseline | VERIFIED | overflow reproduced (t1) and fixed (t2); see section 2.
- OBS-TOOL-EN-1 | capture.py | VERIFIED | mobile transfer cache-contaminated in multi-viewport runs (WorkOS 55 vs 909 KB).
- OBS-TOOL-EN-2 | capture.py | VERIFIED (t3) | `reducedMotionCss` false for a `@media` inside `@layer`.
- OBS-TOOL-EN-3 | capture.py | VERIFIED (t4) | `--no-js` run timed out on a local page.

## Corrections log (research-review-2)

Reviewer: `research/reviews/research-review-2.md`. Source data re-read: live HTML/CSS of WorkOS, Cap, Cluely, Dockset, Raycast, Artec (scratchpad `motion/h`). Tripsy CSS was not in the fetched set.

| Finding | Status | What changed |
|---|---|---|
| G5 Raycast h1 | fixed | Raw HTML has 2 h1 (verified by counting `<h1` in the fetched file); the second sits in `div.AyiUca_editor`. Section 0, 1.3, 4.8 and OBS-010-EN-1/2 corrected; rule A11Y-008 added (mocks: no h1, `role="img"`/`aria-hidden`, not focusable); A11Y-001 and IMPL-008 re-worded. |
| G7 counts | fixed in this file | Section 3.4 recounted over independent designs (030 = re-crop of 019: 6 of 6 fail 4.5:1, 4 of 6 fail 3:1; 022 = WorkOS, removed from the dark-ink list); A11Y-002 and PERF-005 counts re-sourced from hero.md independent counts. The A6 "11 sky records" count was not recounted. |
| G9 survivorship, machine checks | fixed | Caveat in the header and Open question 11; hero-check extension request added to Section 5 (field list for capture.py; not implemented). |
| G13 budgets | fixed | PERF-001 relabelled PROVISIONAL with two tiers calibrated to WorkOS (909 KB, 99 requests, 326 KB script); PERF-002 hero image weight labelled provisional; IMPL-005 CDN import pinned (`@rive-app/canvas@2.56.0`, version from the npm registry on 2026-12-02, re-check at build); IMPL-006 states the overflow was reproduced as `scrollWidth` in capture.py only. |
| Coverage: focus ring, forced colours | fixed | New Section 4.9 (values extracted from six CSS files); A11Y-003 validates the ring colour (WorkOS #0003 = 1.61:1 fails 3:1); A11Y-005 adds the box-shadow-vanishes-in-forced-colors rule. Dark overrides noted (Dockset 8, Cap 4), no dark rule written (colour specialist). |
| Coverage: mobile | noted | No mobile hero evidence; stated in the header and in hero.md Section 0. |
| ID rename | done | `OBS-xxx-SEn` to `OBS-xxx-EN-n` in both engineering files. Other specialist files that cite engineering IDs must be updated by the integrator. |
| G1, G3, G6, G8, adaptability | n/a here | Hero file only (see hero.md Corrections log). |
| G11 contrast methods | partial | REF-029 numbers here (median 4.45/3.95/3.29, p95-lightest 3.30/2.67/2.12) are labelled by method in 3.4 and A11Y-002; hero.md gives 4.5/3.2 medians by a different crop. Not reconciled to one figure. |
