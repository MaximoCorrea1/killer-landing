# Motion and interaction: domain study

Specialist: motion. Date 2026-12-02. Rules are in `research/specialists/motion-rules.md` (prefixes MOTION, INTERACT).

Three evidence tiers are kept apart everywhere. **T1 OBSERVED** = my own `tools/capture.py` runs on live sites, desktop 1440x900, frames labelled 0/120/240/480/960/1920 ms (scheduled after DOMContentLoaded on a warm reload; see "Timing resolution" in 1.1: the labels are not wall-clock times). **T2 SOURCE** = values read from live HTML/CSS: the rows in `research/live-site-forensics.md` (marked FX) plus values I read myself from the CSS of six sites on 2026-12-02 (marked S, scratch copies in `scratchpad/motion/h/`; JS bundles were not read except inline scripts). **T3 INFERRED** = still-image clues in the records' `motion.inferred` (every one is WEAK or STRONG-that-something-exists, never a timing). A still never verifies motion.

**Sample caveat.** The corpus is a curated, survivorship-biased sample: pages were collected because they look premium, and pages with clumsy or absent motion are mostly missing. Every "N of 6 sites" below counts that sample (and six sites, not the web); it shows what well-regarded pages ship, not what converts or what is safe. Rules lean on the skills and on mechanism first and use the counts as illustration.

---

## 1. Evidence

### 1.1 T1 observed (capture.py, `scratchpad/motion/<site>/`)

| Site | What the frames show | Interpretation |
|---|---|---|
| tripsy.app | f0: hero blank. f120: H1 ghosted (about 20% opacity), awards and phone already present. f240: H1 full. Scroll probe: content static. | H1 goes from ghosted to full between two labelled frames (f120 to f240). The labels are not wall-clock, so the real time cannot be read; the source delay (0.2 / 0.4 s) plus the derived 0.27 s settle is at least 0.47 s, which is longer than f240 suggests. Treat the frames as "ordering and eventual state", not timing. |
| cap.so | f0: whole hero (H1, pills, nav) soft and low-contrast, blurred. f120: crisp. Scroll strip: top nav is now a compact bordered pill. | Blur-to-sharp plus fade entrance: blurred in the first frame, crisp in the second. The source shows H1 `--d:.1s`, so the real duration cannot be derived from f120 (labels are not wall-clock). Cold first paint was not measured. Nav changes state on scroll. |
| cluely.com | f0: line 1 words mid-rise, masked (clipped at the baseline), line 2 not yet. f120: both lines done. f480: subcopy faint. f960: subcopy and blue CTA visible, product window rising. | Per-word masked rise, then a fade-up of the divider (1.0 s, decorative `<hr>`) and the H2 sub-copy (1.2 s). The blue CTA is `#download-button` with inline `opacity:0;transform:translateY(16px)`, revealed by script at a time this study did not read (JS bundle not fetched); T1 sees it by f960 but the label is not wall-clock. See S below. |
| cluely.com `--reduced-motion` | f0/f120: H1 fully in place (no rise), lower page not yet painted (image still loading). f240: sub and mountains present. f1920: CTA and window present. | Rise and delayed fade-up are gone; text is readable from first paint. The late mountains and window are image loading, not choreography (cold network run). Caveat: one run each. |
| raycast.com | f0: H1 at about 50% grey, ghost CTA. f480: sub copy appearing. f960: nav "Log in / Download" appear, all text full. Scroll probe: the clipboard-filter demo types characters with a caret between frames. | Staggered 1 s fade-up chain (S: 0/0.2/0.35/0.5 s) and a looping product-UI typing demo. |
| dockset.app | f0: 4 of 9 hero widgets visible; f120: nearly all; f120-f1920: widgets shift 2-4 px between frames. Scroll probe: a pinned macOS-desktop stage with a dock mock fills the viewport. | Staggered widget fade-in, ambient drift confirmed visually (S: 9 s loop). |
| artec.app | Hero already settled at f0. In the phone mock the score counter ticks 72, 78, 80, 81 across the frames. | Product-UI micro-animation (number tick) runs on load; H1 word reveal finished before f0. |
| workos.com/atlas | f0: H1 full, CTA ghosted. f120: emoji tiles begin entering from the bottom edge, then spread over the hero through f1920; a red alert chip appears by f1920. | CSS rise on text (S: 0.8 s) plus a 1 s "radar layer in" of the icon field. |
| bevel.health | Hero text static from f0 (no entrance). Phone and watch rise in between f960 and f1920, a QR card appears. Colour-wave video behind. 4 console errors incl. `AbortError: play() request interrupted by a new load request`. | Product entrance is script-driven (GSAP), copy is not animated. The `play()` race is a real bug class. |

**Timing resolution (read before citing any millisecond from section 1.1).** `tools/capture.py` takes each frame as a full PNG screenshot over CDP, one after another; its loop sleeps until the scheduled label time and does not sleep when it is already late, and no real timestamp is stored. So a frame labelled 120 ms was taken at or after 120 ms, by an unmeasured amount, and the spacing between frames is unknown. Timing below about 300 ms (a 100-200 ms entrance, a 40 ms stagger, "finished within the first frame") cannot be read from these strips. What the strips do show: ordering (which element appears before which), the final state, and whether something is hidden at the first frame. Two cross-checks confirm the over-read risk: Tripsy's source delay 0.2/0.4 s plus a 0.27 s settle is at least 0.47 s yet the H1 looks full at "f240", and Cap's H1 `--d:.1s` yet the H1 looks crisp at "f120".

