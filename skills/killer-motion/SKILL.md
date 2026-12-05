---
name: killer-motion
description: Use when adding, tuning or reviewing animation on a landing page or marketing site — entrance choreography, scroll reveals, parallax, sticky or pinned scrollytelling, marquees, hover and press states, smooth scrolling, Rive/Lottie embeds or 3D interaction — or when motion feels janky, excessive, slow or cheap, or hides content without JavaScript or under reduced motion.
---

# Killer Motion

Motion and interaction specialist of the killer-landing suite. Motion explains, guides or delights at chosen moments; everything else stays still and crisp.

**Core principle:** motion is an enhancement layer. Content is visible without JavaScript and with `prefers-reduced-motion: reduce`; animation never gates reading or clicking.

## Before anything
1. Read the project's DESIGN-DIRECTION.md: its motion philosophy and the ≤ 3 signature moments are the brief. This skill may propose moments; it never adds a new motion language on its own.
2. No direction doc and the motion change is page-wide → invoke **killer-landing** first. A local fix (a janky hover, a missing reduced-motion branch) may proceed directly.

## Procedure
1. **Choose the moments.** System-level micro-interactions (hover, press, focus, disclosure) everywhere; signature motion only where it explains the product or marks the brand (hero entrance, one scroll story, one interactive demo).
2. **Use the tokens** in motion-system.md: durations, easings and springs measured on the reference sites and reconciled with the apple-design / emil-design-eng guidance.
3. **Pick the smallest technique** (motion-system.md decision table): CSS transitions/keyframes + IntersectionObserver → WAAPI → Motion (motion.dev) → GSAP + ScrollTrigger (+ Lenis) for pinned scrollytelling → Rive/Lottie for illustrative animation → three.js for 3D interaction. Reuse what the project already ships.
4. **Build with progressive enhancement** (recipes.md): reveal states are hidden only after JS has run and only when motion is allowed; reduced motion removes travel and parallax but keeps state changes and meaning.
5. **Keep it on the compositor:** transform and opacity; `will-change` only while animating; no layout-property animation on scroll.
6. **Verify** with verification.md: capture frames (entrance and scroll strips), a reduced-motion capture and a no-JS capture. Frames prove that motion happened, not that it feels right — say which you verified.

## Related skills
For component-level interaction polish and easing theory, invoke **emil:emil-design-eng** or **emil:apple-design** (use the plugin copies; the user-level copies are older). For GSAP API details, the **gsap-skills** family. This skill's evidence-based values win where they disagree for marketing pages (see motion-system.md, "Conflicts resolved").

## Rules
rules.md — prefixes MOTION and INTERACT. Indexed with the suite in killer-landing/rules/INDEX.md.

## Red flags — stop

| Thought | Reality |
|---|---|
| "Fade everything in on scroll" | Uniform motion is noise. Choose moments; let most content simply be there. |
| "Hide sections until they scroll into view" | Without JS, in some crawlers, capture tools and printers they never appear. Visible by default. |
| "Slower feels more premium" | Perceived speed is what matters: entrances should read as done in ~250–400 ms even when the curve tails longer. |
| "Add GSAP and Lenis for smoothness" | Only for pinned/scrubbed storytelling that CSS cannot do; smooth-scroll hijacking needs a reason. |
| "Reduced motion = turn everything off" | Remove travel, parallax and loops; keep fades, state changes and feedback. |
| "The frames show it moves, so it's verified" | Frames verify occurrence, not feel or timing quality. |
