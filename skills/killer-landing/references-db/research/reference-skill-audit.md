# Reference skill audit: apple-design and emil-design-eng

Audited 2026-12-02. Every file in both user-level folders was read in full. Line numbers below refer to the USER-LEVEL copies unless marked "(plugin)". Nothing in either skill folder was modified.

Purpose: let a new landing-page skill point at these two skills by path and line range instead of duplicating them.

---

## 0. Headline findings

- Each skill is a single file (`SKILL.md`), no supporting files, no assets, no scripts.
- Both are about interaction motion and component polish. Neither covers landing-page art direction, imagery, narrative, copy, hero composition or section architecture (see section 5 of each skill).
- The plugin copies are NEWER (written 2026-12-01 vs 2026-10-11 and 2026-06-15) and contain corrections the user-level copies lack. Section 1 of each skill lists them.
- Both skills answer a bare invocation with one canned sentence and nothing else (apple-design lines 10-14, emil-design-eng lines 10-14). A landing-page skill that invokes them must pass a specific question.

---

# PART A. apple-design

## A1. Inventory and copies

| Item | Value |
| --- | --- |
| User-level | `~/.claude/skills/apple-design/SKILL.md`, 290 lines, 23,326 bytes, modified 2026-10-11 |
| Plugin copy | `~/.claude/plugins/cache/emilkowalski/emil/cdc447ac47ad/skills/apple-design/SKILL.md`, 287 lines, 23,139 bytes, modified 2026-12-01 |
| Other files | none in either folder |
| Invocation names | `apple-design` (user-level), `emil:apple-design` (plugin) |
| Frontmatter description | "Apple's approach to interface design and fluid, physical motion, translated for the web. Use when building or reviewing gesture-driven UI, spring animations, drag/swipe/sheet interactions, momentum and interruptible transitions, translucent materials and depth, typography ..., reduced-motion, or the design foundations ..." |

`diff -rq` result: `SKILL.md` differs. Plugin is newer, 3 lines shorter. Diff (user-level `<` vs plugin `>`):

1. Line 96: user-level says "A safe house style is `damping: 1.0` springs everywhere by default". Plugin says `bounce: 0` instead and adds "(Motion's `damping` is a physics coefficient, not Apple's damping ratio)". The user-level wording is a trap: Motion's `damping` is not a 0-1 ratio. The plugin is correct.
2. Line 147 (user-level only): "Mirror the easing on reversible transitions ... inverse cubic-bézier control points". Removed in plugin.
3. Line 175 (user-level only): "Keep the per-frame positional change below the perception threshold to avoid strobing." Removed in plugin.
4. Line 177: user-level says hint with `will-change` where motion is imminent. Plugin says add `will-change` "only after you measure a shift or dropped frames (see `../animation-performance/SKILL.md`)".
5. Quick Reference rows 283-284 (user-level): "Reversible transition / Mirror the easing curve" and "Decide reverse vs. commit / Use velocity sign, not position" are replaced in the plugin by one row "Decide reverse vs. commit / Snap to the point nearest the projected endpoint". The user-level "velocity sign" row contradicts section 6 (nearest snap to projected endpoint); the plugin fixes that.

Recommendation: reference the plugin copy (`emil:apple-design`) for values. If only the user-level copy is referenced, ignore the 5 items above.

## A2. Philosophy

"An interface feels alive when motion starts from the current on-screen value, inherits the user's velocity, projects momentum forward, and can be grabbed and reversed at any instant" (line 18). The goal is for an interface to stop "feeling like a computer" and become "a seamless extension of us" (line 22), by behaving like the physical world: "things respond instantly, move continuously, carry momentum, resist at boundaries, and can be redirected mid-motion" (line 24). Springs are the tool because they are "inherently interruptible and velocity-aware" (line 18). Apple frames design as serving "safety/predictability, understanding, achievement, and joy" (line 26). Section 16 widens this into eight principles (Purpose, Agency, Responsibility, Familiarity, Flexibility, Simplicity "not minimalism", Craft, Delight) where delight is "the result of getting the other seven right, not confetti tacked on top" (line 258).

## A3. Concepts taught

