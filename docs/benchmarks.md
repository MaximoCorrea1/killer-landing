# Benchmarks

How the suite was tested, what happened, and what the tests do not prove.

## Method

- **Five briefs.** Each is a fictional product:
  - an AI SaaS (Alder);
  - a developer tool (Kiln);
  - a consumer app (Fernly);
  - a minimal editorial product (Margin);
  - a hardware object (Aurel).

  Four were built with the suite. Margin was only simulated on paper.
- **Builders.** A Claude subagent loaded the skills and built each page.
- **Reviewers.** A separate, read-only Claude reviewer judged each page and never built anything. It used the suite's rubric: 13 dimensions scored 0–5, of which six starred dimensions must reach 4. A page also fails on any open high-severity finding or any failed hard rule.
- **Correction loop.** A rejected page went back to its builder with the review. The builder fixed it and recaptured it, and the reviewer re-checked every finding plus any regressions.
- **Baselines.** Alder and Fernly were also built by Claude *without* the skill. A third Claude agent compared the two versions blind: screenshots only, labelled X and Y at random.

## Results

| Brief | Direction the skill chose | Review 1 | Correction rounds | Final verdict |
|---|---|---|---|---|
| Alder | Swiss / typographic grid; a dotted citation mark with its query in the margin, used from the headline to the footer | Rejected: hero and assets scored 3; the grid break sat off-axis | 1 | Approved with documented limitations |
| Kiln | Technical blueprint on warm black; a 200-cell "furnace" of test VMs; proof bars drawn to scale | Rejected: the hero animation looped forever with no pause control | 2 | Approved with documented limitations |
| Fernly | Playful world; a four-room apartment cutaway with a light reading per room; a sprout mascot with four moods | Rejected: a duplicate id broke the nav links; three same-layout sections in a row | 1 | Approved |
| Aurel | Object stage at night; a Blender-lit titanium ring you scroll or drag to turn | Rejected: the gold and graphite finishes didn't read as those metals | 2 | Approved with documented limitations |

The reviews covered 10 rounds and raised 51 findings. Every first attempt was rejected and every page was approved after the loop. The limitations accepted at approval were things this setup cannot test or supply: field performance, non-Chromium browsers, a procedural ring render in place of product photography, and a placeholder checkout. One limitation is debatable: Aurel's lighting differs between finish sets. It is disclosed, but a re-render could fix it.

### What independent review caught that the builders' own QA missed

- a promise in the design direction that the build didn't keep (a hero meant to bleed off the page, a headline size, a replay speed);
- animation running longer than 5 seconds with no pause control;
- three sections in a row with the same layout;
- an asset variant graded more generously than it looked;
- content hidden when JavaScript is off;
- no call to action in the mobile header;
- QA results reported from a run older than the last edit;
- a duplicate id that silently broke navigation links.

Each of these is now a required measured check in the self-critique (v1.1.0), or an automatic flag in the capture tool.

## Blind comparison (first attempts, before any review)

| Brief | Winner | Margin | Mean score, baseline → skill |
|---|---|---|---|
| Alder | skill | modest | 3.4 → 3.9 |
| Fernly | skill | clear | 3.0 → 4.0 |

- The baseline won one dimension: colour, on Alder.
- The judge described the baselines as "a polished fintech template" and "a pastel wellness app template".
- The baseline Fernly page invented named customer reviews and presented them as real.

## What Claude does without the skill

Across two opposite briefs, the unguided builds produced:
- the same display serif (Fraunces) on the same warm cream;
- the same section anatomy (small uppercase label → serif heading → body) in every section;
- a 01/02/03 three-card grid and numbered steps;
- decorative circles with no meaning;
- logo rows set as plain words.

One of them shipped a horizontal overflow that its own QA missed.

## Range

The four briefs produced four different fields, type systems, hero ideas and asset strategies:
- light and cool;
- warm black;
- saturated yellow;
- near-black turning to dawn.

Each hero was built from its own product's mechanism or object. See `assets/showcase.jpg`.

## What this does not prove

- **Small sample:** four built briefs, two baselines, two blind pairs.
- **One model family:** the builder, reviewer and judge were all Claude models. There was no human panel.
- **Screenshots only:** the blind judge saw stills. Position bias was not controlled, because the skill's page happened to be second in both pairs.
- **Untested refinements:** v1.1.0's measured checks and its "fix first" review verdict came out of these runs and have not been re-benchmarked yet.
- **Chromium only:** real-world performance, Safari and Firefox, real devices, screen readers and 200 % zoom were not tested.
