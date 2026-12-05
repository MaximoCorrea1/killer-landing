# Live-site forensics (VERIFIED source evidence)

Produced 2026-12-02 by the researcher agent: `curl -sL` with a generic desktop UA, HTTP 200, grep over raw HTML and linked CSS. Transcribed by the orchestrator. **Scope limit:** JS bundles were not grepped, so a library absent from this table is NOT proven absent. Raw HTML/CSS kept in the session scratchpad (`scratchpad/h/`), not in the project.

## Per-site evidence

| REF | URL | Builder (evidence) | Fonts (evidence) | Libraries (evidence) | Motion data | Media |
|---|---|---|---|---|---|---|
| 001 dashline | unresolved | – | – | – | – | – |
| 002 WorkOS Atlas | https://workos.com/atlas | Next.js (`_next/static`) | Untitled Sans regular+medium (`untitled_sans_regular-…woff2`, `font-family:untitledSans`); IBM Plex Mono (`font-family:ibmPlexMono`) | none found | `@keyframes atlas-rise{0%{opacity:0;transform:translateY(18px)}}`, setup-card-shimmer, setup-spin, blip-ping, radar-layer-in; `prefers-reduced-motion` ×7 | – |
| 003 Vovy | https://www.vovy.ai | Vite-style (`/assets/*.js`) | Google Fonts: Inter 400-700, JetBrains Mono, Courier Prime, Nunito; `font-family:CS-Mono` | **Rive** (`/assets/vendor-rive-….js`, `riveInit-….js`) | bentoChipIn, bentoSlideUp, gradient-rotate, ht-atmo, firework-burst; `ht-bloom{0%{opacity:0;transform:translate(-50%) scale(.78)}to{opacity:.86;transform:translate(-50%) scale(1.06)}}`; reduced-motion ×2 | – |
| 004 Cap | https://cap.so | Next.js | @font-face: Geist, Geist Mono, Source Serif, Instrument Sans, DM Mono (`--font-ht-serif`, `--font-ht-sans`, `--font-ht-mono`) | none found | ai-title-shimmer, bfDraw, bfPop, bfRise, film-in; reduced-motion ×6 | – |
| 005 "conversation design" | not found | – | – | – | – | – |
| 006 steps & water | not found | – | – | – | – | – |
| 007 Artec | https://artec.app | Astro (`astro-island`, `/_astro/`) | self-hosted Nunito (`/fonts/nunito/nunito-latin.woff2`), Allo (`/fonts/allo/allo-latin.woff2`) | none found | IntersectionObserver reveal setting `data-motion`, `rootMargin:"0px 0px -10% 0px", threshold:.2`; reduced-motion ×14 | 8 `.mp4` (orbit clips), 91 `.webp` |
| 008 Cluely | https://cluely.com | Next.js | EB Garamond (`var(--font-eb-garamond)`), Geist, "forma" | none found | `@keyframes hero-word-rise{0%{transform:translateY(1.25em)}to{transform:none}}`, hero-fade-up, marquee, logos, pulse; reduced-motion sets `.hero-fade-up,.hero-word-rise{animation:none!important}` | – |
| 009 Portal | https://useportal.net | **Framer** (`<meta name="generator" content="Framer 5da54f8"`) | Inter, IBM Plex Mono, Fragment Mono, Perfectly Nineties, "Myfont" | none found | no `framer/appear` block | 114 `.webp`, 79 `.png` |
| 010 Raycast | https://www.raycast.com | Next.js | Inter, Instrument Serif, VT323, JetBrains Mono (variable), Geist Mono (variable) | **Embla** carousel (`embla__slide`) | fadeInUp, nightRider, blink, slideDownAndFade; reduced-motion ×11 | – |
| 011 Appdeck | https://appdeck.ai | Astro v5.18.2 (generator meta) | `--font: "Google Sans", "Open Sans", sans-serif`; Material Symbols | none found | jot-chip-in, jot-column-in, jot-divider-grow, jot-mark-bloom, jot-rules-breathe…; reduced-motion ×1 | – |
| 012 Rayon | https://www.rayon.design | **Framer** (`Framer 2dea36b`) | KMR Waldenburg Regular (124 uses) + Halbfett; Inter | none found | rtr-fade, rtr-move, rtr-tint; reduced-motion ×13 | `<video>` hero-video-mobile.mp4; 52 `.webp`, 484 `.png` |
| 013 Bevel | https://www.bevel.health | **Webflow** (`data-wf-site`) | Graphik (Regular, Medium), Gilroy Bold, Archivo, Numans, Inter | **GSAP 3.15.0 + ScrollTrigger** (`cdn.prod.website-files.com/gsap/3.15.0/gsap.min.js`), **Lenis 1.3.23** (`unpkg.com/lenis@1.3.23`); inline `ScrollTrigger.create` ×3; "rive_text" ×8 | script-driven (`gsap.to`/`gsap.set` inline); no Webflow IX2 | `<video>` hero bg "tunnel" mp4, `.avif` posters |
| 014 Tripsy | https://tripsy.app | **Framer** (`Framer f0b0ee4`) | Inter (48 uses), Fragment Mono, system-ui | none found | Framer appear JSON (below); 60 `data-framer-appear-id` | 116 `.png`, 16 `.jpg` |
| 015 Butter | https://www.butter.video | Next.js | Die Grotesk (`font-family:DieGrotesk`), ABC Diatype (`font-family:ABCDiatype`) | none found | reduced-motion ×1 | – |
| 016 Dockset | https://dockset.app | static, no generator | Open Runde Regular/Bold (`/fonts/OpenRunde-*.woff2`), Newsreader (`/fonts/Newsreader-Latin.woff2`) | none found | `@keyframes hero-drift{0%,to{translate:-2px -2px}33%{translate:3px -4px}66%{translate:-3px 2px}}`, dock-sparkle, widget-wall-drift, home-enter, panel-in; reduced-motion ×15 | – |
| 017 Calendly | https://calendly.com | Astro (`astro-island` ×45) | Wulkan Text, Calendly Sans, Geist | **Rive** (`"type":[0,"rive"],"src":[0,"https://cdn.calendlycms.com/home-multihero-01-scheduling.riv"]`) | trust-bar-logo-in, trust-bar-scroll; reduced-motion ×9 | many `.riv` + `.webp` Rive posters |
| 018 dusk bot | https://dusk.bot | static, custom scripts | General Sans (`/fonts/general-sans.woff2`), Geist Variable, Geist Mono | `/motion.min.js`, `/motion-kit-v2.js` (which library: NOT VERIFIED) | drift, float, mk-marquee, dusk-fade-in, computer-asleep-breathe; reduced-motion ×15 | 17 `.webp` |
| 023 conference vote | not found | – | – | – | – | – |

