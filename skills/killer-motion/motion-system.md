# Motion system: tokens, choreography, technique choice
> **Read when:** you set durations, easings, springs or stagger, choose the animation technique, or must reconcile "UI under 300 ms" with a slower marketing entrance. **Rules:** MOTION-001 to 013, INTERACT-001, 002, 009. **Evidence:** ../killer-landing/references-db/research/motion.md (sections 1, 2, 4), ../killer-landing/references-db/live-site-forensics.md ("Verified motion values").

## Core idea
Motion is an enhancement layer: content exists without it, and it only explains, guides or marks the brand. Controls answer in 100-300 ms; a one-time entrance may declare 0.55-0.9 s because out-expo curves front-load the travel. Few tokens used consistently read as authored.

Corpus bias: the reference pages are a curated, survivorship-biased sample of premium software and app pages (6 had their CSS read; 14 were inspected in total). "N of 6" below counts that sample, not the web. It shows what well-regarded pages ship, not what converts.

## Evidence tiers (kept apart)
| Tier | Meaning | Use |
|---|---|---|
| OBSERVED | capture.py frames of a live page | order of events and final state only; never a millisecond (see verification.md) |
| SOURCE | values read from live HTML/CSS/inline JS | the only basis for a number labelled "observed" below |
| INFERRED | clues from still images | existence of a pattern, never timing |
| CALC | derived from a curve or a spring formula | exact maths, label it as derived |
| GENERAL | skill guidance or craft judgement | a default, not a finding |

## Decisions

### Easing tokens (MOTION-002)
```css
:root{
  --ease-out-expo:cubic-bezier(.16,1,.3,1);   /* hero / section entrance */
  --ease-out:cubic-bezier(.22,1,.36,1);       /* word rise, panels, default */
  --ease-soft:cubic-bezier(.2,.8,.2,1);       /* scroll reveals, menus */
  --ease-in-out:cubic-bezier(.77,0,.175,1);   /* on-screen moves, scrubbed morphs */
}
```
| Token | Source (SOURCE tier) | Notes |
|---|---|---|
| `--ease-out-expo` | WorkOS `atlas-rise` .8 s | also Raycast (6), Cap (3), Artec (1) |
| `--ease-out` | Cluely word rise .55 s (inline), Dockset `home-enter`, WorkOS (12 uses) | within 3 % of emil's `(.23,1,.32,1)` and Raycast's 21 uses of it: pick one per page |
| `--ease-soft` | Artec reveal .9 s, Dockset menu | |
| `--ease-in-out` | emil-design-eng (plugin copy), GENERAL | not seen in the six sites |
| `linear` | Cluely, Cap, Dockset marquees | constant motion, progress, scrub |
| overshoot `(.2,1.5,.35,1)` | Dockset hover .44 s | decorative hover only (INTERACT-009) |

Never `ease-in` for UI; never the default `ease` for entrances.

**The corpus does not converge on one curve.** Recount over six CSS files (179 `cubic-bezier` occurrences): Tailwind default `(.4,0,.2,1)` 65 (Cap alone 59), Raycast `(.23,1,.32,1)` 21, `(.22,1,.36,1)` 16, `(.16,1,.3,1)` 13. The out-expo family (three curves) is 48 of 179 and on 5 of 6 sites. The token set above is a recommendation drawn from that family. Reason for few tokens: one vocabulary looks authored; the sites do not prove it converts better.

### Duration bands (MOTION-002, baseline unless noted)
| Role | Band | Observed (SOURCE) |
|---|---|---|
| Press | 100-160 ms | Cap .12/.18 s, Cluely .16 s, Dockset .18 s |
| Hover / colour / opacity | 150-250 ms (to 300) | Raycast .2/.3 s, Dockset .16 s |
| Menu / popover / panel / tab swap | 140-250 ms | Dockset .14/.18 s, WorkOS .2 s |
| Micro entrance (word, chip) | 360-600 ms | Dockset .36, Artec .42, Raycast .4, Cluely .55 s |
| Hero / section entrance | 600-900 ms | WorkOS .8, Artec .9, Raycast 1.0 s |
| Ambient drift | 9-13 s per cycle | Dockset 9 s, per-layer 13 s |
| Marquee | 20-60 s (wall up to 80 s) | Cluely 20/60, Cap 30, Dockset 80 s |

