# killer-motion rules: motion and interaction (MOTION, INTERACT)

Scope: how a landing page moves and responds: visibility without JavaScript, easing and duration tokens, entrances, scroll reveals, ambient loops, marquees, pinned stories, media loading, reduced motion, compositor cost (MOTION), and press, hover, focus-adjacent, tab, accordion, demo, sticky-nav, carousel and hover-physics behaviour (INTERACT). Rules follow `../killer-landing/rules/README.md`; precedence in `../killer-landing/rules/precedence.md`. Evidence paths: `motion.md 1.2`-style citations, `OBS-...-MO-n` ids and the tags below resolve to `../killer-landing/references-db/research/motion.md`; forensic rows to `../killer-landing/references-db/live-site-forensics.md`. Evidence tags: T1 = specialist `../killer-landing/scripts/capture.py` run, S = specialist read of live CSS or inline JS (2026-12-02), FX = live-site forensics, T3 = inferred from stills. Survivorship: the corpus is a curated, survivorship-biased sample of premium English software pages, and the source-read part is six sites; "N of 6" counts describe that sample, not the web. Numbers are tagged baseline / contextual / observed / exception. Timing limit: capture frame labels (f150, f300, ...) are scheduled times, not wall-clock, so nothing under about 300 ms can be read from `<vp>-motion.jpg` or `<vp>-scroll-motion.jpg`; timing claims come from CSS/JS source or the curve calculation. Capture options used below: `--reduced-motion`, `--no-js`, `--frames` (default 0,150,300,600,1200). Tokens: `--ease-out-expo: cubic-bezier(.16,1,.3,1)`, `--ease-out: cubic-bezier(.22,1,.36,1)`, `--ease-soft: cubic-bezier(.2,.8,.2,1)`. Under `prefers-reduced-motion: reduce`, MOTION-012 overrides every movement rule here.

Retired: MOTION-014 → IMPL-004 (library choice has one owner; the smooth-scroll ban became "only inside a MOTION-010 scrubbed story")
Retired: MOTION-015 → QA-001, QA-004 (verification by capture frames, scroll frames and a reduced-motion run is the QA gate, not a motion rule)
Retired: MOTION-016 → parked in `../killer-landing/evolution/backlog` (no corpus evidence, browser support NOT CHECKED, fallbacks already required by MOTION-001 and MOTION-006)
Retired: INTERACT-003 → A11Y-003 (one focus-ring owner: instant ring, exempt from reduced-motion removal, light ring plus inner dark ring on dark UI)
Absorbed here: SPACE-004 → MOTION-001; HERO-017 → MOTION-011; A11Y-004 → MOTION-012; PERF-005 → MOTION-013; HERO-016 → INTERACT-004

## MOTION

### MOTION-001 · Content is visible without JavaScript; hidden states are armed by working JS
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Never ship a hidden initial state (opacity 0, translated, clipped) in the base CSS. Put every pre-reveal style behind a selector that only exists after JS has run (an attribute set by the IntersectionObserver callback) and inside `@media (prefers-reduced-motion: no-preference)`. Pinned or runway sections ship a static stacked fallback; do not reserve a fixed height for content that is not there; lazy media boxes keep their aspect-ratio.
- **When to apply:** Any scroll reveal, lazy reveal, word mask or JS-driven entrance.
- **Why:** Many corpus captures show 400-8908 px of blank, un-fired regions (REF-011 46 %, REF-005 38 %, REF-016, REF-017, REF-015). T1 shows capture.py's scroll-through resolves most, but a failed script, no-IO browser, print, reader mode or crawler gets the same void. Arming the state from the observer's first callback guarantees content exists whenever the mechanism that reveals it does. 6 of 18 curated captures hold blank runs of 700 px or more (13-47 % of the page); the cause is unknown (unfired reveal, pinned stage, unloaded media) until a live re-capture in default motion and no-JS.
- **Implementation:** `[data-motion] [data-reveal]:not(.is-in){opacity:0;translate:0 16px}` inside the no-preference query; the IO callback adds `.is-in` to hits and sets `data-motion` on `<html>` in the same task. Add `@media print{[data-reveal]{opacity:1!important;translate:none!important}}`. Full recipe: ../killer-landing/references-db/research/motion.md 5.1. A bare `@media (scripting: enabled){.reveal{opacity:0}}` is not enough: it hides content whenever the observer never fires. `min-height` only on elements that have content.
- **Constraints:** Load-time hero keyframes may use `from{...}` only (no hidden base style) and `animation-fill-mode: both`; they need no JS. Intentional pauses over 400 px need a content reason (one statement, one scene).
- **Anti-pattern:** `.reveal{opacity:0}` / `.reveal{clip-path:inset(0 0 100% 0)}` in base CSS with a class added later (this is the verbatim emil `animate/RECIPES.md` L243 scroll-reveal example: valid for an app, wrong for a landing page). Pinned stages with 3,000-4,000 px of runway and a blank first paint (REF-011); lazy image blocks with no placeholder.
- **Validation:** (1) `capture.py <url> out --no-js`: report header `JavaScript disabled: True` (`report.json` `"no_js": true`) and footer "JavaScript was DISABLED"; headings, paragraphs, CTA and images are visible in `<vp>-full.jpg` and nothing overlaps (the report line `JS: False` is `reducedMotionJs`, not a no-JS marker). (2) Grep the stylesheet: no `opacity:0`, `visibility:hidden` or `translate` on reveal selectors outside a `[data-motion]` or `.js` ancestor. (3) Capture default motion with a scroll-through and again with `--no-js`: QA-004 passes (no run of 600 px or more of empty rows). `--reduced-motion` alone cannot catch an unfired reveal. NOT VERIFIED if the capture could not run.
- **Evidence:** live-site:artec (S: `[data-motion] ... :not([data-seen])` armed in the IO callback, under no-preference) · counter-example live-site:cluely (S, `cluely.html`: `<div id="download-button" style="opacity:0;transform:translateY(16px)">` hides the primary CTA in the served HTML until script reveals it; reveal time unknown, bundle not read) · OBS-011-017, OBS-005-042, OBS-016-012, OBS-015-018 (T3) · OBS-X-MO-1 (T1) · skill:emil:animate RECIPES.md L243-250 · REF-011 · REF-005 · REF-016 · REF-017 · REF-015 · REF-001 · A4 principle 12 · A3 P10 · A1 principle 13 (absorbed from SPACE-004) · Confidence note: the pattern is verified on Artec and the Cluely counter-example; that the failure modes occur in the wild is a STRONG INFERENCE.
- **Confidence:** VERIFIED
- **Relations:** depends-on MOTION-012 · supports QA-004 · overrides emil animate scroll-reveal recipe (precedence 10)

