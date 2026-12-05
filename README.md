# killer-landing

**Three Claude Code skills that make Claude build landing pages that look art-directed, not generated.**

![Four landing pages built with killer-landing for four fictional products](assets/showcase.jpg)

<sub>Four benchmark pages. Each was built by Claude with these skills and approved by an independent reviewer. All four products are fictional.</sub>

## The problem

Ask an AI for a landing page and you get the same page every time:
- a display serif on warm cream;
- a small uppercase label above every heading;
- a three-card feature grid and a numbered "how it works";
- a dark FAQ band at the end.

We tested it. Two opposite briefs, an AI analytics tool and a playful plant-care app, came back with the same typeface, the same background and the same section pattern.

killer-landing replaces that default with what a creative director does:
1. Pick a direction on purpose.
2. Build it.
3. Look at the result.
4. Let someone else judge it.

## Before / after

Same brief, same model. **Left: Claude without the skill. Right: killer-landing's first attempt, before any review.** A blind judge, who didn't know which page was which, preferred the right-hand page for both briefs.

![Fernly, a plant-care app: without the skill (left) and with it (right)](assets/before-after-fernly.jpg)

![Alder, an AI revenue analyst: without the skill (left) and with it (right)](assets/before-after-alder.jpg)

## What's inside

| Skill | Role |
|---|---|
| **killer-landing** | The creative director. Picks the direction, plans and builds the page, screenshots it, critiques it, and sends it to an independent reviewer until it passes. |
| **killer-visuals** | Hero visuals, product mockups, illustration systems, mascots, 3D objects, textures. Decides what must be real, what can be built in code and what must be disclosed as missing, with licences and provenance. |
| **killer-motion** | Entrance choreography, scroll reveals, pinned scrollytelling, hover and press states, reduced motion. Motion that serves the page and never hides content. |

## How it works

1. **Understand the project:** the product, the audience, the one action, the real facts.
2. **Choose a direction:** pick one of 13 visual archetypes by elimination, sketch three concepts, and keep one *signature*, an idea taken from the product itself.
3. **Plan the assets:** real, sourced, built in code, or disclosed as missing. Never faked.
4. **Plan the build:** sections, design tokens, dependencies, budgets.
5. **Build:** section by section, with motion from killer-motion.
6. **Look at it:** a bundled capture tool drives headless Chrome or Edge. It takes desktop, tablet and mobile screenshots, runs with reduced motion and with JavaScript off, and checks contrast, focus rings, tap targets, overflow, console errors and broken links.
7. **Self-critique:** 16 creative-director questions, plus 7 measured checks.
8. **Independent review:** a separate reviewer scores 13 dimensions against a rubric. Rejected work gets fixed and re-reviewed, not explained away.
9. **Record:** what was learned feeds the next run.

## Built from evidence

- **33 reference screenshots** (28 distinct designs), analysed into 891 analyst observations and 126 specialist observations.
- **192 rules**, each with when to apply it, why, how to implement and validate it, its evidence and a confidence grade.
  - 63 are hard gates (accessibility, honesty, function); none of them prescribes a look.
- **13 archetypes**, from Quiet Product Stage to Playful World to Technical Blueprint.
- **A precedence order for conflicts:** law and honesty > accessibility and function > your brand > the chosen direction > archetype defaults.

The reference screenshots are not included, because they are other people's work. The written analysis is.

## Benchmarks

| Brief (fictional) | Direction the skill chose | First review | Final verdict |
|---|---|---|---|
| **Alder**, AI revenue analyst | Swiss grid; every number carries a citation mark | Rejected | Approved with documented limitations |
| **Kiln**, CI test runner | Warm-black blueprint; a 200-cell "furnace" of test machines | Rejected | Approved with documented limitations |
| **Fernly**, plant-care app | Playful world; an apartment cutaway with the light reading per room | Rejected | Approved |
| **Aurel**, titanium smart ring | Night object stage; a Blender-rendered ring you can turn | Rejected | Approved with documented limitations |

- **First attempts:** the independent reviewer rejected every one, for accessibility and function defects and for design promises the build hadn't kept. Every page passed after one or two rounds of fixes.
- **Blind comparison** against Claude without the skill: the skill won 2 of 2.
- **Range:** four briefs produced four genuinely different pages.

**Honest caveats:**
- Four briefs is a small sample.
- The builder, the reviewer and the blind judge were all Claude models.
- The judge saw screenshots only.

Full write-up: [docs/benchmarks.md](docs/benchmarks.md).

## Install

**As a Claude Code plugin:**

```
/plugin marketplace add MaximoCorrea1/killer-landing
/plugin install killer-landing@killer-landing
```

**Or copy the skills into your skills folder:**

```bash
git clone https://github.com/MaximoCorrea1/killer-landing
cp -r killer-landing/skills/* ~/.claude/skills/
```

**For the screenshot and QA tool** (recommended), you need Python 3, Chrome or Edge, and:

```bash
pip install websockets pillow
```

## Use

Ask for what you want; the skills trigger on their own. You can also call one by name: `/killer-landing`. Installed as a plugin, the name is prefixed: `/killer-landing:killer-landing`.

| You want to… | Use |
|---|---|
| Build a new landing page, homepage, product or launch page | **killer-landing** |
| Make an existing page look premium without a redesign, keeping your brand | **killer-landing** (refine mode) |
| Get an honest creative-director critique and score of any page | **killer-landing** (review mode) |
| Decide on or build one visual: a hero image, mockup, illustration, mascot or 3D object; or check licences | **killer-visuals** |
| Add, tune or fix animation, or fix motion that feels cheap or hides content | **killer-motion** |

Example: *"Build a landing page for Acme, an AI note-taker for lawyers. Goal: book a demo. Facts: SOC 2, used by 40 firms, saves 6 hours a week."*

**Give it your real facts:** numbers, customers, quotes, prices. It won't invent them. Anything missing is labelled as a sample and reported back to you.

**What you get:**
- the page;
- `docs/landing/` with the design direction, the plan, the self-critique, a completion report and every review;
- `.landing-qa/` with screenshots at every viewport.

**Not for:** app dashboards or product UI, copy-only edits, or SEO.

## Limitations

- **No image generation:** visuals are made in code, SVG or (if you have it) Blender. Any gap is disclosed with a fidelity grade.
- **Chromium only:** the capture tool doesn't test real-world performance, Safari or Firefox, screen readers or zoom.
- **Long runs:** a full page builds, screenshots itself, critiques itself and goes through review.

## License

[MIT](LICENSE)