| Concept | Lines | Concrete values quoted |
| --- | --- | --- |
| Response: respond on pointer-down | 28-42 | `.button:active { transform: scale(0.97); transition: transform 100ms ease-out; }` (38-41); "~300ms tap delay" (33) |
| Direct manipulation / 1:1 tracking | 44-59 | `setPointerCapture`; keep grab offset `e.clientY - el.getBoundingClientRect().top` (56); track last few `pointermove` samples (51) |
| Interruptibility | 61-71 | Animate from presentation value, not target; avoid CSS transitions and `@keyframes` for gesture-driven UI (69); separate X and Y springs (71) |
| Springs: damping ratio and response | 73-106 | Damping `1.0` default, `~0.8` only after momentum (84-86). Table (90-94): Move/reposition `1.0` / `0.4`; Rotation `0.8` / `0.4`; Drawer/sheet `0.8` / `0.3`. Motion code: `{ type: 'spring', bounce: 0, duration: 0.4 }` (102), `{ type: 'spring', bounce: 0.2, duration: 0.4 }` (105) |
| Velocity handoff | 108-118 | `relativeVelocity = gestureVelocity / (targetValue − currentValue)` (115); worked example 50 / 100 = 0.5 (118); Motion takes raw px/s |
| Momentum projection | 120-139 | `(initialVelocity / 1000) * decelerationRate / (1 - decelerationRate)` (131); `decelerationRate` 0.998 normal, 0.99 snappier (129) |
| Spatial consistency | 141-147 | Enter and exit on the same path; `transform-origin` at trigger; mirrored easing (147, removed in plugin) |
| Hint in direction of gesture | 149-151 | Qualitative (Control Center "grow up and out toward your finger") |
| Rubber-banding | 153-162 | `(overshoot * dimension * constant) / (dimension + constant * Math.abs(overshoot))`, `constant = 0.55` (159) |
| Gesture feel checklist | 164-169 | ~10px hysteresis and hit padding (166-167); parallel gesture detection; avoid `swipeleft`-type final-state events |
| Frame-level smoothness | 171-177 | Animate only `transform` and `opacity`; `requestAnimationFrame`; motion blur or stretch on very fast motion |
| Materials and depth | 179-197 | `background: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px) saturate(180%); border-top: 1px solid rgba(255, 255, 255, 0.4)` (193-195). Rules: never stack a light translucent surface on another (184); bigger surface = stronger blur and deeper shadow (185); scroll-edge gradient or blur mask instead of 1px divider (188); animate blur radius and scale together on enter and exit (189); dim with scrim for modal, no scrim for parallel panel (186) |
| Multimodal feedback | 199-205 | Causality, Harmony (same frame), Utility |
| Reduced motion and accessibility | 207-224 | `prefers-reduced-motion`: cross-fade, drop overshoot; `.sheet { transition: opacity 200ms ease; transform: none !important; }` (219); `prefers-reduced-transparency`: `background: white; backdrop-filter: none` (222); `prefers-contrast: more`; avoid full-viewport moving backgrounds and slow loops "near 0.2 Hz / one cycle per 5s" (215); ease dark/light brightness jumps; fade big surfaces during large moves |
| Typography | 226-245 | Tracking is size-specific: tighten large, near 0 body (230). Code: `font: 100%/1.5 system-ui, sans-serif` (237); display `font-size: clamp(2rem, 5vw, 4rem); line-height: 1.05; letter-spacing: -0.02em; font-optical-sizing: auto;` (240-243). Leading is inverse to size (231); weight + size + leading as a set (232); `rem`/`em` spacing (233); system font by default (234) |
| Eight principles | 247-258 | Purpose, Agency, Responsibility, Familiarity, Flexibility, Simplicity (not minimalism), Craft, Delight. No numeric values |
| Tactical UX rules | 260-265 | Four feedback kinds (status, completion, warning, error); wayfinding four questions (263); proximity and mapping (264); name nav items for contents, not "Home" (265) |
| Process | 267-271 | Interactive prototype over static designs; design interaction and visuals together; slow-motion review |
| Quick Reference table | 273-290 | Restates the above: damping 1.0 / response 0.3-0.4, momentum damping ~0.8, `d ≈ 0.998`, `-0.02em` |

## A4. Workflows and checklists it prescribes