### MOTION-002 · Use a small token set: three easings, four duration bands
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Define motion as CSS custom properties and use nothing else: easings `--ease-out-expo (.16,1,.3,1)`, `--ease-out (.22,1,.36,1)`, `--ease-soft (.2,.8,.2,1)` (+ `linear` for loops, and `--ease-in-out (.77,0,.175,1)` for on-screen moves); durations: press 100-160 ms, hover/menu 140-250 ms, micro entrance 360-600 ms, hero/section entrance 600-900 ms. Never use `ease-in` or default `ease` for entrances.
- **When to apply:** Every transition or keyframe on the page.
- **Why:** The corpus does not converge on one curve; this token set is a recommendation. Recount over the six fetched CSS files (179 `cubic-bezier` occurrences): the most frequent is the Tailwind default `(.4,0,.2,1)` (65, Cap alone 59), then Raycast's `(.23,1,.32,1)` (21), `(.22,1,.36,1)` (16, mostly WorkOS 12), `(.16,1,.3,1)` (13); the out-expo family (those three) is 48 of 179 and appears on 5 of 6 sites. Entrances 0.36-1.0 s, controls 0.12-0.3 s. The reason for few tokens is craft (one vocabulary reads as authored rather than assembled), not that the sample agrees.
- **Implementation:** `:root{--ease-out:cubic-bezier(.22,1,.36,1);--dur-press:.14s;--dur-hover:.2s;--dur-enter:.55s;--dur-hero:.8s}`.
- **Constraints:** Numbers are baseline. Playful brands may add `--ease-overshoot (.2,1.5,.35,1)` for decorative hover only (MOTION-009).
- **Anti-pattern:** Five different cubic-beziers and durations picked per element; `ease-in`; 2 s entrances.
- **Validation:** Grep `transition`/`animation` declarations: every easing resolves to a token or `linear`; every duration to a band above. At most 4 distinct non-loop easings in the stylesheet.
- **Evidence:** live-site:workos, cluely, dockset, artec, raycast, cap (S, easing recount in ../killer-landing/references-db/research/motion.md 1.2) · skill:emil:emil-design-eng L110-135 · ../killer-landing/references-db/research/motion.md 2.1-2.2
- **Confidence:** STRONG INFERENCE
- **Relations:** supports MOTION-003, INTERACT-001

### MOTION-003 · Long marketing entrances are allowed because out-expo curves arrive early; check the 90 % point
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** For one-time entrances (hero, section reveals) declare 0.55-0.9 s only with an out-expo family curve, and verify that 90 % of travel is done by about 300 ms. Keep every repeated or interactive control within 100-300 ms.
- **When to apply:** Resolving "under 300 ms" vs marketing entrances.
- **Why:** `(.16,1,.3,1)` reaches 90 % of travel at 33 % of its duration (263 ms of 0.8 s), `(.22,1,.36,1)` at 37 % (206 ms of 0.55 s); CSS `ease-out` needs 74 %. So these entrances satisfy the spirit of emil's rule (the eye sees arrival fast) while the sub-pixel tail adds polish. emil allows it by frequency: "Rare/first-time ... can add delight", "Marketing/explanatory: can be longer".
- **Implementation:** `animation: rise .8s var(--ease-out-expo) both`. Quick check: `t90 = duration * 0.33` for `(.16,1,.3,1)`.
- **Constraints:** Does not apply to controls, menus, accordions, tab swaps (INTERACT-001/003/004 keep 100-300 ms).
- **Anti-pattern:** A 0.8 s `ease` or `ease-in-out` fade-in whose motion is visible for the whole 0.8 s; a 1 s linear fade.
- **Validation:** For each entrance, compute the 90 % time (above): at most 350 ms. The motion strip only confirms order and final state (frame labels are not wall-clock), not the 350 ms.
- **Evidence:** live-site:workos (.8 s, (.16,1,.3,1)), cluely (.55 s) (S) · ../killer-landing/references-db/research/motion.md 2.4 (calc) · skill:emil:emil-design-eng L75, L133, L135 · Confidence note: the curve calculation is exact; "feels fast" is perceptual.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-002 · conflicts-with skill:emil:emil-design-eng "UI animations under 300 ms" (resolution: one-time marketing entrances may run 0.55-0.9 s with an out-expo curve)

