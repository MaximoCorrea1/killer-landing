# IMPLEMENTATION PLAN — <product> — v<n>

## Stack and reuse
- Framework / styling / existing components and tokens to reuse (paths):
- New dependencies (each must name the capability no existing tool provides, its size, and the smaller alternative rejected):

## Tokens
Colour · type scale (clamp formulas) · space scale · radii · borders · shadows · motion (durations, easings, springs) · z-layers — as CSS custom properties or the project's token system.

## Sections → components
| Section | Component(s) | Content source | Asset(s) | Motion | Desktop → mobile transformation |
|---|---|---|---|---|---|

## Assets
| Asset | Method / source | Licence + attribution | Format, dimensions, weight budget | Loading (eager/lazy/priority) | Fallback |
|---|---|---|---|---|---|

## Motion
The moments, the technique per moment (CSS / IO / WAAPI / library), reduced-motion behaviour, and the no-JS state (content visible).

## Accessibility and performance budget
Contrast targets incl. text over imagery · focus style · landmarks/headings · initial-load weight target · hero LCP element and how it loads · fonts (files, preload, fallback metrics).

## QA plan
- `python <skill dir>/scripts/capture.py <entry> <qa dir>/self-<n> --viewports desktop,tablet,mobile`
- `... --reduced-motion --viewports desktop,mobile`
- Pass conditions: report FLAGS none (or justified), every image inspected, self-critique done.

## Known limitations (stated now, not discovered later)