- Gesture feel checklist, lines 164-169 (tap, drag, parallel recognition, disambiguation).
- Multimodal three-rule test (Causality, Harmony, Utility), lines 201-205.
- Accessibility triple: reduced-motion, reduced-transparency, contrast, lines 209-224.
- Design foundations as a reasoning vocabulary (eight principles), lines 249-258.
- Process loop: prototype interactively, build interaction and visuals together, review in slow motion, test with real people, lines 267-271.
- Quick Reference lookup table, lines 273-290.
- No step-by-step build workflow and no review output format.

## A5. Problems solved, and what it does NOT address

Solves: laggy or dead-feeling interaction, non-interruptible animations, jumpy drag-to-animation handoff, flick behaviour on sheets and carousels, glass and blur chrome, size-aware type tracking and leading, reduced-motion fallbacks, general UX principles.

Does NOT address for landing pages:
- Art direction, palette, visual identity, brand voice.
- Imagery, photography, illustration, product screenshots, video, 3D.
- Page narrative and story arc, section order, section architecture.
- Hero composition, headline/subhead/CTA layout.
- Conversion copy, proof, pricing, CTAs, forms.
- Scroll-driven storytelling (no scroll-linked animation, pinning, parallax recipes; it only warns against parallax in reduced-motion, line 211).
- Responsive layout system, grid, spacing scale. Only `rem` guidance (233).
- Color, contrast values, dark mode palette (only "ease dark/light changes", 215).
- Font choice for brand (it says default to system font, 234).
- Performance budgets, image loading, Core Web Vitals.

## A6. Landing-page relevance

Reference by path and range (use the plugin copy where it differs):
- Typography: lines 226-245 (tracking, leading, `clamp()` display, `-0.02em`, `font-optical-sizing: auto`). Strongest direct fit.
- Materials for sticky nav and glass cards: lines 179-197 (`blur(20px) saturate(180%)`, no stacking light on light, scroll-edge gradient instead of divider).
- Reduced motion, transparency, contrast: lines 207-224, mandatory for any landing page with motion.
- Press feedback on CTAs: lines 36-42 (`scale(0.97)`, `100ms ease-out`).
- Spring defaults for any interactive element (carousel, tabs, draggable demo): lines 84-106.
- Momentum and rubber-band: lines 120-162, only if the page has a draggable carousel or sheet.
- Principles 6 (Simplicity) and 7 (Craft): lines 256-257, as review language.
- Process (prototype, slow-motion review): lines 267-271.

Invoke as a skill: `emil:apple-design` with a concrete question (for example "review this nav's glass material and the reduced-motion fallback"). Not for art direction or composition.

Irrelevant: sections 2, 5, 6, 8, 9, 10 (gesture mechanics) unless the page has drag UI; section 13 (haptics/sound) for a web landing page; principles 2, 3, 5 (Agency, Responsibility, Flexibility) as written for app UX.

## A7. Conflicts with landing-page needs and suggested precedence

| Conflict | Where | Suggested precedence |
| --- | --- | --- |
| Restraint ("Simplicity not minimalism", "decide what not to build", 252, 256) vs expressive marketing motion and visual impact | 249-258 | Landing-page skill owns expressive intent. Use Apple only as the quality bar for feel (response, interruptibility, a11y). |
| "Avoid full-viewport moving backgrounds" and slow looping oscillation near 0.2 Hz | 215 | Reduced-motion rule: obey it under `prefers-reduced-motion`. Under default motion, ambient hero backgrounds are a landing-page decision; if used, keep them slow, semi-transparent and compositor-only. |
| "Default to the platform's system font before a custom face" | 234 | Landing page brand typography overrides. Keep the tracking and leading rules (230-231), which apply to any face. |
| "Name nav items for contents, not Home" and "show common path first" | 265, 256 | Landing pages have a single conversion path. Apply naming specificity to CTAs and nav labels, ignore app-navigation wayfinding (263). |
| "Avoid CSS transitions and keyframes for gesture-driven UI" | 69 | Applies only to drag/gesture. Page-load, scroll-reveal and hover motion on a landing page may use CSS (this agrees with emil-design-eng line 516). |
| Material blur cost (`blur(20px)`) on mobile and Safari | 193 | emil-design-eng line 322 warns heavy blur is expensive in Safari. Precedence: performance budget wins, test on device. |
| Damping text at user-level line 96 is wrong for Motion | 96 | Use plugin wording: `bounce: 0`, not `damping: 1.0`. |

---

# PART B. emil-design-eng

## B1. Inventory and copies