### MOTION-004 · Choreograph the hero as lead plus support, in one pass of at most about 1.5 s
- **Priority:** SHOULD
- **Scope:** context: a page with a load entrance
- **Instruction:** Cast the hero: lead (H1) first, support (sub, CTA, proof) following, decoration fade-only, nav and containers static. Use non-uniform delays: 40-100 ms steps inside the text block (observed 40 ms WorkOS, 100 ms Cluely words, from source), 150-300 ms between blocks (Raycast 150-200 ms, Artec 300 ms). Last visible item settles by about 1.5 s (contextual; 2 s hard ceiling). One entrance per container: do not animate a parent and its children.
- **When to apply:** First viewport of any landing page with a load entrance.
- **Why:** Choreograph skill: sequence only when order carries meaning (read headline, then act), overlap the rest, never uniform. The measured corpus is a wave of 3-5 beats; the page is usable at the end of the first beat.
- **Implementation:** `--d` per element inline (`style="--d:.08s"`, `.12s`, `.16s`) feeding `animation-delay:var(--d,0s)` on a shared `rise` keyframe; product visual last (Cluely window, Bevel phone).
- **Constraints:** A designed hero that is a static image/video needs no choreography. Product-UI groups (menus, lists) use 30-80 ms steps and under 300 ms total, no stagger on keyboard-triggered UI.
- **Anti-pattern:** `delay: i*0.1` on every child; parent slides then children trickle; a primary CTA that appears late (general recommendation: by about 1.5 s) or only after script runs (Cluely's `#download-button` is hidden by inline `opacity:0`, see MOTION-001).
- **Validation:** Read the CSS: delays are not all identical, the largest delay plus its duration is at most about 1.5 s for the H1, sub and primary CTA, and the CTA is not hidden by inline style or a base `opacity:0`. In `desktop-motion.jpg` check order (H1 first, CTA not last of all) and that every hero item is final in the last frame (labels are not wall-clock, so the strip cannot prove a time). CTA is focusable and clickable throughout (no `pointer-events:none` during the entrance); with `--no-js` the CTA is visible.
- **Evidence:** live-site:workos (S: .08/.12/.16 s), cluely (S: 0-.4 s words, divider 1.0 s and H2 sub-copy 1.2 s fade-ups; the CTA is not part of this chain, it is JS-revealed), raycast (S: 0/.2/.35/.5 s) · T1 frames of tripsy, cluely, raycast, workos (order only) · skill:emil:choreograph L26-28, L74-75
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-002, MOTION-001 · conflicts-with skill:emil:emil-design-eng "stagger 30-80 ms" (resolution: that figure is product UI; marketing steps 100-150 ms)

### MOTION-005 · Entrance travel is small: 8-20 px or one masked line; never from scale(0)
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Fade + translate text and cards 8-20 px (baseline). A masked word or line reveal moves 100-125 % of its own height inside an `overflow:hidden` wrapper. A large product frame may start at opacity .35, 24-32 px down, scale .965. Use `translate`/`opacity` (not top/margin). Never start from `scale(0)`; start `scale(.95)`+ at most.
- **When to apply:** All entrances and reveals.
- **Why:** Observed rises: 8 px (Cluely sub), 14 px (Cap), 18 px (WorkOS), 20 px (Raycast), 1.25em (Cluely word), 110 % (Artec word), 32 px + .965 (Cap frame), 72 px max scroll-linked (Artec). Small travel reads as "arriving", large travel reads as "performing"; emil: never animate from scale(0).
- **Implementation:** `@keyframes rise{from{opacity:0;translate:0 18px}}`; masked word: `.w{display:inline-block;overflow:hidden;vertical-align:bottom;padding-bottom:.22em;margin-bottom:-.22em}` `.w>span{display:inline-block;translate:0 110%}`.
- **Constraints:** Exception: decorative pops (Cap `bfPop` scale .4 to 1.25 to 1) on icons or badges, never on text.
- **Anti-pattern:** 60-100 px slide-ins on headlines; scale(0) modals; text that overshoots.
- **Validation:** Grep keyframes: `translate*`/`translateY` values in the hero and reveals are at most 32 px (text at most 20 px); no `scale(0)`; masked words have a clipping wrapper (overflow hidden) with descender padding (check "g", "y", "p" are not clipped in the final frame).
- **Evidence:** live-site:cluely, workos, cap, artec, raycast (S) · skill:emil:emil-design-eng L217-232
- **Confidence:** STRONG INFERENCE
- **Relations:** supports MOTION-004, MOTION-006

### MOTION-006 · Scroll reveals use one observer, one grammar, and reveal once
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** One IntersectionObserver with `rootMargin: "0px 0px -10% 0px"` and `threshold: .2` (baseline), `unobserve` after the first hit, transitions of 0.5-0.9 s with `--ease-soft` or `--ease-out`, the same distance and duration page-wide, and delay between siblings from a CSS variable. Do not observe or delay above-the-fold elements. Reveal lead elements (heading, media), not every paragraph.
- **When to apply:** Sections below the fold on pages longer than about two screens.
- **Why:** Artec's single IO (.2 / -10 %) is the only fully read implementation; a threshold of 0.2 avoids revealing slivers and -10 % bottom margin avoids reveals that finish off-screen. One grammar keeps 7-9 repeated sections (Cap runs the section grammar 7 times, Tripsy 9) from reading as noise.
- **Implementation:** MOTION-001 recipe; `--d` on siblings in 60-120 ms steps; transition `opacity .7s var(--ease-soft), translate .7s var(--ease-soft)`.
- **Constraints:** Very tall elements (taller than the viewport): use `threshold: 0` plus `rootMargin`; elements revealed by scrubbing belong to MOTION-010.
- **Anti-pattern:** Re-hiding on scroll-out; per-element bespoke easing; revealing 40 elements one by one; reveals that trigger only after the user has already scrolled past.
- **Validation:** Code: exactly one `IntersectionObserver` for reveals, with `unobserve`. `capture.py <url> out --frames 0,150,300,600,1200,1920`: the last frame of `desktop-scroll-motion.jpg` (frames after a one-viewport scroll) shows the section below the fold revealed; `desktop-full.jpg` has no run of 600 px or more of empty rows (QA-004).
- **Evidence:** live-site:artec (FX + S: rootMargin/threshold, .9 s soft-out) · OBS-007-MO-1 · T3 (12 records with unfired reveals) · Confidence note: values read on Artec only.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-001 · supports MOTION-012

### MOTION-007 · Reserve masked word-by-word reveals for the H1 (and at most one H2 per page)
- **Priority:** CONSIDER
- **Scope:** archetype:editorial serif or short-headline heroes
- **Instruction:** If the H1 is 3-8 words, split it into word spans in a masked wrapper and rise each with 80-100 ms offsets, 0.5-0.6 s, `--ease-out`. Keep the full text in the DOM as one string for assistive tech, and disable under reduced motion.
- **When to apply:** Large display type (80 px and up) where the headline is the product's promise.
- **Why:** Cluely (5 words, 0.1 s steps, 0.55 s, (.22,1,.36,1), 1.25em travel) and Artec (words 110 % masked, IO-armed) show the same effect twice; the mask makes rise feel like typesetting instead of a fade, at no weight cost. At 10+ words the stagger runs over 1 s and becomes a queue.
- **Implementation:** Split at build time (SSR) not in client JS; `<h1 aria-label="Create content on Easy Mode">` with `aria-hidden` spans; delay `calc(var(--i)*.1s)`.
- **Constraints:** Not for body copy, not on long or wrapped multiline headlines where words reflow; skip when the LCP is the H1 and the first words appear late (keep the first word at delay 0).
- **Anti-pattern:** Letter-by-letter splitting; masked reveals on every H2; revealing words in a client-side effect that leaves an empty H1 for 500 ms.
- **Validation:** Accessible name of the H1 in DevTools equals the full headline; total reveal (last delay + duration) at most 1 s; under `--reduced-motion` the first frame shows the full headline.
- **Evidence:** live-site:cluely (FX + S) · live-site:artec (S) · OBS-008-MO-1 · T1 cluely vs cluely-rm · Confidence note: 2 sites; the accessibility handling is a general recommendation.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-005, MOTION-012

### MOTION-008 · Ambient motion: tiny, slow, compositor-only, and paused off-screen
- **Priority:** SHOULD
- **Scope:** context:heroes with floating cards, glows or sky layers
- **Instruction:** Ambient drift moves at most +-4 px (baseline; up to about 8 px for large layers), cycles of 9-13 s with `ease-in-out`, uses `translate`/`transform`/`opacity` only, varies duration and negative delay per layer, and runs only while in view (`animation-play-state: paused` by default, `running` when an IO sets `data-in-view`). A light bloom is one-shot (`scale .78 to 1.06`, opacity to about .86). At most 2-3 ambient layers per viewport.
- **When to apply:** Floating widget scatters, orbit icons, soft glows, atmospheric cards (REF-016, REF-014, REF-007, REF-024 family).
- **Why:** Dockset's hero-drift (9 s, (-2,-2) (3,-4) (-3,2) px, paused until `[data-in-view]`) is invisible as motion but breaks the "pasted sticker" stillness; amplitudes above the eye-tracking threshold become distraction and cost battery. apple L213 warns about slow oscillation near 0.2 Hz and full-viewport moving backgrounds, which is why reduced motion removes it (MOTION-012).
- **Implementation:** `@media (prefers-reduced-motion:no-preference){.hero-float{animation:drift 9s ease-in-out infinite paused}.hero[data-in-view] .hero-float{animation-play-state:running}}` with `@keyframes drift{0%,100%{translate:-2px -2px}33%{translate:3px -4px}66%{translate:-3px 2px}}`.
- **Constraints:** Playful brands (mascot, pixel art) may use larger float; REF-005's cloud parallax is a different archetype (scroll-linked, MOTION-010).
- **Anti-pattern:** Full-bleed moving backgrounds; unpaused loops off-screen; animating `box-shadow`/`filter` on 10 layers; amplitudes over 12 px; synchronous identical loops (all cards bobbing together).
- **Validation:** Keyframes use only transform-class properties; loop at least 5 s; amplitude at most 8 px; `animation-play-state` toggled by visibility (check in DevTools Animations panel: loops are paused when the hero is scrolled out); `capture.py --reduced-motion`: no running infinite animation in the hero.
- **Evidence:** live-site:dockset (FX + S) · live-site:vovy (FX bloom) · live-site:cap (S: ht-cursor-drift 5 s) · OBS-016-MO-1 (T1) · skill:emil:apple-design L213 · Confidence note: verified on Dockset; the range is generic.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-012, MOTION-013

### MOTION-009 · Marquees: linear, duplicated track, masked edges, pausable, static under reduced motion
- **Priority:** SHOULD
- **Scope:** context:logo bars, chip tapes, testimonial rows
- **Instruction:** Build a marquee from the item list rendered twice in one flex track, animate `translateX(0 to -50%)` with `linear infinite`, 20-60 s per cycle for a logo bar (baseline; up to 80 s for a wide wall). Pause on `:hover` and `:focus-within`, add a mask-image edge fade, mark the duplicate `aria-hidden`, and under reduced motion render a static wrapped grid of the first row.
- **When to apply:** More than about 6 logos or chips that exceed the container.
- **Why:** Verified: Cluely `marquee 20s linear` and `logos 60s linear` (`translate(-50%)`), Cap 30 s, Dockset wall 80 s (paused until in view), Calendly `trust-bar-scroll`, dusk bot `mk-marquee`; T3 shows 8 records with edge-clipped rows. Linear is correct for constant motion (emil animate SKILL L107). REF-018 adds a visible "pause the tape" control.
- **Implementation:** `.track{display:flex;width:max-content;animation:marquee 40s linear infinite}` `.marquee:hover .track{animation-play-state:paused}` `@keyframes marquee{to{translate:-50%}}`; gap on items, not margins, so -50% is exact.
- **Constraints:** If there are 6 or fewer logos, a static centred row is better proof. Logos must be real customers (OBS-019-012 flags borrowed brands).
- **Anti-pattern:** Ease-in-out marquee; jump at loop end; no pause for users who cannot track it; marquee as the only place the customer names appear.
- **Validation:** Computed `animation-timing-function: linear`; track content width at least 2x container; no visible jump in two frames 1 cycle apart; hover pauses; reduced motion: `animation-name: none` and items wrap; duplicate has `aria-hidden="true"`.
- **Evidence:** live-site:cluely, cap, dockset (S) · live-site:calendly, dusk-bot (FX) · OBS-018-022, OBS-007-015 (T3) · Confidence note: 4 sites.
- **Confidence:** VERIFIED
- **Relations:** depends-on MOTION-012

### MOTION-010 · Pinned or scrubbed storytelling: build the static stack first, add GSAP ScrollTrigger only where scroll is the story
- **Priority:** SHOULD
- **Scope:** archetype:feature-dense app pages with 3+ sequential states (Bevel verified; REF-001, 005, 011, 015, 016 inferred)
- **Instruction:** Write the section as a normal stacked layout that is complete by itself. Enhance with GSAP + ScrollTrigger (`pin`, `scrub`) inside `gsap.matchMedia()` for `(min-width:1024px) and (prefers-reduced-motion:no-preference)`. Runway is about 100-150 vh per state. Use CSS scroll-driven animations (`animation-timeline: view()`) only inside `@supports` and only for simple fades or parallax. A smooth-scroll library (Lenis) is allowed only inside a scrubbed story like this one, never under reduced motion, never as a page-wide default.
- **When to apply:** The narrative needs scroll position to change the visual (steps, module tabs, counters). If the states can be tabs or a stack, do not pin.
- **Why:** Bevel (only verified): GSAP 3.15 + ScrollTrigger (`scrub`, `start: "top bottom"`) + `new Lenis()`. REF-011 spends 8908 of 19185 px (46 %) on scroll runway: a pinned experience that vanishes without JS. 0 of 6 CSS-read sites use `animation-timeline`, so native scroll-driven CSS is unproven in the corpus. Dockset shows a pinned stage in `scroll-motion` that `full.jpg` fails to paint (T1): QA must use scroll frames.
- **Implementation:** `const mm=gsap.matchMedia(); mm.add('(min-width:1024px) and (prefers-reduced-motion:no-preference)',()=>{ gsap.timeline({scrollTrigger:{trigger:'.story',start:'top top',end:'+=300%',pin:true,scrub:.6}}).to('.s2',{opacity:1}).to('.s3',{opacity:1}) });` then `ScrollTrigger.refresh()` after fonts load.
- **Constraints:** Do not pin on touch devices unless tested; do not pin more than one section per screen of content; pin runway must equal content, not a decorative void.
- **Anti-pattern:** Empty 2000-4000 px runways (REF-001 2815, REF-005 3006, REF-011 4052); smooth-scroll hijack for decoration; pinned section with no mobile or reduced-motion layout; unmeasured `end: "+=1000%"`.
- **Validation:** `capture.py <url> out --no-js`: all states visible as a stack. `--viewports desktop,mobile`: the mobile capture has no pinned stage; `desktop-scroll-motion.jpg` shows the state advance; runway (page height minus content) is at most 150 vh per state, with a static stacked fallback (QA-004 fails a longer blank run without a content reason); `--reduced-motion` capture: no pin.
- **Evidence:** live-site:bevel (FX + S: ScrollTrigger scrub, Lenis default) · OBS-011-017, OBS-005-019, OBS-001-010 (T3) · OBS-016-MO-1 · OBS-013-MO-1 (T1) · Confidence note: library presence verified on Bevel only; the runway guidance is inferred.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-001, MOTION-012 · related IMPL-004, skill:gsap-skills:gsap-scrolltrigger

### MOTION-011 · Interactive demos, Rive, Lottie and video load behind a poster and run only while visible
- **Priority:** MUST
- **Scope:** context:any page with autoplay media, Rive/Lottie or looping demo
- **Instruction:** Ship a poster (static image at final dimensions, `aspect-ratio` reserved) as the baseline, load the runtime lazily, start playback when at least 30 % visible, pause when off-screen, skip autoplay under reduced motion and `navigator.connection.saveData`, and always handle the `play()` promise (`.catch(()=>{})`). The poster must show the finished meaning of the demo. In the hero the poster is the first frame of the real stage; never ship a flat colour slab that waits for an animation. The hero is complete and legible with no JavaScript, with the runtime unloaded and under reduced motion.
- **When to apply:** `<video autoplay>`, `.riv`, Lottie JSON, canvas or typed demos. the hero visual (video, Rive, 3D, canvas, lazy image).
- **Why:** Artec flags tiles `data-live` at intersection ratio 0.3 and gates all video logic on reduced motion and saveData (S). Calendly ships `.riv` with `.webp` posters, Vovy a Rive bundle (FX). Bevel logs `AbortError: The play() request was interrupted by a new load request` (T1). REF-011 and REF-015 capture demos as empty panels (OBS-011-026, OBS-015-021): an empty frame is the failure state.
- **Implementation:** `new IntersectionObserver(([e])=>e.isIntersecting?v.play().catch(()=>{}):v.pause(),{threshold:.3}).observe(v)`; `<video muted playsinline preload="none" poster="...">`.
- **Constraints:** Hero video above the fold may preload with a poster as LCP candidate; still no autoplay under reduced motion.
- **Anti-pattern:** Autoplay with no poster; demo panel empty until JS finishes; CLS when the canvas replaces the image; an infinite loop running off-screen; `play()` without catch.
- **Validation:** (1) `capture.py <url> out --no-js`: the stage content (poster) is visible, not an empty panel. (2) `report.json` `errors` has no `play()` exception; every autoplaying `videos[]` entry has `muted`, `playsinline` and `poster`. (3) `--reduced-motion` capture shows the poster, not a moving demo. (4) `aspect-ratio` is set: `vitals_lab_unthrottled.cls` is at most 0.1 when the canvas replaces the image. (5) Judgement, not a gate: DevTools shows the media paused when scrolled out.
- **Evidence:** live-site:artec (S) · live-site:calendly, vovy (FX Rive) · OBS-013-MO-1 (T1 AbortError) · OBS-011-026, OBS-015-021 (T3) · OBS-012-HE-1 · A1 candidate principle 13 · A3 P10 · A4 principle 12 · A5 principle 12 · live-site:rayon (`hero-video-mobile.mp4`) (absorbed from HERO-017) · Confidence note: the pattern and the AbortError were observed; the saveData gating is verified only on Artec.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-012, PERF-004 · related IMPL-005, 3D-003, INTERACT-006

### MOTION-012 · Reduced motion: remove movement, keep state, never leave content hidden
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Under `prefers-reduced-motion: reduce` remove translate/scale/rotate entrances, word masks, parallax, ambient drift, shimmer on decoration, marquee scrolling, pins and smooth-scroll libraries, autoplay media and blur-ins. Keep colour and opacity changes (hover, focus, selected), progress feedback and crossfades of at most 200 ms. Wrap movement in `no-preference` (opt-in) instead of undoing it in `reduce`. Auto-moving content (video, marquee, carousel, ambient loop) that runs longer than 5 s has a visible pause control or stops (WCAG 2.2.2).
- **When to apply:** Every page; add to the QA checklist.
- **Why:** 6 of 6 sites read (S) and 12 of 14 inspected (FX) have it; Cluely sets entrance classes to `animation:none!important`; Dockset gates drift and hover spring on `no-preference`; Artec skips reveals and video. emil L533: fewer and gentler, not zero; apple L207-224: cross-fade instead of slide. Marquees and rotated tapes (REF-018, REF-007, REF-011 logo strips) are the likeliest WCAG 2.2.2 offenders.
- **Implementation:** Put hidden states and keyframes inside `@media (prefers-reduced-motion:no-preference){...}`. For essential step-by-step demos, show the end state or discrete frames. `matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change',...)` to tear down GSAP/Lenis. Floor only, never the design: `@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}`. Keep opacity cross-fades where they carry state.
- **Constraints:** A user who wants more may not be detectable. Essential motion that conveys state (a progress bar) stays, simplified. The capture sets the preference explicitly, so default captures run in `no-preference`.
- **Anti-pattern:** `animation:none` on an element whose base style is `opacity:0`; leaving a marquee running; keeping parallax "because it is subtle".
- **Validation:** `capture.py <url> out --reduced-motion`: report header `Reduced motion emulated: True`; the first frame equals the last in `<vp>-motion.jpg` (apart from image loading); `reducedMotionCss` or `reducedMotionJs` is true in `report.json` (a false value with the reset inside an `@layer` is a tool false negative: grep the CSS); auto-moving content over 5 s has a visible pause control. Reference pair: cluely vs cluely-rm (T1).
- **Evidence:** live-site:cluely (FX + S), dockset, artec, workos (S 7 rules), raycast (S 12) · T1 cluely vs cluely-rm · skill:emil:apple-design L207-224, emil:emil-design-eng L533-560, emil:choreograph L127 · live-site:forensics (reduced-motion counts per site) · OBS-TOOL-EN-2 · general (WCAG 2.2.2, 2.3.3) (absorbed from A11Y-004) · Confidence note: corpus prevalence; the rule itself is skill-backed.
- **Confidence:** VERIFIED
- **Relations:** overrides MOTION-007, MOTION-008, MOTION-009, MOTION-010, MOTION-011 (under prefers-reduced-motion: reduce) · supports A11Y-003 · related QA-001

### MOTION-013 · Animate compositor properties, list transition properties, measure before `will-change`
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Animate `opacity`, `transform` and the individual `translate/scale/rotate` properties; never `width`, `height`, `top/left`, `margin` or `box-shadow`. List properties explicitly in `transition` (`transition: all` is discouraged, not banned). Keep static `backdrop-filter` at or below 20 px on small surfaces and pre-render large atmospheres or glass backdrops as one image; animated `blur()` at or below 5 px (hard cap 20 px), tested on Safari. Add `will-change: transform` only after a measured shift or dropped frames, and remove it afterwards.
- **When to apply:** All animation code and review.
- **Why:** emil animation-performance L158-172 and emil-design-eng L481-516: compositor properties run off the main thread; blur cost explodes in Safari; `will-change` is the last step. The corpus: Cap/Dockset use 4 px blur-ins (S); `transition-property: all` is declared on 5 of 6 sites (Raycast writes `transition: all` 17x; Tailwind `.transition-all` in Cluely, WorkOS, Artec; Cap 4 rules including a global `a{transition-property:all}`; Dockset 0), so it is common in the sample and not an outlier; `will-change` appears on 6 of 6 sites (1-11 uses), common but unmeasured.
- **Implementation:** `transition: opacity var(--dur-hover) var(--ease-out), translate var(--dur-hover) var(--ease-out);`
- **Constraints:** Animating `height` for accordions: use `grid-template-rows: 0fr to 1fr` or `::details-content` (Dockset) with short duration, not layout-heavy properties on large trees. Animate on the element, not through a CSS variable on a parent (it forces child recalculation).
- **Anti-pattern:** `transition: all .3s`; animating `width/top/left/margin/box-shadow`; blurred full-viewport layers; `will-change` on 40 elements.
- **Validation:** Grep `transition:\s*all`, `transition-property:\s*all` and Tailwind `transition-all` in markup and generated CSS: record the count and justify each hit; none on a large or frequently re-rendered element. `@keyframes` bodies animate only `transform`, `opacity`, `filter`; blur radii at most 20 px (animated at most 5 px); `will-change` count at most 5, each justified in a comment. Judgement, not a gate: the DevTools Performance panel of the hero shows no Layout or Paint per frame during the entrance.
- **Evidence:** live-site:raycast (S: `transition: all` x17), cluely, cap, workos, artec (S: Tailwind `transition-property:all`), dockset (S: 0) · skill:emil:animation-performance L47-53, L158-172; emil:emil-design-eng L481-516, L674 · skill:emil:emil-design-eng (lines 482-528, 322) · skill:emil:apple-design (line 193) (absorbed from PERF-005) · Confidence note: skill-backed; the `transition: all` counts are from 6 sites.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-002 · supports MOTION-008, SURF-004 · conflicts-with skill:gsap-performance "will-change on animating elements" (resolution: only after measured stutter, removed afterwards)

## INTERACT

### INTERACT-001 · Every pressable gets instant press feedback: scale .97 in 100-160 ms
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** On `:active` apply `transform: scale(.97)` (range .95-.98) with `transition: transform 120-160ms var(--ease-out)`; release returns on the same transition. Applies to primary/secondary buttons, pills, tabs and cards that are links.
- **When to apply:** All buttons and button-like links.
- **Why:** Pointer-down feedback is what makes a page feel responsive (apple L36-42 100 ms; emil L199-213 160 ms). Observed press timings: Cap .12 s and .18 s, Cluely `.16s ease-out`, Dockset .18 s (S).
- **Implementation:** `.btn{transition:transform .16s var(--ease-out),background-color .2s}` `.btn:active{transform:scale(.97)}`; 3D/bevel buttons may translateY(1-2px) instead.
- **Constraints:** Under reduced motion keep the colour change, drop the scale only if the site considers it motion (it is small; optional). Large cards: scale .99.
- **Anti-pattern:** No `:active` state; `transition: all .3s`; press scale under .9.
- **Validation:** Grep the CSS: every button-like selector has an `:active` rule with `scale(.95-.98)` (or a 1-2 px translate for bevel buttons) and an explicit `transition-property` list with a 100-200 ms duration, not `all`; confirm the computed values with `getComputedStyle(btn).transitionDuration`. NOT VERIFIED if not run.
- **Evidence:** live-site:cluely, cap, dockset (S) · skill:emil:apple-design L36-42; emil:emil-design-eng L199-213, L674
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-002, MOTION-013 · conflicts-with skill:better-ui "press scale 0.96" (resolution: .97, range .95-.98)

### INTERACT-002 · Hover only on fine pointers, 150-300 ms, and nothing essential behind hover
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Nothing essential sits behind hover: anything revealed on hover (labels, quotes, previews) is also visible by default on touch, on `:focus-visible`, or by tap. Implement hover transforms and reveals inside `@media (hover:hover) and (pointer:fine)`, changing colour, opacity or a small transform with 150-300 ms transitions on explicit properties.
- **When to apply:** Links, cards, pills, nav items, hero floaters.
- **Why:** 6 of 6 sites read gate with `(hover:hover)` (3-12 uses). Touch emulates hover on first tap and sticks. REF-012's testimonials "quotes appear on hover" (OBS-012-030) is the T3 example of content that would be lost on touch.
- **Implementation:** `@media (hover:hover) and (pointer:fine){.card:hover{translate:0 -2px}}` plus `.card{transition:translate .2s var(--ease-out), background-color .2s}`.
- **Constraints:** Observed durations .2-.3 s (Raycast), .16 s (Dockset). Exception: pure colour changes on links may be ungated. The MUST is "nothing essential behind hover"; the media-query wrap and the 150-300 ms are the implementation.
- **Anti-pattern:** Hover-only dropdowns or captions; hover animation on touch; `transition: all`.
- **Validation:** Grep the CSS: every `:hover` rule that changes transform or opacity sits inside a `hover:hover` query and uses an explicit `transition-property` list. At 390 px (`--viewports mobile`, touch emulation) list the elements revealed only by `:hover`: each also has a default, `:focus-visible` or tap state; none hides content. NOT VERIFIED if not run.
- **Evidence:** live-site:cluely, raycast, cap, workos, dockset, artec (S: 6 of 6 gate hover) · OBS-012-030 (T3) · skill:emil:emil-design-eng L553-560 · Confidence note: prevalence on 6 of 6 source-read sites; skill-backed.
- **Confidence:** VERIFIED
- **Relations:** supports A11Y-003, A11Y-007

### INTERACT-004 · Tabs, segmented controls and toggles must swap real content, by keyboard too, without layout shift
- **Priority:** MUST
- **Scope:** context:pages with a segmented control, tabbed demo or billing toggle (9 of 24 records with inferred motion)
- **Instruction:** If the UI looks switchable, it must switch. Implement as ARIA tabs (arrow keys, `aria-selected`), crossfade panels in 150-250 ms (outgoing and incoming overlap; panels stacked in one grid cell so height is the max), indicator moves with a transform (not width) and keep all panels in the DOM. Autoplaying tab cycles pause on hover/focus and stop after any user interaction. In the hero (tab, switch or input stage) each state shows distinct real content, and the first state is complete and legible without JavaScript; a stage built as an HTML mock exposes no `<h1>`, landmark or focusable fake control (A11Y-008).
- **When to apply:** REF-003 scenario tabs, REF-004 mode switcher, REF-012 Draw/Visualize/Present, REF-015 Remix/Code, REF-017 icon tabs.
- **Why:** Segmented pills imply interactivity; if they do not work they read as broken (A2 candidate principle 11). Layout shift from differently sized panels is the common defect. 5 of 18 curated live heroes carry an in-hero control; REF-012's switcher sits on an empty panel in the capture, which is the failure case.
- **Implementation:** `.panels{display:grid}.panels>*{grid-area:1/1;opacity:0;visibility:hidden;transition:opacity .2s}` `.panels>[aria-hidden=false]{opacity:1;visibility:visible}`; Emil tab indicator: animate `translate` and `scale`, not width.
- **Constraints:** Content-heavy panels (video) lazy-load only the active one (MOTION-011).
- **Anti-pattern:** Decorative tab pill with no behaviour; autoplay rotating every 3 s without pause; panels of different heights that push the page.
- **Validation:** Keyboard path by dispatching arrow keys and reading state: `const t=[...document.querySelectorAll('[role=tab]')]; t[0].focus(); t[0].dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight',bubbles:true})); t.map(x=>x.getAttribute('aria-selected'))` moves the selection and the panel. A panel switch leaves `document.documentElement.scrollHeight` unchanged (CLS 0); crossfade is 150-250 ms (grep). `capture.py <url> out --no-js` shows the first state complete, not an empty panel. NOT VERIFIED if not run.
- **Evidence:** OBS-004-017, OBS-003-010, OBS-008-021 (T3) · T3 (9 records: 003, 004, 011, 012, 013, 015, 016, 017, 019) · skill:emil:emil-design-eng L430 (tabs via duplicated list) · general · OBS-012-HE-1, OBS-018-HE-1, OBS-017-HE-1 · REF-004 · A2 candidate principle 11 (absorbed from HERO-016) · Confidence note: usage is corpus-observed; the implementation is a general recommendation.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on A11Y-003, MOTION-012, MOTION-002 · supports INTERACT-006

### INTERACT-005 · Accordions and FAQ: 150-250 ms height change, native element preferred
- **Priority:** SHOULD
- **Scope:** context:FAQ and expandable rows (7 of 24 records)
- **Instruction:** Use `<details>/<summary>` or a button with `aria-expanded`. Animate height with `grid-template-rows: 0fr to 1fr` or `details::details-content` + `interpolate-size`/`@starting-style` where supported, 150-250 ms `--ease-out`, plus an icon rotate. Exits are not slower than entrances. Only one open at a time is optional.
- **When to apply:** FAQ lists and feature accordions.
- **Why:** FAQ appears on 3 of 4 pages in batch A2 and in 7 records; Dockset uses `::details-content` transitions and `@starting-style` (S). Native elements bring keyboard and a11y for free; JS height measurement is a source of jank.
- **Implementation:** `details::details-content{transition:content-visibility .2s allow-discrete,height .2s;height:0}` `details[open]::details-content{height:auto}` with `interpolate-size:allow-keywords` (guard with `@supports`); fallback: no animation.
- **Constraints:** Support is partial; the no-animation fallback must be fully functional. Do not animate on every keyboard step of long lists.
- **Anti-pattern:** Animating `height` with JS per frame; 500 ms accordions; content inaccessible when collapsed (display none removes find-in-page).
- **Validation:** Works with JS off; Space/Enter toggles; `aria-expanded` (or native open) updates; duration 150-250 ms; no CLS beyond the expanded height.
- **Evidence:** live-site:dockset (S: details-content x3, starting-style x2) · T3 (7 records) · skill:emil:emil-design-eng L329-349
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-013

### INTERACT-006 · A product-UI micro-demo is a short, labelled loop that explains one thing and has a still fallback
- **Priority:** SHOULD
- **Scope:** archetype:product pages showing UI (Raycast, Artec, Cap, REF-018, REF-015)
- **Instruction:** Animate the product mock for a single purpose (type a query, filter a list, count a score, scan a list) in a loop of 3-8 s with a pause of 2-6 s between runs, started when 30 % visible and paused off-screen. Use `font-variant-numeric: tabular-nums` for counters, steps-style caret blink, and no more than 2 simultaneous moving elements in the mock. Provide the finished state as the poster/static state and label interactive demos explicitly ("a live demo. click around.").
- **When to apply:** Any mock with typed, counted or scanned content.
- **Why:** T1: Raycast types characters in its clipboard filter between scroll frames; Artec counts 72 to 81 in the first second; REF-018 labels its window interactive. T3: 9 records show typing/live demo clues, and 4 live captures show empty panels where the loop had not started (OBS-011-026, OBS-015-021, OBS-004-028): the idle state matters. emil purpose test counts "a marketing animation that shows how a feature works" as valid (L89). Choreograph "attention loops": first run after about 2.5 s, repeat every 6 s, stop on interaction.
- **Implementation:** CSS `steps()` typing (`@keyframes type{to{width:var(--ch)}}`) or WAAPI; counter via `requestAnimationFrame` updating one text node; wire pause to IO (MOTION-011).
- **Constraints:** Do not loop a demo that the user is reading; skip under reduced motion (show end state).
- **Anti-pattern:** Empty panel before the loop fires; demo that never stops; typing loop on 4 elements at once; unlabeled "interactive" mock that does not respond.
- **Validation:** `--no-js` and `--reduced-motion` captures: the mock shows its finished state; frames in `<vp>-scroll-motion.jpg` differ across at least 2 frames (it moves) when visible; DevTools shows animation paused when off-screen; at most 2 moving elements per mock.
- **Evidence:** T1 raycast (scroll frames), artec (counter), OBS-018-010, OBS-004-028 · OBS-011-026, OBS-015-021 (T3) · skill:emil:emil-design-eng L89; emil:choreograph L121-125
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-011, MOTION-012

### INTERACT-007 · Sticky navigation changes state with transform/opacity at a scroll threshold, in about 200 ms
- **Priority:** SHOULD
- **Scope:** context:pages with a sticky or floating nav
- **Instruction:** Make the nav `position:sticky/fixed`; on scroll past a small threshold (about 8-24 px, set by an IntersectionObserver sentinel, not a scroll handler) switch state by `data-scrolled`: compact the pill, add border/blur and shadow, with 150-250 ms transitions on `transform`, `opacity`, `background-color`, `box-shadow`. Do not shift page layout.
- **When to apply:** Floating pill and top-bar navs.
- **Why:** T1: Cap's nav is a full bar at load and a compact bordered pill after one scroll; Bevel and Dockset keep a fixed nav (scroll strips). The floating pill nav appears in 7 of 11 concept designs (A6) and in several live captures. Translucent material cost: apple L193 blur(20px) vs emil blur limit; performance wins (apple/emil conflicts table).
- **Implementation:** `<div class="sentinel"></div>` observed with `new IntersectionObserver(([e])=>nav.toggleAttribute('data-scrolled',!e.isIntersecting))`; `.nav{transition:padding .2s var(--ease-out),background-color .2s}` (padding triggers layout; prefer `transform: scale()` on an inner pill if possible).
- **Constraints:** Keep `backdrop-filter` blur at or below 20 px and test on Safari; under `prefers-reduced-transparency` use a solid background (SURF-004; apple L222).
- **Anti-pattern:** Scroll event handlers that animate nav height; nav that jumps and shifts content; nav disappearing on scroll-up.
- **Validation:** `desktop-scroll-motion.jpg` shows the compact state; document height unchanged between states (`vitals_lab_unthrottled.cls` at most 0.1); keyboard focus visible in both states (`focus_pass` has an outline or shadow on every stop).
- **Evidence:** T1 cap (scroll strip), bevel, dockset · OBS-014-001, OBS-003-001 (nav pill) · skill:emil:apple-design L179-197
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-013, SURF-004, A11Y-002

### INTERACT-008 · Carousels: native scroll-snap first, controls and keyboard, no autoplay by default
- **Priority:** SHOULD
- **Scope:** context:card/testimonial/gallery strips (10 of 24 records; Embla on Raycast)
- **Instruction:** Build with CSS `overflow-x:auto; scroll-snap-type:x mandatory`, edge peek (next card 8-15 % visible) as the scroll affordance, previous/next buttons with labels, dots reflecting position, and an edge mask. Add Embla (verified on Raycast) only for loop, drag physics or plugins. No autoplay; if autoplay exists it pauses on hover/focus/touch and respects reduced motion. Drag uses pointer events with `setPointerCapture`; 1:1 tracking, momentum on release, rubber-band at ends (apple L44-59, L153-162).
- **When to apply:** Strips of cards or reviews wider than the container.
- **Why:** Bleeding strips are the most common interactive signal (REF-010 OBS-010-015, REF-013 OBS-013-028, REF-026 OBS-026-005, REF-006 dots/arrows). Native snap is zero-JS and keyboard/trackpad friendly; arrows and dots without behaviour read as broken.
- **Implementation:** `.strip{display:flex;gap:24px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}` `.strip>*{flex:0 0 min(360px,80%);scroll-snap-align:start}` and buttons calling `strip.scrollBy({left:w,behavior:'smooth'})` (instant under reduced motion).
- **Constraints:** Dragging a carousel is the one place for velocity-aware springs (Motion/apple); skip for static 3-up walls.
- **Anti-pattern:** Autoplay marquee of testimonials; arrows with no `aria-label`; scroll hijack; cards cut with no affordance that they scroll.
- **Validation:** Keyboard: buttons focusable and scroll by one card; trackpad/touch swipes snap; `scrollBy` uses `behavior:'auto'` under reduced motion; the last card can be reached.
- **Evidence:** live-site:raycast (FX Embla) · OBS-010-015, OBS-013-028, OBS-026-005, OBS-006-041 (T3) · skill:emil:apple-design L44-59, L153-162 · general
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on MOTION-012, A11Y-003

### INTERACT-009 · Decorative hover physics (tilt, spring overshoot) is optional, local and gated
- **Priority:** CONSIDER
- **Scope:** archetype:playful / consumer-app brands with floating cards (Dockset)
- **Instruction:** Hero floaters may react to hover with a short spring-like transform (`transform .44s cubic-bezier(.2,1.5,.35,1)`, small translate/rotate) only under `(hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference)`. The effect is decorative: nothing essential, no layout, one element at a time, pointer-capture-free.
- **When to apply:** Playful brands with widget or sticker scatter.
- **Why:** Dockset's rule is gated exactly this way (S); overshoot `y1 = 1.5` gives a toy-like settle that professional/dashboard brands should not use (emil L578-582: "Match the motion to the mood"; apple default bounce 0).
- **Implementation:** `@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){.hero-float{transition:transform .44s cubic-bezier(.2,1.5,.35,1)}.hero-float:hover{transform:translate(var(--dx),var(--dy)) rotate(var(--r))}}`.
- **Constraints:** Do not use on content that must be clicked precisely; not for B2B/security tone.
- **Anti-pattern:** Mouse-follow parallax on the whole hero; tilt on text; bounce on primary buttons.
- **Validation:** The same rule block contains all three media features; effect off in `--reduced-motion` run; no `:hover` change to layout (box size) of the element.
- **Evidence:** live-site:dockset (S) · skill:emil:emil-design-eng L160-195, L578-582 · skill:emil:apple-design L84-106 · Confidence note: verified on Dockset only; archetype-limited.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on INTERACT-002, MOTION-012
