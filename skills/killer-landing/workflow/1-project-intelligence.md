# Stage 1 — Project intelligence

Before any design decision, know the project, the product and the environment. Output: §1 "Product truth" of DESIGN-DIRECTION.md, plus a mode decision.

## 1. Pick the mode

| Mode | Trigger | What changes |
|---|---|---|
| BUILD | No landing page exists, or the user wants a new one | Full workflow |
| REFINE | A page exists and the user wants it better, not replaced | Stage 1 includes a baseline review of the current page (capture + rubric); the direction **elevates the existing identity**; changes are targeted at the weakest dimensions; re-review compares against the baseline review |
| REVIEW | The user wants an audit only | You did not build it, so you may act as the reviewer: follow review/reviewer-brief.md procedure directly and return the report |

A strong existing identity (consistent logo, palette, type, voice that users recognise) is preserved even in BUILD mode unless the user asks for a rebrand. Replacing it silently is a CRITICAL review finding.

## 2. Inspect the repository (read, don't guess)

| Look for | Where | Why |
|---|---|---|
| Framework, router, rendering | package.json, next.config/astro.config/vite.config, app/ or pages/ | where the page lives, how images/fonts are optimized |
| Styling system | tailwind.config / CSS variables / CSS modules / styled-components / theme files | build on existing tokens instead of inventing parallel ones |
| Components | components/, ui/, shadcn `components.json`, design-system package | reuse buttons, inputs, nav, footer |
| Design docs | DESIGN.md, BRAND.md, brand/, docs/ | existing decisions are constraints |
| Fonts | next/font calls, @font-face, font files, licences | keep licensed faces; never ship an unlicensed font |
| Assets | public/, assets/, screenshots, logos, product images, videos, 3D files | real product imagery beats any approximation |
| Motion / 3D / icons | motion, framer-motion, gsap, lenis, three, @react-three/fiber, @rive-app, lottie, lucide | use what is installed before adding anything |
| Existing pages | the current homepage/landing | REFINE baseline; voice; proof already published |

Record what exists; every later dependency or token decision cites it.

## 3. Understand the product

Fill DESIGN-DIRECTION.md §1 from the brief, README, docs and existing copy:
- what it is in one sentence a stranger understands;
- who it is for, their situation, what they fear or want;
- the one conversion and its fallback;
- the proof that actually exists (never invent customers, logos, numbers, awards or testimonials for a real product; placeholders must be labelled as placeholders);
- constraints (stack, brand, deadline, performance, legal, accessibility level).

If what-it-is, who-for or the conversion is unknown and cannot be read from the project, ask the user once, in one batch of short questions, proposing your best assumption for each so they can just confirm.

## 4. Inventory capabilities (state them; never fake them)

| Capability | Check | If missing |
|---|---|---|
| Browser capture | `python <skill dir>/scripts/capture.py --help` (needs Python 3.9+, `websockets`, a Chromium browser); else a Playwright/Chrome MCP, gstack `browse`, or `chrome --headless --screenshot` | Say "visual browser QA not available"; do the strongest static validation; never claim visual verification |
| Image generation | an image tool or API actually configured in this session | No generated imagery; plan assets with killer-visuals (real product UI, licensed photography, SVG, CSS/WebGL) |
| Network | can fetch fonts/CDN/licensed photos | self-host fonts/assets or choose system-available options |
| Real product assets | screenshots, photos, 3D files in the repo or from the user | ask for them before approximating; an approximation must be disclosed |

## 5. Output of this stage
- Mode, stack summary, reusable components/tokens list, existing identity verdict (strong / weak / none).
- DESIGN-DIRECTION.md §1 filled.
- Capability table with what is missing.