| Item | Value |
| --- | --- |
| User-level | `~/.claude/skills/emil-design-eng/SKILL.md`, 679 lines, 28,014 bytes, modified 2026-06-15 |
| Plugin copy | `~/.claude/plugins/cache/emilkowalski/emil/cdc447ac47ad/skills/emil-design-eng/SKILL.md`, 684 lines, 28,941 bytes, modified 2026-12-01 |
| Other files | none in either folder |
| Invocation names | `emil-design-eng` (user-level), `emil:emil-design-eng` (plugin) |
| User-level description | "This skill encodes Emil Kowalski's philosophy on UI polish, component design, animation decisions, and the invisible details that make software feel great." No trigger conditions. |

`diff -rq` result: `SKILL.md` differs. Plugin is newer and 5 lines longer. Differences (user-level `<` vs plugin `>`):

1. Frontmatter: plugin adds a "Use when building or reviewing a UI component's interactions and polish ... and no narrower skill fits" trigger. Plugin drops the animations.dev course link from the greeting (line 12).
2. Easing variable: plugin writes `var(--ease-out)` in examples (lines 44, 54, 207, 255, 302, 417, 599, 616, 669) where user-level writes `ease-out`. NOTE: plugin examples reference `--ease-out` but the plugin copy still defines it at the same place (user-level 112); fine.
3. Popover origin: plugin drops the Radix variable `var(--radix-popover-content-transform-origin)` (user-level lines 48, 239-242, 672) and keeps Base UI `var(--transform-origin)` only.
4. Duration rule (line 135): user-level "UI animations should stay under 300ms". Plugin: "UI animations stay under 300ms. Modals, drawers, sheets, and toasts are the documented exceptions (modals and drawers up to 500ms; toasts use Sonner's 400ms `ease`)". Checklist row 674 is amended to match.
5. Spring mouse example (162-173): plugin imports from `motion/react`, uses `useTransform(mouseX, (x) => x * 0.1)` and `useSpring(rotation, ...)`. The user-level `useSpring(mouseX * 0.1, ...)` passes a plain number computed once, which does not actually track the mouse.
6. Hardware acceleration caveat (500-516): user-level says Framer Motion `x`/`y`/`scale` are NOT hardware accelerated. Plugin says from `motion` 14.2 they are, lists what still runs on the main thread (layout animations, `onUpdate`, `transformTemplate`, inertia, motion-value-driven values), and reframes CSS animations as compositor-run for `transform`/`opacity`. User-level claim is outdated.
7. Reduced-motion example: plugin adds the missing `@keyframes fade { from { opacity: 0; } }` (after line 542).
8. Sonner stat "13M+ weekly npm downloads" (564) removed in plugin; "fully hardware-accelerated" (442) removed.
9. Stagger delays (626-629): user-level 100ms/150ms for items 3 and 4; plugin 90ms/120ms. Plugin adds a pointer to `../choreograph/SKILL.md` ("one entrance per container, non-uniform delays", line 645).
10. Checklist row 678: user-level "enter 2s, exit 200ms"; plugin "enter 250ms, exit 200ms". The user-level example conflicts with its own under-300ms rule.
11. Checklist row 677: user-level "Framer Motion x/y props under load" fix; plugin "Upgrade to 14.2+, or use `transform: "translateX()"`".

Recommendation: reference the plugin copy (`emil:emil-design-eng`). Items 4, 5, 6 and 10 change the advice materially. The plugin copy points to sibling skills `../choreograph` and `../animation-performance`; they appear in the skill list as `emil:choreograph` and `emil:animation-performance` but were NOT read in this audit.

## B2. Philosophy

"Taste is trained, not innate": a trained instinct "to see beyond the obvious and recognize what elevates" (lines 20-22). "Unseen details compound": most details users never notice, "and that is the point" (28), quoting Paul Graham's "a thousand barely audible voices all singing in tune" (30). "Beauty is leverage": "Good defaults and good animations are real differentiators" (36). The working method is a decision framework asked before any animation code: should it animate (frequency), why (purpose), which easing, how fast (lines 62-135). The test is fit to context: "Match the motion to the mood" (582).

## B3. Concepts taught