Blank-region probe (`blank.py`, rows with pixel stddev under 1.5 over 400+ px, on `desktop-full.jpg` after capture.py's scroll-through): tripsy 0 %, cap 0 %, cluely 0 %, artec 0 %, workos 0 %. Raycast and Bevel show natural dark gaps (Raycast 25 % of rows are plain black by design; Bevel 13 %, two runs of 820 and 920 px at y 10180 and 12300). **Dockset keeps a 1660 px void (y 880-2540) in `full.jpg` although its scroll probe shows a pinned stage there.** Lessons: (a) the corpus voids (REF-011 46 %, REF-005 38 %, REF-016, REF-017, REF-015) are mostly a stitching artifact; capture.py's scroll-through fires most reveals. (b) A sticky or pinned stage can still be missing from `full.jpg`; only `scroll-motion` proves it. Never judge the empty bands of the 33 stills as design.

Reduced-motion comparison (cluely vs cluely-rm): see row above. Report flags confirm `Reduced motion emulated: True` and that capture.py forces `no-preference` by default. In the report, the line `reduced-motion CSS: True · JS: False` is `reducedMotionCss` and `reducedMotionJs` (does any inline script mention `prefers-reduced-motion`); `JS: False` does NOT mean JavaScript was disabled. The no-JS marker is the report footer line "JavaScript was DISABLED for this capture (--no-js)".

Settle metric (mean abs difference to the last frame, 0-255 scale, `strip.py`): all sites decay monotonically to 0 by the last frame, but none reaches near 0 before the f960 frame on the hero strip (tripsy 5.0 at f960, cap 6.1, dockset 4.5, workos 5.3, artec 4.4, raycast 2.8, bevel 13.8). Reading, with the timing caveat above: the hero is still changing in the late frames on every site tested (some of that is image loading, not choreography); the settle point (not the start) is what to budget.

### 1.2 T2 source-verified values

FX = `research/live-site-forensics.md`; S = specialist read of CSS/inline JS, 2026-12-02.

| Site | Value | Kind | Src |
|---|---|---|---|
| Tripsy (Framer) | appear: opacity 0.001 to 1, spring stiffness 400, damping 30, mass 1; delay 0.2 s (47x) or 0.4 s (35x); 82 entries | entrance | FX |
| Tripsy, derived | zeta = 30 / (2 sqrt(400)) = 0.75, natural freq 20 rad/s, overshoot about 2.8 %, 2 % settle about 0.27 s | DERIVED, not a source value | calc |
| WorkOS | `.atlas-rise{animation:.8s cubic-bezier(.16,1,.3,1) both atlas-rise; animation-delay:var(--rise-delay,0s)}`; keyframe opacity 0 + translateY(18px); `--rise-delay` 0.08 / 0.12 / 0.16 s (h1 / sub / next) | entrance | FX + S |
| WorkOS | radar-layer-in 1 s `cubic-bezier(.72,.01,.16,1.01)`; shimmer 1.4-1.55 s infinite; scale pop `.5s cubic-bezier(.34,1.56,.64,1)` + opacity .2 s; nav mobile menu .2 s | layered/ambient | S |
| Cluely | `hero-word-rise` translateY(1.25em) to none, **0.55 s cubic-bezier(.22,1,.36,1)**, per-word delay 0 / .1 / .2 / .3 / .4 s (5 words); `hero-fade-up` opacity 0 + translateY(8px), **0.5 s ease-out**, used by two elements: the decorative divider `<hr class="hero-fade-up hidden h-px w-96 ... lg:block">` at **1.0 s** and the H2 sub-copy at **1.2 s**; reduced motion sets both classes to `animation:none!important`. The CTA is neither: `<div id="download-button" style="opacity:0;transform:translateY(16px)">` hidden by inline style in the served HTML and revealed by script (bundle not read, reveal time unknown) | entrance | FX + S (re-verified in `cluely.html`, 2026-12-02) |
| Cluely | marquee `translateX(-50%)` **20 s linear infinite**; logos strip **60 s linear infinite**; hover/press `transform .16s ease-out`; opacity .3s ease-in-out | marquee, hover | S |
| Raycast | `fadeInUp` opacity 0 + translateY(20px), **1 s both**, delays 0 / .2 / .35 / .5 s (non-uniform); `slideIn .7s var(--delay) cubic-bezier(.215,.61,.355,1) forwards`; `visualEnter .4s cubic-bezier(.4,0,.22,.96)`; `slideDownAndFade` translateY(-2px) for menus; typing caret `step-end` 1.1 s; shake .3s x2; hover transitions mostly `.2s`/`.3s` color, opacity, transform; `transition: all` written out 17 times (the only site with the shorthand; Tailwind `transition-all` appears on others, see counts below); Embla carousel (FX) | mixed | S |
| Cap | `bfRise` translateY(14px); `bfRiseFrame` opacity .35, translateY(32px), scale .965 to rest; `bfPop` scale .4 to 1.25 to 1 (overshoot); `capFadeIn .2s ease-out`; marquee **30 s linear**; `ht-cursor-drift 5s ease-in-out infinite`; press `scale .12s` / `.18s`; prefers-reduced-motion x6 | mixed | FX + S |
| Dockset | `hero-drift` **9 s ease-in-out infinite**, `translate` between (-2,-2), (3,-4), (-3,2) px, per-particle durations such as 13 s with negative delay; **`animation-play-state: paused` unless `.home-hero[data-in-view]`**; `home-enter .36s cubic-bezier(.22,1,.36,1) backwards` opacity + blur(4px) to none; `panel-in .14s ease-out` translateY 3px; `menu-arrive .18s cubic-bezier(.2,.8,.2,1)`; `widget-wall-drift 80s linear infinite paused`; sparkle 6 s; hover on floaters `transform .44s cubic-bezier(.2,1.5,.35,1)` **gated by `(hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference)`**; `<details>::details-content` transition; `@starting-style` x2; focus ring `2px solid var(--focus-ring); outline-offset:3px`; reduced-motion x15 | ambient, hover | FX + S |
| Artec | IO `rootMargin "0px 0px -10% 0px"`, `threshold .2`; **hidden state exists only under `[data-motion]`, which the IO callback sets, and inside a `prefers-reduced-motion: no-preference` query**: `[data-motion] [data-lander-words]:not([data-seen]) .word>span{opacity:0;transform:translateY(110%)}` (word clipped by `overflow:hidden` wrapper); `_rise .42s`; `sweep-fill .34s cubic-bezier(.3,.7,.3,1)` at `1.3s + n*0.3s`; reveal transition `.9s cubic-bezier(.2,.8,.2,1)`, text `.12s` later; scroll-linked "rise" offset **72 px max over 0.42 of viewport height**, rAF-throttled, passive scroll; tiles flagged `data-live` at intersection ratio 0.3 (media plays only when live); video logic skipped when reduced motion or `navigator.connection.saveData` | scroll reveal | FX + S |
| Bevel | GSAP 3.15.0 + ScrollTrigger (`ScrollTrigger.create` x3, `scrub: defaultScrub`, `start "top bottom"`), `new Lenis()` default options, `gsap.to(".banner",{yPercent:300,duration:.3,ease:"power2.out"})` | pinned/scrub | FX + S |
| Vovy | `ht-bloom` scale .78 to 1.06, opacity 0 to .86; Rive vendor bundle | ambient, Rive | FX |
| Calendly | Rive `.riv` heroes + `.webp` posters; `trust-bar-scroll` | Rive, marquee | FX |
| dusk bot | `mk-marquee`, `drift`, `float`, `computer-asleep-breathe`; `/motion.min.js` (library NOT VERIFIED) | marquee, ambient | FX |

Six-site CSS counts (Cluely, Raycast, Cap, WorkOS, Dockset, Artec; S): `:focus-visible` rules 6 of 6 (12 to 83 each); `(hover:hover)` gating 6 of 6 (3 to 12); `animation-timeline` (CSS scroll-driven) **0 of 6**; `will-change` 6 of 6 (1 to 11); **`transition-property: all` declared in 5 of 6** (recounted from the fetched CSS: Raycast 17 written as `transition: all ...`; Tailwind `.transition-all` rule present in Cluely 1, WorkOS 1, Artec 1; Cap 4, including a global `a{transition-property:all}` rule and a `placeholder:transition-all` variant; Dockset 0). The `transition-all` utility class is actually used in the served markup of Cluely (14 occurrences of the string) and Cap (5), not in WorkOS or Artec HTML; `@starting-style` 2 of 6; `::details-content` 1 of 6; `prefers-reduced-motion` 6 of 6 (1 to 15 rules; Cluely 1). FX adds: reduced motion on 12 of 14 sites inspected.

Easing counts, same six CSS files (`cubic-bezier(...)` occurrences, 179 in total; inline `<style>` and style attributes not included): `(.4,0,.2,1)` 65 (Cap 59, mostly the Tailwind default), `(.23,1,.32,1)` 21 (Raycast only), `(.22,1,.36,1)` 16 (WorkOS 12, Artec 2, Cap 1, Dockset 1), `(.16,1,.3,1)` 13 (Raycast 6, Cap 3, WorkOS 3, Artec 1), `(0,0,.2,1)` 10, `(.34,1.56,.64,1)` 8, `(.4,0,.22,.96)` 7 (Raycast), `(.2,.7,.2,1)` 6 (Artec). Out-expo family `(.16,1,.3,1)`, `(.22,1,.36,1)`, `(.23,1,.32,1)`: 48 of 179 occurrences, present on 5 of 6 sites (not Cluely's CSS file, whose `(.22,1,.36,1)` is in inline style attributes). The corpus does not converge on one curve: the largest single count is the Tailwind default, and Raycast and Cap each have a different dominant curve. The token set in 2.1 is a recommendation drawn from the out-expo family, not what the sites share.

### 1.3 T3 inferred from stills (records' `motion.inferred`, 24 records have rows, REF-020 and REF-030 none; keyword-tagged, treat counts as approximate)

| Pattern | Records | Verified by T2? |
|---|---|---|
| Edge-clipped logo/card/chip rows (marquee or carousel) | 001, 002, 007, 012, 015, 017, 018, 019 (8) | Marquee verified on Cluely, Cap, Calendly, dusk bot. |
| Card carousels with arrows/dots, edge bleed | 001, 006, 009, 010, 012, 013, 016, 017, 019, 021 (about 10) | Embla on Raycast (FX). |
| Tabs / segmented switch of a demo | 003, 004, 011, 012, 013, 015, 016, 017, 019 (9) | no |
| Accordion / FAQ | 001, 004, 006, 008, 013, 016, 017 (7) | `::details-content` on Dockset (S). |
| Pinned / sticky / scroll-linked states | 001, 005, 011, 012, 014, 015, 016 (7) | Bevel ScrollTrigger (FX); Dockset pinned stage (T1). |
| Unfired reveal or void in the capture | 001, 003, 004, 005, 007, 010, 011, 012, 013, 015, 016, 017 (about 12; voids of 1200-8908 px in 001, 005, 011, 015, 016, 017) | capture.py shows most resolve after scroll-through (T1). |
| Typing / live product-UI demo | 003, 004, 007, 008, 010, 011, 015, 018, 023 (9) | Raycast and Artec observed (T1). |
| Ambient float / drift / parallax / tilt | 002, 004, 005, 006, 007, 009, 013, 014, 016, 018 (about 10) | Dockset, Cap, WorkOS, Vovy (T2). |
| Scroll-linked word-by-word text reveal | 005, 010 (2) | Cluely/Artec word masks are on-load / IO, not scroll-scrubbed. |
| Draggable compare slider | 008 | no |

Reading across the three tiers: the *kinds* of motion in the corpus are few (entrance rise, word mask, ambient drift, marquee, tabbed or typed product demo, one pinned/scrubbed story) and their *parameters* are conservative (T2: 8-20 px rises, 0.4-1.0 s ease-out entrances, 9-80 s ambient loops, 0.12-0.3 s controls).

---

## 2. A motion system (tokens)

Each number says what kind it is: baseline (safe default), observed (a site's value), contextual.

### 2.1 Easing

| Token | Value | Use | Source |
|---|---|---|---|
| `--ease-out-expo` | `cubic-bezier(.16,1,.3,1)` | hero and section entrances, 0.6-0.9 s | WorkOS (.8 s) |
| `--ease-out` | `cubic-bezier(.22,1,.36,1)` | word rises, panel-in, default entrance | Cluely (inline), Dockset, WorkOS, Artec, Cap (inline); close to Raycast's 21x `.23,1,.32,1` and emil `.23,1,.32,1` (plugin emil-design-eng L112) |
| `--ease-soft` | `cubic-bezier(.2,.8,.2,1)` | scroll reveal transitions, menus | Artec, Dockset |
| `--ease-in-out` | `cubic-bezier(.77,0,.175,1)` | on-screen movement, scrubbed morphs | emil L115 |
| `--ease-overshoot` | `cubic-bezier(.2,1.5,.35,1)` | decorative hover only | Dockset hover .44 s; WorkOS pop `(.34,1.56,.64,1)` |
| `linear` | | marquee, progress, rotate, scrub | Cluely, Cap, Dockset; emil animate SKILL L107 |

Never `ease-in` for UI (emil L121). Measured on the curves (my calc): `(.16,1,.3,1)` reaches 50 % of travel at 10 % of the time, 90 % at 33 %, 98 % at 54 %; `(.22,1,.36,1)` 13 / 37 / 58 %; CSS `ease-out` 34 / 74 / 89 %.

### 2.2 Duration

| Role | Baseline | Observed | Note |
|---|---|---|---|
| Press | 100-160 ms | .12 s and .18 s (Cap), .16 s (Cluely), .18 s (Dockset) | apple L36-42 100 ms; emil L129 100-160 ms |
| Hover / color / opacity | 150-250 ms | .2 s, .3 s (Raycast), .16 s (Dockset), .3 s (Cluely) | |
| Menu / popover / panel | 140-200 ms | .14 s, .18 s (Dockset), .2 s (WorkOS) | emil L130-132 |
| Micro entrance (word, chip) | 400-600 ms | .36 s (Dockset), .42 s (Artec), .55 s (Cluely), .4 s (Raycast) | declared duration; 90 % arrives about 140-210 ms in |
| Hero / section entrance | 600-900 ms | .8 s (WorkOS), .9 s (Artec), 1 s (Raycast) | 90 % arrives at 33-37 % of the duration |
| Ambient loop | 5-13 s per cycle (drift), 20-80 s (marquee) | 9 s Dockset, 5 s Cap cursor, 6 s sparkle, 20/30/60/80 s marquees | |
| Spring (Framer) | stiffness 400, damping 30 | Tripsy 82x | about 0.27 s to settle (derived) |

### 2.3 Distance, delay, stagger

| Token | Value | Observed |
|---|---|---|
| Rise distance, text and cards | 8-20 px, or about 1.25em for a masked word | 8 (Cluely sub), 14 (Cap), 18 (WorkOS), 20 (Raycast), 1.25em (Cluely word), 110 % of word height (Artec) |
| Rise distance, large frame (product window) | up to 32 px plus scale 0.965 and start opacity 0.35 | Cap `bfRiseFrame` |
| Scroll-linked parallax offset | at most about 72 px | Artec |
| Stagger step in a group | 40-100 ms (word / line level), 150-300 ms (block level) | 40 ms (WorkOS delays .08/.12/.16), 100 ms (Cluely words), 150-200 ms (Raycast), 300 ms (Artec bars) |
| Time from first paint to last hero item settled | at most about 1.5 s for text and the primary CTA (general recommendation, 2 s hard ceiling) | Cluely H2 sub-copy 1.2 s + .5 s = 1.7 s (the long end; its CTA time is unknown, JS-revealed); WorkOS .16 + .8 = about 1 s; Raycast .5 + 1 = 1.5 s |
| Delay layers | two tiers (0.2 / 0.4 s) | Tripsy |

Cluely is the strongest tension in the corpus, but not the one first reported. The 1.0 s item is a decorative divider and the 1.2 s item is the H2 sub-copy (`hero-fade-up`, `animation: ... 0.5s ease-out 1.2s both`), so the sub-copy lands 1.7 s after load. The CTA (`#download-button`) is a different mechanism: the served HTML carries `style="opacity:0;transform:translateY(16px)"`, so it is hidden until script runs and stays hidden when JavaScript fails. That makes Cluely itself a violation of MOTION-001 (hidden base state, no JS fallback), not evidence for a delayed-CTA pattern; its CTA reveal time is unknown (bundle not read). "Primary CTA visible by about 1.5 s" stays as a general recommendation (emil choreograph: never block the action), not as an observation of Cluely.

### 2.4 Declared duration versus perceived duration

Out-expo curves front-load the movement. `.8 s` WorkOS reaches 90 % at about 263 ms and 98 % at 434 ms; Cluely `.55 s` reaches 90 % at about 206 ms. So a "long" marketing entrance can obey the spirit of emil's under-300 ms rule: the eye sees arrival in about a quarter second and only a sub-pixel tail runs on. Declare the long duration, choose an out-expo curve, and check the 90 % point.

---

## 3. Patterns

### 3.1 Entrance choreography (hero)

Observed order, three sites with data:
- WorkOS: H1 (+0.08 s) then sub (+0.12 s) then CTA (+0.16 s): one gesture, 40 ms steps, 0.8 s each (S).
- Cluely: five H1 words 0.1 s apart, 0.55 s each (a wave), divider at 1.0 s and sub-copy at 1.2 s (a second beat after the headline is read); the CTA is JS-revealed at an unknown time; product window after that (T1 later frames).
- Raycast: tagline 0.2 s, actions 0.35 s, version 0.5 s, each a 1 s 20 px fade-up (S); nav items appear last (T1 f960).
- Tripsy: two-tier delay (0.2 / 0.4 s) over a stiff spring: simplest possible grammar (FX).
- Cap and Dockset: entrance is a **fade plus blur(4 px) to sharp** (Dockset `home-enter` .36 s; Cap f0 blurred in T1) which avoids any position movement.
- Bevel: copy does not animate; the product (phone, watch) rises late (GSAP) (T1).

Cast (emil choreograph SKILL L26-28, L74-75): Lead = H1; Support = sub, CTA, proof; Decoration = badges, glow (fade only); Static = nav and containers. One entrance per container. Non-uniform steps. Marketing moments may use 100-150 ms steps on 0.5-0.6 s entrances (L75). Choreography must never block clicking (rule 4 of that skill). No corpus site was shown to block clicking with a timed delay; Cluely's CTA is hidden by inline style until script runs, which is a no-JS failure (MOTION-001), not a choreography delay.

### 3.2 Scroll reveals

Artec is the reference implementation (S): one IntersectionObserver `threshold .2`, `rootMargin 0 0 -10% 0`, `unobserve` after first intersection, hidden state armed by the observer's own first callback and only when `prefers-reduced-motion: no-preference`, reveals as masked word rises and `.9 s` soft-out transforms. Add a separate rAF scroll-linked rise (max 72 px) on card groups. No site of six uses CSS `animation-timeline`, so scroll-driven CSS is **unproven in the corpus**; it is a progressive enhancement, not a dependency.

Corpus failure mode: still captures show 1200-8908 px voids and 15-25 % opacity blocks (REF-010 OBS-010-013, REF-011 OBS-011-017, REF-013 OBS-013-022). T1 shows the capture tool resolves most by scrolling; the real-user risk remains for JS failure, print, no-IO environments and fast scrollers. The rule is: content visible without JS, hidden state armed by working JS.

### 3.3 Ambient motion

- Drift: Dockset 9 s `ease-in-out` loop, +-2-4 px, `translate` property, paused until in view (S). The amplitude is deliberately below the level where the eye tracks it.
- Bloom: Vovy `scale .78 to 1.06`, opacity to .86 (FX), one-shot light behind the product.
- Ambient cadence: apple L213 asks to avoid slow oscillation near 0.2 Hz (5 s) *under reduced-motion contexts*; Dockset's 9-13 s loops (0.08-0.11 Hz) and Cap's 5 s cursor drift sit on either side. Under default motion ambient is a design decision; under reduced motion it is removed.
- Shimmer (WorkOS, Cap, Raycast): loading and AI-working signals, 1.4-1.55 s, `ease-in-out` or linear.

### 3.4 Hover, press, focus

Observed counts (S, six sites): hover gated by `(hover:hover)` 6/6; `:focus-visible` 6/6 (Dockset ring 2 px solid, 3 px offset); press scale present in Cap (.12 s/.18 s), Cluely (`transform .16s ease-out`), Dockset (.18 s); Raycast writes `transition: all` 17 times and Tailwind's `transition-all` utility is present in Cluely, Cap, WorkOS and Artec CSS (5 of 6 sites declare `transition-property: all` somewhere; section 1.2): it is common in the sample, and the skills still say list properties. Skills: press `scale(0.97)` 100-160 ms (apple L36-42, emil L199-213, range 0.95-0.98), hover only on fine pointers (emil L558). Touch gets no hover; everything revealed on hover must also be reachable by tap and keyboard.

### 3.5 Marquees and logo bars

Verified: duplicate track translated `-50%` linear (Cluely 20 s and 60 s, Cap 30 s, Dockset wall 80 s paused until in view). T3: 8 records show an edge-clipped row. Craft details: edge fade mask, pause on hover and a visible pause control (REF-018 "pause the tape", OBS-018-022), static fallback under reduced motion. A logo bar is proof, not decoration: a static wrapped grid is an acceptable and often better version (A4 notes that REF-019's row is borrowed brands, OBS-019-012).

### 3.6 Sticky / pinned storytelling

Verified: Bevel GSAP + ScrollTrigger + Lenis (FX, S: `scrub`, start `top bottom`, default Lenis). Observed: Dockset has a pinned stage (T1 scroll strip) built without a library visible in the HTML (library NOT VERIFIED). T3: REF-001, 005, 011, 015, 016 imply pinned scenes. REF-011 is the cautionary data point: 8908 of 19185 px (46 %) are scroll runway (OBS-011-017). Consequences: the story must work as a static stack (no JS / reduced motion / small screens), the runway must be proportional to the number of states, and QA must use `scroll-motion` frames because `full.jpg` can drop sticky stages (Dockset 1660 px void).

### 3.7 Interactive demos and product-UI micro-animation

T1: Raycast typing/filter demo, Artec number tick and phone mock, WorkOS icon field and alert chip. T2/T3: Cap tabs + "Click me" demo (OBS-004 inferred), REF-018 "a live demo. click around.", REF-015 timeline with play control, REF-008 drag handle. Pattern: a product UI that *performs a 3-8 s loop* (type, filter, count, scan line) is the highest-information motion on a landing page and is justified by emil "explanation" purpose (L89). Rive (Vovy, Calendly) is used for illustrative loops with `.webp` posters.

---

## 4. Conflicts resolved

| Conflict | Resolution |
|---|---|
| emil "UI animations under 300 ms" (plugin emil-design-eng L135) vs 0.55-1.0 s entrances | Frequency gate: the rule governs controls seen many times; a landing page is seen once, "Rare/first-time ... can add delight" (L75), "Marketing/explanatory: can be longer" (L133). In addition the out-expo curves put 90 % of travel inside about 200-260 ms (section 2.4). Controls (press, hover, nav, accordion) stay 100-300 ms. |
| emil stagger 30-80 ms (L645) vs Cluely 100 ms, Raycast 150-200 ms | Same skill family: choreograph L74-75 allows 100-150 ms steps on 0.5-0.6 s entrances in marketing moments, 30-80 ms in product UI. |
| apple "avoid slow looping near 0.2 Hz" (L213) vs ambient drift | That sentence sits in the reduced-motion section: obey it under `prefers-reduced-motion`. Under default motion keep loops slow (9 s+), small (+-4 px), off-screen-paused. |
| apple "restraint" (principles L256) vs marketing expression | Landing skill owns intent; apple is the quality bar for feel. |
| emil scroll-reveal recipe hides content by default (`.reveal{clip-path:inset(0 0 100% 0)}`, animate/RECIPES.md L243) | Violates the no-JS requirement. Use the armed-by-JS pattern (Artec). |
| emil `--ease-out` `(.23,1,.32,1)` vs corpus `(.22,1,.36,1)` | Within noise (50 % / 90 % points differ by under 3 % of duration). Use either; keep one per page. |
| Spring: apple `bounce: 0` default (plugin L96-105) vs Tripsy ζ 0.75 spring | Tripsy overshoots 2.8 %, invisible on opacity. Default no bounce; bounce 0.1-0.3 only for decorative or playful brands (emil L191). |
| emil "reduced motion = fewer and gentler, not zero" (L533) vs Cluely/Dockset removing animations entirely (`animation:none`) | Both are valid; removing translation and keeping the final state visible is the requirement, short opacity fades are optional. |

---

## 5. Recipes

### 5.1 CSS + IntersectionObserver, progressively enhanced (default)

```html
<!-- before </body>, small inline script -->
<script>
const els=[...document.querySelectorAll('[data-reveal]')];
if('IntersectionObserver'in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const io=new IntersectionObserver(es=>{
    es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target)}});
    document.documentElement.setAttribute('data-motion','');   // arm AFTER the observer works (Artec pattern)
  },{rootMargin:'0px 0px -10% 0px',threshold:.2});
  els.forEach(el=>io.observe(el));
}
</script>
```
```css
@media (prefers-reduced-motion: no-preference){
  [data-motion] [data-reveal]:not(.is-in){opacity:0;translate:0 16px}
  [data-reveal]{transition:opacity .7s var(--ease-soft),translate .7s var(--ease-soft);transition-delay:var(--d,0s)}
}
@media print{[data-reveal]{opacity:1!important;translate:none!important}}
```
Why armed-by-callback: with no JS, a failed script, no IO, or reduced motion the hidden state never exists. The first IO callback runs for every observed element, marks those in view as `is-in` and arms the attribute in the same task, so nothing visible flashes out. Do not observe above-fold hero elements; they use the load-time keyframe below.

Load-time hero (no JS dependency, `animation-fill-mode: both` so delayed items do not flash):
```css
@keyframes rise{from{opacity:0;translate:0 18px}}
@media (prefers-reduced-motion: no-preference){
  .hero [data-rise]{animation:rise .8s var(--ease-out-expo) both;animation-delay:var(--d,0s)}
}
```
Set `--d` inline: 0.08 / 0.12 / 0.16 s style. Note: if the animation never runs (CSS blocked) `both` is not applied and the element is simply visible: this is why `from` is used with no `to`.

### 5.2 WAAPI

Use when JS controls order or you need `finished`, reverse or cancel: `el.animate([{opacity:0,translate:'0 16px'},{opacity:1,translate:'0 0'}],{duration:700,easing:'cubic-bezier(.22,1,.36,1)',fill:'both',delay})`. It runs on the compositor for `opacity`/`transform`/`translate` and is interruptible via `anim.cancel()` (emil L514-527, plugin: CSS and WAAPI stay smooth under load). Stagger with `delay: i*60`.

### 5.3 Motion (motion.dev), only when justified

Justified: spring-physics with velocity handoff (draggable carousel, sheet), layout animation (shared element, tab underline), exit animation in a React tree. Not justified for page-load fades or scroll reveals (CSS does these with zero bundle). Use `type:'spring', bounce:0, duration:0.4` as the default (apple plugin L96-105). From motion 14.2 `x/y/scale` are accelerated; layout, `onUpdate`, inertia and motion-value-driven values are not (emil plugin L500-516). No corpus site was proven to ship Motion or framer-motion (bundles not read): this is a recommendation, not an observation.

### 5.4 GSAP + ScrollTrigger (+ Lenis) for pinned scrollytelling

Corpus: Bevel (only verified). Use when states are scrubbed by scroll or pinned; else CSS. Pattern: build the static stacked layout first; `gsap.matchMedia()` to add the pinned timeline only under `(min-width:1024px) and (prefers-reduced-motion: no-preference)`; `scrub` 0.5-1 or `true`; pin runway about 100-150 vh per state; `ScrollTrigger.refresh()` after fonts and images; one scroll engine. If Lenis is used it replaces native smooth wheel scrolling: respect reduced motion (do not instantiate), keep `data-lenis-prevent` on inner scrollers, and avoid it on touch (native momentum). Bevel uses `new Lenis()` with defaults (S). GSAP skill references in this workspace: `gsap-skills:gsap-scrolltrigger`, `gsap-skills:gsap-performance`.

### 5.5 Rive / Lottie with poster fallback

Corpus: Rive on Calendly (`.riv` + `.webp` posters) and Vovy (FX). Pattern: `<img>` or `<picture>` poster at final dimensions (`aspect-ratio`), lazy-load the runtime on intersection (about 0.3), swap to the canvas after the first frame, pause off-screen, no autoplay when reduced motion or `saveData`. Always catch `video.play()`: Bevel logs `AbortError: The play() request was interrupted by a new load request` (T1). The poster must carry the full meaning of the demo.

### 5.6 View Transitions

Same-document `document.startViewTransition()` fits tab/theme/gallery swaps; cross-document `@view-transition{navigation:auto}` fits a multi-page marketing site. Not found in the corpus (not checked in JS). Feature-detect (`if(!document.startViewTransition)` run the update directly; `@supports` for CSS); keep the root cross-fade at 150-250 ms; never let it delay input. Support status was not verified here (MDN fetch returned a banner for `animation-timeline: view()` "Baseline 2026, newly available", with an internally inconsistent date; view-transition versions NOT CHECKED), so treat both as enhancements.

---

## 6. Reduced motion (what to remove, what to keep)

Evidence: 6 of 6 sites with source read have `prefers-reduced-motion` (1-15 rules); Cluely turns both entrance classes to `animation:none!important`; Dockset gates the hero drift and hover spring on `no-preference`; Artec skips reveals and video logic; apple L207-224, emil L533-560.

| Remove | Keep (or replace with) |
|---|---|
| translate/scale entrances, word masks, parallax, tilt, overshoot springs | instant final state, or a 150-200 ms opacity fade at most |
| ambient drift, floating loops, shimmer on decoration | static pose |
| marquee scrolling | static wrapped row or first N logos |
| scrub and pinned scrollytelling, smooth-scroll libraries | stacked static layout, native scroll |
| autoplay video / Rive / Lottie loops | poster; user-initiated play |
| blur-in entrances | none |
| Keep | colour/opacity state changes (hover, focus, selected), progress feedback, essential state-change animation reduced to a crossfade, the typed/stepped demo shown as discrete frames |

Never write `animation:none` on an element whose *base* style is hidden; the base must be the visible state (see MOTION-001). Test with `capture.py --reduced-motion` and compare against the default run (as done for Cluely).

---

## 7. Performance

- Animate only `opacity`, `transform`, individual `translate/scale/rotate` (compositor). `filter: blur()` only up to 2-5 px for entrance softening (Cap and Dockset use 4 px) and never above 20 px (emil animation-performance L158; Safari cost).
- No `transition: all` / Tailwind `transition-all` (emil checklist L674). The sample does not follow this: 5 of 6 sites declare it (Raycast 17x; string in Cluely markup 14 times, Cap 5). Tailwind users should replace it with `transition-[opacity,transform]` or the specific utilities.
- `will-change` is not a default: add it after measuring a shift or dropped frames (apple plugin; animation-performance L160-172). Corpus has `will-change` on 6 of 6 sites (1-11 uses), so it is common but unmeasured; do not copy it.
- Pause off-screen ambient loops (Dockset `data-in-view` plus `animation-play-state`).
- Animated numbers: update text in `requestAnimationFrame`/`setInterval` ticks on a small element, do not re-layout a container (use `font-variant-numeric: tabular-nums`).
- Reveal observers: one observer, `unobserve` on first hit (Artec). Scroll listeners: passive + rAF-throttled.
- Media weight: Cluely transfers 5.7 MB on load, of which 4.6 MB images (T1 report); Dockset 3.2 MB; Raycast 2.2 MB; Tripsy 0.75 MB; Cap 0.86 MB. Motion budget is dominated by media, not CSS.
- Page load times in capture reports (13.9-33.5 s) are tool conditions, not site speed.

---

## 8. Verification protocol (capture.py)

1. `python tools/capture.py <url> <out> --viewports desktop,mobile --frames 0,120,240,480,960,1920`. Do not pass `--reduced-motion` for the baseline (tool forces `no-preference` otherwise).
2. Read `desktop-motion.jpg`: frame 0 must show a legible page (no empty hero, no ghost-only H1 for more than the first frame); the last frame must be the final hero state; the CTA is present in the late frames. Frame labels are scheduled times, not wall-clock (section 1.1), so "CTA visible by 1.5 s" cannot be proved from the strip: check the CSS delay and the JS reveal in source instead.
3. Read `desktop-scroll-motion.jpg`: shows reveals firing after one viewport of scroll.
4. Read `desktop-full.jpg`: after the tool's own scroll-through, there must be no void taller than the section padding (about 400 px). A void is a failed reveal, a lazy image, or a pinned stage not painted: confirm which with `scroll-motion` before accusing.
5. Re-run with `--reduced-motion`: first frame equals last frame (aside from loading); nothing hidden; no marquee motion.
6. Run `--no-js` (present in the installed capture.py): all content must be visible. The marker that the run had JavaScript off is the report footer line "JavaScript was DISABLED for this capture (--no-js)"; the report line `reduced-motion CSS: True · JS: False` is `reducedMotionJs` (inline scripts mentioning `prefers-reduced-motion`) and says nothing about JavaScript being off. Also confirm in `report.json` that `"no_js": true`.
7. Report check: `reduced-motion CSS: True`, console errors 0 (no `play()` AbortError), no overflow.
8. Human: slow-motion pass at 0.25x (emil L646) and next-day review (L588-590). Frames prove motion happened, not that it feels good (capture report footer).

Note: during this run another session edited `tools/capture.py` (a `--no-js` option appeared; for a few minutes the file had a syntax error and 4 captures failed; I re-ran them once it parsed). I did not touch the file.

---

## 9. Taxonomy and strength

| Level | Items |
|---|---|
| Universal principle | content visible before motion; transform/opacity only; reduced-motion defined; small distances; one entrance per container |
| Strong default | out-expo 0.55-0.9 s hero rise 8-20 px; IO threshold 0.2 / -10 %; press scale .97 at 100-160 ms; hover gated by pointer; ambient loops paused off-screen |
| Archetype-specific | masked word reveal (editorial/serif/premium heroes: Cluely, Artec); pinned scrollytelling (feature-dense apps, Bevel, REF-011); marquee of proof logos (B2B, Cluely, Calendly, dusk bot); Rive loops (Calendly, Vovy) |
| Reference-specific technique | Tripsy two-tier delay spring; Dockset hover overshoot spring; Cap blur-to-sharp; Artec 72 px scroll-linked rise; WorkOS `--rise-delay` custom property |
| Trend | floating cards + atmospheric drift around the product; glass pill nav that compacts on scroll; typed product demos |
| Outlier lessons | Bevel animates product only; REF-011 46 % runway; Cluely's CTA is hidden by inline `opacity:0` until script runs (a MOTION-001 violation); Raycast writes `transition: all` 17 times; Dockset void in full.jpg |

---

## 10. Anti-patterns (domain)

1. Hidden-by-default reveal CSS that needs JS to un-hide (the emil scroll-reveal recipe verbatim).
2. Staggering a parent entrance and its children (two entrances per container).
3. Uniform `i * 0.1` delays on every item.
4. Primary CTA hidden at load by inline style or delayed beyond about 1.2 s (general recommendation; Cluely's inline `opacity:0` on `#download-button` is the corpus example of the hidden-by-default failure).
5. Entrance from `scale(0)` or distances over about 40 px on text.
6. `transition: all` / `transition-all`, animating `width/height/top/left`, animated blur above 20 px.
7. Ambient loops that run off-screen or at amplitudes above about 8 px.
8. Pinned section with no static fallback and a runway longer than its content (REF-011).
9. `video.play()` without a catch; autoplay without a poster; layout shift when the Rive canvas swaps in.
10. Marquee with no pause, no mask, no reduced-motion handling.
11. Hover-only information; hover animation without `(hover:hover)`.
12. Smooth-scroll hijack (Lenis) left on for reduced-motion users.
13. Judging a design from a still with a blank band: voids may be capture artifacts (T1).

---

## 11. OBS (specialist observations)

- OBS-014-MO-1 | Tripsy hero: H1 ghosted at the f120 frame, full at the f240 frame (T1; labels are not wall-clock); FX spring stiffness 400 / damping 30 gives ζ 0.75, 2 % settle about 0.27 s (derived).
- OBS-008-MO-1 | Cluely: line-1 words are mid-rise and mask-clipped at f0; divider at 1.0 s and sub-copy at 1.2 s (S); the CTA `#download-button` carries inline `opacity:0;transform:translateY(16px)` and is revealed by script at an unknown time (S: HTML only); under reduced motion text is present at f0 (T1 pair).
- OBS-004-MO-1 | Cap: f0 shows the whole hero blurred, crisp by the f120 frame (labels not wall-clock); nav compacts to a bordered pill after one scroll.
- OBS-010-MO-1 | Raycast: hero chain of 1 s, 20 px fade-ups at 0 / 0.2 / 0.35 / 0.5 s; clipboard-filter demo types characters between scroll frames; 17 uses of `transition: all`; 21 uses of `cubic-bezier(.23,1,.32,1)`.
- OBS-016-MO-1 | Dockset: widgets enter staggered in the first frames (4 of 9 visible at f0, nearly all by f120; labels not wall-clock); drift 9 s, +-2-4 px, paused until `data-in-view`; `full.jpg` still has a 1660 px void at y 880-2540 although `scroll-motion` shows a pinned stage there (relevant to OBS-016-012/013: that void is at least partly a capture artifact for a pinned stage).
- OBS-007-MO-1 | Artec: hidden reveal state armed by the IO callback and only under reduced-motion no-preference; scroll-linked rise 72 px over 0.42 vh; media gated by `saveData` and `data-live` ratio 0.3; score counter ticks 72 to 81 in the first second.
- OBS-002-MO-1 | WorkOS: `atlas-rise` .8 s `(.16,1,.3,1)` with `--rise-delay` 0.08/0.12/0.16 s; icon field enters over about 2 s; alert chip at the end of the choreography (resolves the REF-002/022 "state difference" as a timed hero sequence, matching OBS-022-015).
- OBS-013-MO-1 | Bevel: copy static, product rises after 960 ms (GSAP); `play()` AbortError in console; two 820-920 px dark runs in `full.jpg` after scroll-through (pinned or scrubbed sections; NOT CHECKED which).
- OBS-X-MO-1 | Capture sweep across 5 live pages: 0 % blank rows after capture.py's scroll-through. The corpus voids are therefore mostly method artifacts (applies to REF-011, 005, 015, 016, 017, 001, 010).

---

## 12. Open questions and what would settle them

1. When does Cluely's script reveal `#download-button` (inline `opacity:0`), and what does the page show with JavaScript off? Needs the JS bundle and a `--no-js` capture; not done. (The earlier question about a 1.2 s CTA delay was based on a misattribution: 1.0 s is a decorative divider and 1.2 s the H2 sub-copy.)
2. Do the pinned scenes of REF-001/005/011/016/017 survive mobile? Need captures at 390 px with scroll steps (not run: brief asked desktop only).
3. What do Next.js/Astro bundles use (framer-motion, GSAP, Motion)? Needs bundle reads (not done).
4. Cold-load entrance timing (the capture was a warm reload); needs a `--frames` run on a cold profile.
5. Real status of CSS scroll-driven animations and cross-document View Transitions per browser in Dec 2026; MDN banner says Baseline 2026 newly available for `view()` but the fetch was inconsistent; check caniuse before leaning on them.
6. How does Dockset build its pinned stage (no library found in HTML)? Needs the JS bundle.
7. Lenis: net effect on conversion and accessibility on the Bevel page vs native scroll; unmeasured.
8. Frame timing: capture frame labels are scheduled, not wall-clock (each frame is a sequential PNG screenshot; no timestamps are stored), so anything below about 300 ms cannot be read from them. A rerun that records `performance.now()` per frame (or a CDP screencast with timestamps) would settle sub-300 ms timing.

---

## Corrections log (research-review-1)

| Finding | What changed |
|---|---|
| F1 | Re-verified in `cluely.html` and `cluely.css`: `hero-fade-up 0.5s ease-out 1s` is on `<hr class="hero-fade-up hidden h-px w-96 ... lg:block">` (decorative), `... 1.2s` on the H2 sub-copy; the CTA is `<div id="download-button" style="opacity:0;transform:translateY(16px)">`, revealed by JS (bundle not read). Rewrote the T1 Cluely row, the T2 Cluely row, the 2.3 time-to-settle row and the tension paragraph, section 3.1, anti-pattern 4, taxonomy outlier row, OBS-008-MO-1 and open question 1. Cluely is now cited as a MOTION-001 violation; "CTA visible by about 1.5 s" is kept only as a general recommendation. |
| F8 | Added "Timing resolution" under 1.1 (capture.py frame loop: sequential PNG screenshots, no sleep when late, no timestamps stored; labels not wall-clock; nothing below about 300 ms is readable). Removed "finishes inside about 250 ms" (Tripsy) and "finishes under 120 ms" (Cap); softened the settle reading, OBS lines and section 8 step 2 and open question 8. |
| F9 | Recounted `transition: all` in the fetched CSS: written out 17x in Raycast, Tailwind `transition-property:all` rule in Cluely, WorkOS, Artec (1 each) and Cap (4); so 5 of 6 sites, not 1 of 6. Added per-curve easing counts (179 `cubic-bezier` occurrences; Cap 59x `(.4,0,.2,1)`, Raycast 21x `(.23,1,.32,1)`) and replaced "corpus converges" with an explicit non-convergence statement (see also MOTION-002, MOTION-013). |
| F10 | Corrected the meaning of `JS: False` (`reducedMotionJs`, not JavaScript disabled) in 1.1 and section 8; the no-JS marker is the report footer line "JavaScript was DISABLED for this capture (--no-js)" plus `"no_js": true` in `report.json`. Same fix in MOTION-001 and MOTION-015. |
| F16 | Renamed OBS-xxx-S1 to OBS-xxx-MO-1 (014, 008, 004, 010, 016, 007, 002, 013, X) in this study and motion-rules.md. layout.md and typography.md still cite "motion OBS-016-S1"; they are outside these files and need the new ID OBS-016-MO-1. |
| Coverage gap | Added the survivorship-bias sample caveat at the top. |
| Rule edits | MOTION-001 (no-JS marker, Cluely counter-example), 002 (non-convergence, recount), 003 and 004 (validation no longer reads timing from frame labels; Cluely CTA anti-pattern replaced), 013 (5 of 6 sites declare transition-all), 015 (timing resolution, `--no-js` present). No rule retired, none renumbered; no priority changed in motion-rules.md. |