## Verified motion values

- **Tripsy (Framer appear)**, every entry: `{"initial":{"opacity":0.001,"scale":1,"x":0,"y":0},"animate":{"opacity":1,"transition":{"damping":30,"delay":0.2,"mass":1,"stiffness":400,"type":"spring"}}}`. Counts: stiffness 400 ×82, damping 30 ×82, delay 0.2 ×47, delay 0.4 ×35. Breakpoints: `(min-width:1200px)`, `(min-width:1024px) and (max-width:1199.98px)`, `(max-width:1023.98px)`.
- **WorkOS**: `atlas-rise` = fade from opacity 0 + rise 18 px.
- **Cluely**: per-word rise `translateY(1.25em) → none` (masked line/word reveal); disabled under reduced motion.
- **Vovy**: hero bloom `scale(.78) → 1.06`, opacity `0 → .86` (light bloom behind product).
- **Dockset**: ambient hero drift of ±2–4 px loop (floating widgets), plus sparkle and wall drift.
- **Artec**: scroll reveal via IntersectionObserver, `threshold .2`, `rootMargin 0 0 -10% 0`.

## Cross-site findings (VERIFIED unless marked)

1. **Builders:** Next.js 5 (WorkOS, Cap, Cluely, Raycast, Butter) · Astro 3 (Artec, Appdeck, Calendly) · Framer 3 (Portal, Rayon, Tripsy) · Webflow 1 (Bevel) · static/custom 2 (Dockset, dusk bot) · Vite 1 (Vovy).
2. **Motion is mostly CSS keyframes + IntersectionObserver reveals.** Only Bevel shows GSAP + ScrollTrigger + Lenis in HTML. Rive is used for illustrative product animation (Calendly hero, Vovy). Next.js/Astro bundles were not inspected (framer-motion/GSAP there UNKNOWN).
3. **Reduced motion is the norm, not the exception:** `prefers-reduced-motion` present on 12 of the 14 sites inspected.
4. **Type systems pair a workhorse grotesque with a voice face:** serif accents (Instrument Serif — Raycast; Source Serif — Cap; EB Garamond — Cluely; Newsreader — Dockset) and mono labels (IBM Plex Mono, Geist Mono, JetBrains Mono, Fragment Mono, DM Mono). Brand grotesques are often commercial (Untitled Sans, Graphik, ABC Diatype, Die Grotesk, KMR Waldenburg, Calendly Sans) — licensing matters for reuse; free equivalents (Inter, Geist, General Sans, Instrument Sans, Open Runde) appear on the same sites.
5. **Rounded sans for friendliness:** Open Runde (Dockset), Nunito (Artec, Vovy), Google Sans (Appdeck) — consumer/friendly products.
6. **Entrance motion is short and small:** rises of 18 px or ~1.25em, springs stiff (400/30), stagger delays 0.2/0.4 s, ambient drift of a few px. No evidence of large, slow, theatrical entrances.

## Not verified / blocked

- REF-001 dashline: dashline.com ("R&D house for AI") and dashline.ai ("Compliant AI…") found; neither contains the screenshot headline. Identity unresolved.
- REF-005, REF-006, REF-023: not found after ≥2 searches each.
- REF-011: live h1 is now "Sleep easy. The job is still getting done." — the screenshot predates the current copy or shows another page.
- JS bundles not inspected; Calendly `.riv` URLs read from attributes, not fetched; Butter's "Remotion" mentions are page text, not usage evidence; Portal/Rayon Framer appear data not extracted.