| Concept | Lines | Concrete values quoted |
| --- | --- | --- |
| Required review format | 38-60 | Markdown table with `Before | After | Why` columns, one row per issue; list format forbidden |
| Frequency gate | 66-79 | 100+/day: none; tens/day: remove or reduce; occasional (modals, drawers, toasts): standard; rare/first-time (onboarding, celebrations): "Can add delight" (74-75). Never animate keyboard actions (77) |
| Purpose test | 81-93 | Valid: spatial consistency, state indication, explanation ("a marketing animation that shows how a feature works", 89), feedback, preventing jarring changes. "If the purpose is just 'it looks cool' and the user will see it often, don't animate" |
| Easing decision tree and curves | 95-123 | Enter/exit: ease-out; on-screen move: ease-in-out; hover/color: ease; constant: linear. `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)` (112); `--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)` (115); `--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1)` (118). Never `ease-in` for UI (121). Resources: easing.dev, easings.co (123) |
| Duration table | 125-135 | Button press 100-160ms; tooltips/small popovers 125-200ms; dropdowns/selects 150-250ms; modals/drawers 200-500ms; marketing/explanatory "Can be longer" (133). Rule: stay under 300ms (135; plugin adds modal/drawer/sheet/toast exceptions) |
| Perceived performance | 137-145 | Fast spinner, 180ms vs 400ms select, instant subsequent tooltips |
| Springs | 147-195 | Apple style `{ type: "spring", duration: 0.5, bounce: 0.2 }` (182); physics `{ mass: 1, stiffness: 100, damping: 10 }` (188); keep bounce "0.1-0.3", avoid in most UI (191). Mouse-tracking `useSpring` with `stiffness: 100, damping: 10` (169-172); decorative only (175) |
| Button press feedback | 199-213 | `transition: transform 160ms ease-out`; `:active { transform: scale(0.97); }`; range 0.95-0.98 (213) |
| Never animate from scale(0) | 215-232 | Start `scale(0.95); opacity: 0`; "scale(0.9) or higher" (219) |
| Origin-aware popovers | 234-250 | `transform-origin: var(--radix-popover-content-transform-origin)` (241) or `var(--transform-origin)` (246); modals stay centered |
| Tooltip skip-delay | 252-272 | `transition: transform 125ms ease-out, opacity 125ms ease-out`; hidden state `opacity: 0; transform: scale(0.97)`; `[data-instant] { transition-duration: 0ms; }` |
| Transitions over keyframes | 274-293 | `.toast { transition: transform 400ms ease; }` |
| Blur to mask crossfades | 295-322 | `filter: blur(2px)` with `opacity: 0.7`, `filter 200ms ease, opacity 200ms ease` (316-319); keep blur under 20px (322) |
| `@starting-style` entry | 324-349 | `opacity 400ms ease, transform 400ms ease`; start `translateY(100%)`; `data-mounted` fallback |
| Transform mastery | 351-396 | `translateY(100%)` self-relative; `scale()` scales children; `preserve-3d`, `translateZ(72px)` orbit (386-389); `transform-origin` |
| clip-path animation | 398-442 | `inset(0 100% 0 0)` hidden to `inset(0 0 0 0)` (409-414); hold-to-delete 2s linear press, 200ms ease-out release (424, 434); scroll image reveal `inset(0 0 100% 0)` to `inset(0 0 0 0)` with `useInView` `{ once: true, margin: "-100px" }` (438); comparison slider `inset(0 50% 0 0)` (442); tabs via duplicated list (430) |
| Momentum dismissal | 446-457 | `velocity = Math.abs(swipeAmount) / timeTaken`; dismiss if `velocity > 0.11` regardless of distance (448, 454) |
| Boundary damping, pointer capture, multi-touch, friction | 459-480 | Qualitative |
| Performance rules | 482-528 | Only animate `transform` and `opacity` (486); CSS variable updates on parent cause child recalc (490-498); Motion `x/y` caveat (500-512, outdated, see B1.6); CSS beats JS under load (514-516); WAAPI example `duration: 1000, fill: 'forwards', easing: 'cubic-bezier(0.77, 0, 0.175, 1)'` (522-527) |
| Accessibility | 530-560 | Reduced motion = fewer and gentler, not zero (534); `animation: fade 0.2s ease` (539); `useReducedMotion()` (546); `@media (hover: hover) and (pointer: fine)` gate for hover (553) |
| Sonner principles | 562-576 | Six principles: DX, good defaults over options, naming, invisible edge cases, transitions not keyframes, great docs site |
| Cohesion | 578-582 | Sonner uses slower `ease` not `ease-out`; "A playful component can be bouncier. A professional dashboard should be crisp and fast." |
| Opacity + height, next-day review | 584-590 | "There is no formula"; review animations next day, slow motion or frame by frame |
| Asymmetric timing | 592-606 | Press 2s linear (deliberate), release 200ms ease-out; "slow where the user is deciding, fast where the system is responding" (594) |
| Stagger | 608-640 | `translateY(8px)`, `fadeIn 300ms ease-out forwards`; delays 0/50/100/150ms (620-627); "Keep stagger delays short (30-80ms between items)" (640) |
| Debugging | 642-661 | Slow motion 2-5x duration (646); DevTools Animations panel; real device testing over USB |
| Review checklist | 663-679 | 11-row Issue / Fix table; restates `transition: all`, `scale(0)`, `ease-in`, popover origin, keyboard animation, >300ms, hover media query, keyframes, Framer x/y, exit faster than enter, stagger |