### Springs
| Use | Value | Kind |
|---|---|---|
| Default (Motion) | `{type:'spring',bounce:0,duration:.4}` | GENERAL (apple-design, plugin copy; Motion's `damping` is a physics coefficient, not a 0-1 ratio) |
| Playful or decorative | bounce .1-.3 | GENERAL (emil-design-eng) |
| Tripsy (Framer) | stiffness 400, damping 30, mass 1; delay .2 s or .4 s | SOURCE; derived: ratio .75, overshoot about 2.8 %, 2 % settle about .27 s (CALC) |

A spring is the right tool only for gestures with velocity handoff (drag, sheet, carousel release). A page-load fade does not need one.

### Perceived versus declared duration (MOTION-003)
Out-expo curves finish most of the travel early. CALC, exact:
| Entrance | 50 % | 90 % | 98 % |
|---|---|---|---|
| `(.16,1,.3,1)` at .8 s (WorkOS) | 81 ms | **263 ms** | 434 ms |
| `(.22,1,.36,1)` at .55 s (Cluely) | 72 ms | 206 ms | 318 ms |
| `(.2,.8,.2,1)` at .7 s | 91 ms | 276 ms | 456 ms |
| CSS `ease-out` at .8 s | 274 ms | 592 ms | 713 ms |

Resolution of the conflict: emil's "UI animations under 300 ms" governs controls the user triggers many times (press, hover, menu, tab, accordion). A hero entrance is seen once, and with an out-expo curve the eye registers arrival by about 260 ms while a sub-pixel tail runs on. So declare 0.55-0.9 s only with an out-expo-family curve and check that the 90 % point is at most about 350 ms. A .8 s entrance on `ease` or `ease-in-out` fails this check: it is visibly moving the whole time.

### Distance (MOTION-005)
| Item | Travel | Observed |
|---|---|---|
| Text, cards | 8-20 px | Cluely 8, Cap 14, WorkOS 18, Raycast 20 |
| Masked word or line | 100-125 % of its own height | Cluely 1.25em, Artec 110 % |
| Large product frame | up to 32 px, scale .965, start opacity .35 | Cap `bfRiseFrame` |
| Scroll-linked rise | at most about 72 px over .42 of viewport height | Artec |
| Never | `scale(0)` start; text travel over about 40 px | emil-design-eng |

### Choreography (MOTION-004, MOTION-007)
- At most 3 signature moments per page, taken from DESIGN-DIRECTION.md (typical: hero entrance, one scroll story, one product demo). Everything else is micro-interaction only.
- Cast: lead (H1) first; support (sub, CTA, proof) after; decoration fades only; nav and containers stay static. One entrance per container: never animate a parent and its children.
- Steps are non-uniform. Never `delay: i*0.1` on every child.

| Level | Step | Observed (SOURCE) |
|---|---|---|
| Text block (H1, sub, CTA) | 40-100 ms | WorkOS `--rise-delay` .08 / .12 / .16 s |
| Words inside the H1 | 100 ms | Cluely: 5 words at 0, .1, .2, .3, .4 s, .55 s each |
| Blocks | 150-300 ms | Raycast 0 / .2 / .35 / .5 s, Artec .3 s |
| Product UI groups (menus, lists) | 30-80 ms | emil-design-eng; no stagger on keyboard-triggered UI |

Marketing steps of 100-150 ms on 0.5-0.6 s entrances come from emil's choreograph skill (rare moments). The 30-80 ms figure is for product UI.

Budget: last hero item settled by about 1.5 s (GENERAL; hard ceiling 2 s). Observed spans: WorkOS about 1 s, Raycast 1.5 s, Cluely sub-copy 1.7 s (its CTA time is unknown: script-revealed). Primary CTA visible by about 1.5 s and never behind `pointer-events:none`. Lead text uses `animation-fill-mode: both` with a `from`-only keyframe (recipes.md).

Anti-example: Cluely's `#download-button` ships `style="opacity:0;transform:translateY(16px)"` in the served HTML and is revealed by script (SOURCE). That hides the primary action without JS and breaks MOTION-001. Do not copy it.

Entrance styles seen: rise + fade (WorkOS, Raycast, Cluely), blur 4 px to sharp + fade, no travel (Dockset, Cap), two-tier delay over a spring (Tripsy), product-only entrance with static copy (Bevel). Pick by the direction's mood; none is required.

### Technique decision table (MOTION-010, MOTION-011; library choice owned by IMPL-004)
Choose the first row that does the job. Reuse what the project already ships.

| Step | Use for | Cost | Do not use for |
|---|---|---|---|
| 1. CSS transitions/keyframes + one IntersectionObserver | entrances, reveals, hover, press, marquees, ambient drift, accordion | 0 KB; compositor-friendly | JS-sequenced timelines, gestures |
| 2. WAAPI (`el.animate`) | JS must sequence, await `finished`, reverse or cancel | 0 KB; compositor for opacity/transform | scrubbing by scroll |
| 3. Motion (motion.dev) | spring with velocity handoff, drag, shared-element/layout, React exit | bundle weight; layout, inertia and motion-value animations run on the main thread | page-load fades, scroll reveals |
| 4. GSAP + ScrollTrigger (+ Lenis) | pinned or scrubbed stories (3+ sequential states tied to scroll) | about 70 KB+ and a scroll engine; Lenis replaces native wheel smoothing | fades; any story that works as tabs or a stack |
| 5. Rive / Lottie | illustrative loops and state machines | runtime + asset weight; needs poster, lazy load, reduced-motion path | text, UI that CSS can move |
| 6. three.js / WebGL | real 3D interaction | heaviest; see ../killer-visuals/rules.md (3D-*) | decoration |

Observed in the corpus: CSS + IntersectionObserver is the norm; GSAP + ScrollTrigger + Lenis verified on one site (Bevel); Rive on Calendly and Vovy; Embla on Raycast; Framer on Tripsy. No site's Next.js/Astro bundle was read, so Motion/framer use elsewhere is UNKNOWN. CSS `animation-timeline` scroll-driven animations: 0 of 6 sites; support NOT CHECKED, treat as an enhancement behind `@supports`, never a dependency.

Lenis rules: only inside a scrubbed story; never instantiated under reduced motion (tear down on the `change` event); `data-lenis-prevent` on inner scrollers; skip on touch. UNRESOLVED: net effect of Lenis on conversion and accessibility (Bevel) is unmeasured.

## How it changes by archetype
Archetype names follow ../killer-landing/references-db/research/archetypes.md.

| Archetype | Motion differs by |
|---|---|
| Quiet Product Stage | small rises (WorkOS 18 px), product-UI micro-demo as the signature; no ambient layers |
| Sky and Glass Atmosphere | word-rise H1 (MOTION-007), 8-20 px section reveals, slow ambient drift under MOTION-008 limits |
| Scene as Place / Playful World | ambient layers, parallax capped at 72 px, overshoot hover (INTERACT-009) allowed; static stacked fallback is mandatory |
| Night Stage | glow and shimmer are loops: pause off-screen, remove under reduced motion |
| Flat Slab and Paper, Swiss / Typographic Grid, Editorial Luxury | near-static: press, hover and one hero entrance; a masked word reveal is the one flourish |
| Technical Blueprint | draw-on lines and stepped demos; no bounce |
| Playful Maximalist | bounce .1-.3 and rotation wobble allowed here only, on a few elements; ambient loops pause off-screen; a calm reading lane stays still; static stacked fallback and still state mandatory (MOTION-001); GENERAL RECOMMENDATION, no corpus |
| Typeset / Printed Ephemera | near-static like paper: stamp-down or type-on as the one flourish, 150-400 ms, no bounce; static grain only; still state mandatory (MOTION-001); GENERAL RECOMMENDATION, no corpus |
| Feature-dense app page | one pinned story (MOTION-010) only if 3+ states depend on scroll |

A static hero (image, video, type-as-image) needs no choreography (MOTION-004 scope).

## Recipes
All code is in recipes.md. This file holds numbers and choices only.

## Conflicts resolved
| Conflict | Resolution |
|---|---|
| emil `animate` scroll-reveal recipe hides content by default (`.reveal{clip-path:inset(0 0 100% 0)}`) | **MOTION-001 overrides it.** Valid for an app; for a landing page content is visible by default and the hidden state is armed only after the observer works, inside `no-preference`. |
| emil "under 300 ms" vs .55-.9 s entrances | Frequency gate plus the 90 % point (above). Controls stay 100-300 ms. Modals, drawers and sheets: up to about 500 ms per emil's plugin copy. |
| emil stagger 30-80 ms vs Cluely 100 ms, Raycast 150-200 ms | 30-80 ms is product UI; marketing moments use 100-150 ms (MOTION-004). |
| apple "avoid slow loops near 0.2 Hz, full-viewport moving backgrounds" | That sits in the reduced-motion section: obey it under `reduce` (MOTION-012). Under default motion, ambient motion is a direction decision: small, slow, off-screen-paused (MOTION-008). |
| apple restraint vs expressive marketing | killer-landing owns intent; apple-design is the quality bar for feel only. |
| Press scale: better-ui .96 vs emil .97 | INTERACT-001 uses .97 (range .95-.98). |
| emil `--ease-out (.23,1,.32,1)` vs corpus `(.22,1,.36,1)` | Same within 3 % of duration; one per page. |
| baseline-ui "never custom easing" | The MOTION-002 token set wins; controls may still use a stock curve. |
| gsap-performance "will-change on animating elements" | MOTION-013: only after a measured stutter, removed afterwards. |
| emil "reduced motion = fewer, not zero" vs Cluely/Dockset `animation:none` | Both pass: remove travel, keep the final state visible; a 150-200 ms fade is optional. |

**`transition: all` stays an anti-pattern although 5 of 6 source-read sites declare it** (Raycast writes it 17 times; Tailwind `transition-property:all` in Cluely, WorkOS, Artec; Cap 4 rules including a global `a{...}`; Dockset 0). Prevalence in a curated sample is not evidence of safety. The cost: `all` animates every property that changes, including layout and paint properties (width, height, margin, box-shadow, filter) and anything a later class adds, so a harmless style edit becomes a per-frame layout or paint cost on the main thread, and unintended properties animate (theme, focus, state changes). Listing properties keeps animation on `opacity` and `transform`. MOTION-013 is SHOULD for this reason: a craft default, not a function bar. In Tailwind use `transition-[opacity,transform]`, `transition-opacity` or `transition-transform`.

`will-change` is on 6 of 6 sites (1-11 uses) and unmeasured: do not copy it.

## Failure modes
| Failure | Fix |
|---|---|
| Hidden base state (`opacity:0` in base CSS, inline `opacity:0` on a CTA) | arm after JS, inside `no-preference` (MOTION-001) |
| Same reveal on every element | choose moments; lead elements only (MOTION-006) |
| Long entrance on `ease` | out-expo curve and check the 90 % point (MOTION-003) |
| Parent and children both animate | one entrance per container (MOTION-004) |
| Five curves, six durations | token set (MOTION-002); at most 4 distinct non-loop easings |
| Library for fades | step 1 or 2 of the table |
| Pinned story with 2000-4000 px of empty runway (REF-011 spends 46 % of its height on runway) | static stack first; at most 150 vh per state (MOTION-010, QA-004) |
| `video.play()` AbortError (seen on Bevel) | `.catch(()=>{})` and observer-driven play/pause (MOTION-011) |
| Hover-only content | visible by default on touch and focus (INTERACT-002) |

## Checks
- MOTION-001: `--no-js` run: footer "JavaScript was DISABLED", `"no_js": true`; grep no base `opacity:0` on reveal selectors.
- MOTION-002/013: grep `transition`/`animation`: easings resolve to tokens; 0 `transition: all`, 0 `transition-all`.
- MOTION-003: compute the 90 % point per entrance; at most about 350 ms.
- MOTION-004: delays not all equal; largest delay + duration at most about 1.5 s; CTA not hidden by inline style.
- MOTION-012: `--reduced-motion` run, `reducedMotionCss` or `reducedMotionJs` true in `report.json` (a false value with the reset inside an `@layer` is a tool false negative: grep the CSS).
- Procedure and limits of frame evidence: verification.md; gate rules QA-001 and QA-004.