Not present anywhere in the file: border radius values, shadow values, letter-spacing/tracking, font sizes, opacity tokens beyond 0.7 and 0, color values. Searching for those in this skill returns nothing.

## B4. Workflows and checklists it prescribes

- Animation Decision Framework, 4 ordered questions (frequency, purpose, easing, speed), lines 62-135. This is the main reusable workflow.
- Mandatory review output: Before/After/Why table (38-60). Any landing-page review that calls this skill will produce that format.
- Review Checklist table (663-679).
- Debugging routine: slow motion, frame by frame, real device (642-661).
- Review the next day (588-590).
- Bare invocation: canned greeting only (10-14).

## B5. Problems solved, and what it does NOT address

Solves: choosing whether/how/how-fast to animate, easing curves with punch, press and popover and tooltip polish, interruptible UI transitions, clip-path reveals, drag-dismiss thresholds, animation performance and accessibility, stagger.

Does NOT address for landing pages:
- Art direction, palette, typography choice and scale (no tracking or sizes at all).
- Imagery, video, 3D assets beyond a CSS orbit snippet.
- Page narrative, section order and architecture.
- Hero composition and hierarchy.
- Conversion copy, CTAs, proof, forms.
- Scroll choreography beyond one `clip-path` reveal with `useInView` (438). No scroll-linked timeline, pinning, parallax, marquee recipes.
- Radii, shadows, spacing scale, color tokens.
- Page-load sequencing beyond stagger (and the plugin points to `emil:choreograph` for that, not read here).
- Responsive and i18n behavior.

## B6. Landing-page relevance

Reference by path and range (use the plugin copy):
- Easing curves: lines 110-119. Directly usable page-wide tokens.
- Duration table with "Marketing/explanatory: Can be longer": lines 125-135.
- Frequency gate, rare/first-time lets delight in: lines 66-79. This is the justification for richer landing-page motion.
- CTA press, scale-from-0.95, `transition: all` ban: lines 199-232, 663-679.
- clip-path scroll reveal and tabs trick: lines 398-442.
- Stagger: lines 608-640 (and plugin's choreograph pointer).
- Reduced motion and hover gating: lines 530-560.
- Performance: lines 482-528 (use plugin version for the Motion caveat).
- Slow-motion review: lines 642-661.

Invoke as a skill: `emil:emil-design-eng` for animation/polish review of landing sections, with a concrete question. Output will be a Before/After/Why table.

Irrelevant: Sonner principles on naming and docs site (562-576) except "good defaults", drag dismissal (446-480) unless carousel, tooltip skip-delay (252-272) unless the page has toolbars, keyboard-shortcut rules.

## B7. Conflicts with landing-page needs and suggested precedence

| Conflict | Where | Suggested precedence |
| --- | --- | --- |
| "UI animations should stay under 300ms" vs hero entrances and scroll reveals that need 400-800ms | 135 (plugin exceptions for modals, drawers, sheets and toasts only) | Landing-page skill sets its own timing for rare, one-time, first-view motion, citing line 75 ("Rare/first-time ... Can add delight") and line 133 ("Marketing/explanatory: Can be longer"). Keep under-300ms for interactive controls (buttons, nav, hover). |
| "Never animate when it is just 'it looks cool' and the user sees it often" | 93 | A landing page is seen once per visitor; frequency gate is satisfied. Purpose test still applies: each motion needs a reason (explanation, hierarchy). |
| "Elements all appear at once -> stagger 30-80ms" vs page-level choreography | 640, 679 | Stagger within a group is fine; whole-page entrance orchestration should use `emil:choreograph` or the landing skill, not this rule. |
| "Never use ease-in" | 121 | Fine for entrances. Scroll-linked or scrubbed motion is linear by nature (line 105 allows linear for constant motion). |
| Tight blur limit "under 20px" | 322 | Compatible with Apple 20px material blur only at the limit. Landing-page performance budget decides. |
| User-level "enter 2s, exit 200ms" example | 678 | Plugin corrects to 250ms. Ignore the user-level number. |
| Outdated Motion `x/y` advice | 500-512 | Use plugin text (motion 14.2+). |
| Required Before/After/Why table format | 38-60 | Applies only when reviewing code. The landing-page skill should say whether it wants this output or its own. |

---

# PART C. Combined: overlaps and contradictions

## C1. Overlaps (both teach the same thing)

- Press feedback `scale(0.97)` on `:active`: apple 36-42, emil 199-213.
- Interruptibility and springs for gestures: apple 61-71, 73-106; emil 147-195.
- Origin-aware popovers / anchor to trigger: apple 146; emil 234-250.
- Rubber-banding / boundary friction: apple 153-162; emil 459-480.
- Pointer capture: apple 50; emil 463-465.
- Only animate `transform` and `opacity`: apple 177; emil 484-486.
- Reduced motion = gentler, not zero, keep opacity: apple 207-215; emil 530-543.
- Slow-motion review and process: apple 271; emil 588-590, 642-661.
- Spatial consistency of enter/exit: apple 141-147; emil 87.
- Apple-style `duration + bounce` spring API is recommended by emil (179-182) and mapped by apple (96-106).

## C2. Contradictions and tensions

| Topic | apple-design | emil-design-eng | Resolution |
| --- | --- | --- | --- |
| CSS transitions for interruptible UI | Avoid CSS transitions and keyframes for anything gesture-driven (69) | "Use CSS transitions over keyframes for interruptible UI" (274-293) | Compatible by scope: Apple is about continuous gestures, Emil is about discrete rapid toggles. For landing pages use CSS transitions for hover/toggle, springs for drags. |
| Spring bounce | Default damping 1.0 (no bounce); bounce 0.2 only after momentum (84-86, 105) | Example `bounce: 0.2`, `duration: 0.5` as "Apple's approach" (182); "Avoid bounce in most UI contexts" (191) | Agree on direction; Emil's example default is bouncier than Apple's. Use `bounce: 0` by default. |
| Spring duration | `duration: 0.4` (102, 105); response 0.3-0.4 (94, 277) | `duration: 0.5` (182) | Minor. Pick 0.4 for controls. |
| Press timing | `100ms ease-out` (40) | `160ms ease-out` (205); range 100-160ms (129) | Both within range; 100-160ms. |
| Duration cap | No duration cap; springs have no fixed duration | Under 300ms, with exceptions (135) | Different models (springs vs timed); no real conflict. |
| Reversible/exit easing | Mirror the easing on reversible transitions (user-level 147 only); exit along enter path | Exit faster than enter (678); ease-out for both enter and exit (97-98) | Path symmetry (Apple) and timing asymmetry (Emil) are orthogonal. Use both. |
| Blur | Material blur `blur(20px) saturate(180%)` (193); animate blur and scale on enter/exit (189) | Blur only to mask crossfades, `2px`, "under 20px", Safari cost (297-322) | Different uses. 20px sits at Emil's limit; test on Safari. |
| Delight | "not confetti tacked on top" (258); restraint | "Rare/first-time ... Can add delight"; "Beauty is leverage" (36, 75) | Both gate delight by context. For landing pages the first-time rule permits more. |
| Hover | No hover guidance | Gate with `@media (hover: hover) and (pointer: fine)` (553) | Use Emil. |
| `will-change` | User-level: hint where imminent (177). Plugin: only after measuring | Not mentioned | Use plugin (measure first). |
| Internal errors fixed only in plugin | A: `damping: 1.0` for Motion (96), velocity-sign row (284) | E: `useSpring(mouseX*0.1)` (169), Motion x/y not accelerated (502), "enter 2s" (678) | Prefer plugin copies for everything. |

## C3. Integration matrix

| Concept | apple-design | emil-design-eng | Gap for landing pages |
| --- | --- | --- | --- |
| Press / CTA feedback | `scale(0.97)`, 100ms ease-out (36-42) | `scale(0.97)`, 160ms, range 0.95-0.98 (199-213) | None for the press itself. No CTA hover, focus ring, loading or success state values. |
| Easing curves | Mirrored cubic-bezier mentioned, no values | `0.23,1,0.32,1`, `0.77,0,0.175,1`, `0.32,0.72,0,1` (110-119) | Usable. Missing scroll-linked easing and long hero-entrance curves. |
| Durations | Springs: response 0.3-0.4 (90-94) | 100-500ms table, marketing "longer" (125-135) | "Longer" has no number. Landing skill must set hero, section reveal and loop durations. |
| Springs | damping/response and bounce values (73-106) | `duration 0.5, bounce 0.2`; `stiffness 100, damping 10` (179-191) | No spring values for scroll-triggered or parallax motion. |
| Scroll-triggered reveal | None | One `clip-path` + `useInView` example (436-438); stagger (608-640) | Gap: scroll choreography, pinning, parallax, scrub, section transitions, hero load sequence. |
| Stagger / choreography | None | 30-80ms, `translateY(8px)`, 300ms (608-640); plugin points to `emil:choreograph` | Page-level choreography not covered in either file. |
| Typography | tracking `-0.02em` large, ~0 body; leading 1.05 display / 1.5 body; `clamp(2rem, 5vw, 4rem)`; optical sizing (226-245) | None | Gap: type scale, font pairing, weights, brand display faces, measure (line length), heading hierarchy values. |
| Materials / glass nav | `blur(20px) saturate(180%)`, `rgba(255,255,255,0.6)`, bright top border, scroll-edge gradient (179-197) | blur 2px for crossfades only (295-322) | Gap: dark-mode material values, shadow values, noise/grain, gradients. |
| Radii, shadows, spacing, color | Only "bigger surface = deeper shadow" qualitatively (185) | None | Full gap. Neither gives numbers. |
| Reduced motion | motion + transparency + contrast triple (207-224) | motion + hover gating (530-560) | Combine both. Gap: how to degrade scroll-driven and autoplay video. |
| Performance | transform/opacity, rAF (171-177) | transform/opacity, CSS vars, WAAPI, Motion 14.2 caveat (482-528, plugin) | Gap: image/video loading, LCP, CLS, font loading, page weight. |
| Gestures / drag | Full model: handoff, projection, rubber band, hysteresis (44-170) | Dismiss velocity `> 0.11`, friction, multi-touch (446-480) | Only matters for carousels or sheets. |
| Design principles | Eight principles, wayfinding, grouping (247-265) | Taste, unseen details, beauty as leverage (18-36) | Principles, not a method for page design. |
| Review workflow | Slow-motion review (271) | Before/After/Why table, checklist, debugging (38-60, 642-679) | Neither reviews layout, copy, hierarchy, or conversion. |
| Art direction, imagery, narrative, hero, sections, copy | Not covered | Not covered | Full gap. This is what the new landing-page skill must own. |

## C4. Suggested precedence for the landing-page skill

1. Landing-page skill owns: art direction, imagery, narrative, section architecture, hero composition, copy, and timing for one-time marketing motion.
2. Where it specifies a value, it overrides both skills.
3. Interaction-level feel (CTA press, nav glass, carousel drags, interruptibility, reduced-motion, hover gating, performance rules): defer to `emil:apple-design` and `emil:emil-design-eng` plugin copies.
4. On direct conflict between the two: Apple for gesture and physics, Emil for CSS-level polish and performance.
5. Always reference the plugin copies (`emil:` prefix), not the user-level ones, because of the corrections in A1 and B1.

## C5. NOT CHECKED

- The sibling skills `emil:choreograph`, `emil:animation-performance`, `emil:animate`, `emil:animation-vocabulary`, `emil:gestures`, and others in the `emil:` namespace were not read. They may fill some gaps listed above (stagger, page entrance, performance).
- No claims in either skill were verified against external sources (Apple WWDC talks, Motion docs, browser behavior).
- Line numbers for plugin copies are given only where stated; plugin line numbers differ from user-level by up to 5 lines after line 135.
