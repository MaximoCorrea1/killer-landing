# QA and review rules

Scope: builder-side verification (QA-001 to QA-007: capture every state with `scripts/capture.py`, look at every image, clear or explain every FLAG, never claim the unverified) and reviewer-side procedure (REVIEW-001 to REVIEW-008: independent fresh-context review, rule matrix, scores, correction loop, escalation, limitations, exception rulings). They encode `workflow/6-visual-qa.md`, `review/reviewer-brief.md`, `review/rubric.md` and `review/correction-loop.md`; QA-003 is the former IMPL-007, moved here. The corpus behind the evidence is a curated, survivorship-biased sample of premium English software pages; counts describe that sample, not the web. Evidence citations of the form `study §n`, `OBS-...` and `T1..T9` resolve to `references-db/research/<domain>.md` (typography, layout, color-surfaces, content, engineering, hero, motion, assets).

### QA-001 · Capture every viewport, the reduced-motion state and the no-JS state before judging anything
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Run `scripts/capture.py` once per viewport (desktop 1440x900, laptop 1280x720, tablet 834x1194, mobile 390x844@2x), each in its own run so transfer figures are not contaminated by the shared cache; run `--reduced-motion` for desktop and mobile and `--no-js` for desktop; add `--dark` and `--forced-colors` runs when the page ships `prefers-color-scheme: dark` or `forced-colors` rules (COLOR-012, COLOR-013). Never judge, or claim anything, from one viewport.
- **When to apply:** Stage 6, after every fix round, and by the reviewer for its own captures (REVIEW-003).
- **Why:** The unguided baseline shipped a desktop overflow (scrollWidth 1469 at 1440) while its own QA checked mobile only (R11). Reduced-motion and no-JS runs are the only way to see content that a reveal, pin or script hides (MOTION-001); frames prove that motion happened, not how it feels. The capture forces `prefers-reduced-motion: no-preference` unless told otherwise, so default runs show entrances.
- **Implementation:** `python scripts/capture.py <entry> .landing-qa/self-1-d --viewports desktop` (repeat for laptop, tablet, mobile); `... --viewports desktop,mobile --reduced-motion` (keep the default frames: QA-004 compares the first and last frame of `-motion.jpg`); `... --viewports desktop --no-js --frames ""`. Keep `.landing-qa/` in .gitignore. A local file is served over HTTP by the tool.
- **Constraints:** If the tool cannot run (no browser, no `websockets`), QA-005 applies: say so, do the static checks, claim no visual verification. Add the 1280x720 pass whenever the fold matters.
- **Anti-pattern:** Capturing mobile only; reading `report.md` and skipping the images; reading transfer from a run with two viewports.
- **Validation:** The QA directory holds a `report.json` and `report.md` per run; the reduced-motion run header reads `Reduced motion emulated: True`, the no-JS run header reads `JavaScript disabled: True` (and the footer says "JavaScript was DISABLED"); the completion report lists the run folders. A missing run is NOT VERIFIED for that state.
- **Evidence:** workflow/6-visual-qa.md section 1 · RED R11 · OBS-TOOL-EN-1 (shared-cache contamination) · scripts/capture.py usage
- **Confidence:** VERIFIED
- **Relations:** supports QA-002, QA-003, QA-004, RESP-006, PERF-001, MOTION-001, COLOR-012, COLOR-013 · related REVIEW-003

### QA-002 · Look at every capture image region by region and write down what you saw
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Open every `-fold`, `-full`, `-motion` and `-scroll-motion` image that each run produced (the `--no-js` run writes only `-fold` and `-full`). Cut each full-page image into viewport-height slices and inspect each slice at 100 %; apply the checks of workflow 6 section 3 (alignment, typography, overflow and clipping, spacing rhythm, imagery, section transitions, buttons and nav, responsive, motion frames, no-JS blanks, consistency) and record per slice the defects found or "none seen".
- **When to apply:** Stage 6 after each recapture; again in the reviewer's pass.
- **Why:** A downscaled full page hides everything that matters; compile and FLAGS-clean prove nothing about how the page looks (SKILL.md non-negotiable 4). The reviewer finds what the builder did not look at.
- **Implementation:**
  ```python
  from PIL import Image
  im = Image.open("desktop-full.jpg"); step = 900          # use the viewport height in image pixels (the 390 px capture is @2x)
  for n, y in enumerate(range(0, im.height, step)):
      im.crop((0, y, im.width, min(y + step, im.height))).save(f"slice-{n:02d}.png")
  ```
- **Constraints:** Pinned or sticky sections do not appear correctly in `-full`; use `-scroll-motion` for them (QA-004).
- **Anti-pattern:** "Looks fine" after glancing at a 1600 px wide thumbnail of a 16,000 px page.
- **Validation:** The QA notes list each image and slice with one finding or "none seen"; slice count is at least `ceil(pageHeight / 900)` per desktop run; a reviewer spot-check of three slices that finds a defect the notes call "none seen" is a finding.
- **Evidence:** workflow/6-visual-qa.md section 3 · SKILL.md non-negotiable 4 and red-flags table
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-001 · supports QA-005, REVIEW-003

### QA-003 · No "done" while a FLAG stands: fix it or write down its cause
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** After each build and each correction round, read `report.md` and `report.json` for every run. Completion may be claimed only when the `FLAGS:` line of every viewport reads `none`, or each remaining flag is fixed or written down with its cause (for example a named third-party error). Copy the FLAGS lines, the transfer line, the fonts line and the lab-vitals line into the completion report. Treat horizontal overflow, console errors, failed requests, broken images, failed fonts, `h1Count` other than 1, heading-level skips, `landmarks` with `main` other than 1 or no footer, dead links, unlabeled buttons, images missing alt, `smallTargetCount` above 0, `lazyAboveFold` above 0, `heroImage.fetchpriority` other than `high`, `imgsWithoutDimensions` above 0, autoplay `videos[]` without `muted` and `playsinline`, contrast failures and lab CLS above 0.1 as defects, not style choices.
- **When to apply:** Before saying a page is finished, and after any fix.
- **Why:** The baseline's report printed `FLAGS: horizontal overflow (scrollWidth 1469)` and its notes still said the page was checked (R11). The tool exits 0 even when checks fail, so the gate must be a procedure. Only 1 of 5 funded reference sites passed its own FLAGS on both viewports, so "looks professional" does not imply clean.
- **Implementation:** `grep -E "^## |FLAGS|initial-load|fonts loaded|lab vitals" .landing-qa/*/report.md`. Mandatory `report.json` fields: `horizontalOverflow, errors, brokenImages, fontsFailed, h1Count, headingSkips, imagesMissingAlt, unlabeledButtons, deadLinks, landmarks, heroImage.fetchpriority, lazyAboveFold, imgsWithoutDimensions, videos, smallTargetCount, contrast[].fail, focus_pass, transfer_initial_load, vitals_lab_unthrottled`.
- **Constraints:** `contrast[].worst` is the worst decile of the rendered background where text sits over imagery (a heuristic: verify each flag in the image). A clean FLAGS line does not prove contrast outside the sampled elements, focus-ring contrast, tap-target comfort, image attributes beyond those listed, or LCP on a throttled phone (QA-006). Repeat until clean; if the same flag survives three rounds, escalate (REVIEW-005); there is no fixed cap on rounds.
- **Anti-pattern:** Checking only the mobile screenshot; "checked in headless Edge" with no FLAGS line quoted.
- **Validation:** The completion report quotes the FLAGS line of each run verbatim; re-running the same command on the same artefact returns the same lines (a reviewer can do it); every non-`none` line has a cause beside it.
- **Evidence:** RED R11 · workflow/6-visual-qa.md section 2 · scripts/capture.py (exit code 0 on failed checks) · OBS-TOOL-EN-1 to 3 · IMPL-007 (moved here)
- **Confidence:** VERIFIED
- **Relations:** depends-on QA-001 · supports RESP-006, PERF-002, A11Y-006, MOTION-001, TYPO-020 · related REVIEW-005, PERF-001

### QA-004 · No blank runs and no hidden content in default motion, no-JS and reduced-motion captures
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** In the default-motion full capture after a scroll-through, and in the `--no-js` capture, no run of 600 px or more of empty rows may appear outside a declared pause (a deliberate statement or scene with a content reason); every heading, paragraph, CTA and image is visible with JS off; pinned or runway sections are inspected in `-scroll-motion`, never in `-full` alone; in the reduced-motion run the first motion frame equals the last and no content sits below full opacity.
- **When to apply:** Every page with a reveal, pin, carousel, lazy media or video; always for the no-JS run.
- **Why:** 6 of 18 corpus captures contain blank runs of 700 px or more (13-47 % of the page) from unfired reveals, pinned stages or unloaded media; `--reduced-motion` alone cannot catch an unfired reveal because it removes the hidden state, so the default and no-JS runs are the detectors.
- **Implementation:**
  ```python
  from PIL import Image, ImageStat
  im = Image.open("desktop-full.jpg").convert("L"); w, h = im.size; run = best = 0
  for y in range(h):
      run = run + 1 if ImageStat.Stat(im.crop((0, y, w, y + 1))).stddev[0] < 2.0 else 0
      best = max(best, run)
  print("longest blank run (px):", best)      # limit 600 CSS px: multiply by the capture scale (2 for the mobile run)
  ```
  A flat colour band with no content also counts as blank unless declared.
- **Constraints:** Intentional pauses over 400 px need a content reason in the direction. The build side of this rule is MOTION-001.
- **Anti-pattern:** Pinned scroll stages with 3,000-4,000 px of runway and a blank first paint; lazy image blocks with no placeholder.
- **Validation:** The snippet prints at most 600 CSS px (times the capture scale) for the default and no-JS captures, or each longer run is a declared pause; the `--no-js` crops show the hero, headings and CTA; the reduced-motion `-motion.jpg` first and last frames match.
- **Evidence:** OBS-016-MO-1, OBS-X-MO-1 · references-db/research/layout.md section 2.4 (voids; cause UNKNOWN until re-captured) · SPACE-004 and MOTION-015 (merged here)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-001 · supports MOTION-001, MOTION-010, MOTION-011 · related PERF-003

### QA-005 · Never claim what you did not verify
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Every claim in the completion report is labelled VERIFIED (with the command or image), INFERRED or NOT VERIFIED. Say plainly what the tools cannot show: motion timing under about 300 ms, other browsers and real devices, throttled LCP and field Core Web Vitals, screen-reader behaviour, forced-colours or dark mode when not run. Use "responsive", "accessible", "fast" and "verified" only beside evidence. If capture is impossible, write "Visual browser QA not performed: <reason>" and run the strongest static checks (contrast from tokens, fixed widths over 360 px, `100vw`, negative margins, image dimensions, semantics).
- **When to apply:** Every completion report and every handoff.
- **Why:** Tier 0. "Verified" without a look is a false statement (SKILL.md red flag "No browser here, so I'll skip QA"); a still image never verifies motion and one viewport never verifies responsiveness (reviewer-brief).
- **Implementation:** A two-column table `Verified (evidence) | Not verified (reason)` in the completion report.
- **Constraints:** NOT VERIFIED is an acceptable statement; a missing statement is not.
- **Anti-pattern:** "Responsive and accessible" after one desktop screenshot; "motion tested" from a single frame.
- **Validation:** The report contains the table; each "responsive/accessible/fast/verified" claim sits next to an evidence line; a claim without evidence is a HIGH finding when it concerns look or function (REVIEW-003).
- **Evidence:** SKILL.md non-negotiables 2 and 4, common mistakes · workflow/6-visual-qa.md section 5 · review/reviewer-brief.md procedure step 6
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-001 · supports REVIEW-003, ART-007, ANTI-006 · related QA-007

### QA-006 · Measure what the capture does not measure
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** `scripts/capture.py` samples about 60 text elements, the first 12 Tab stops and a fixed set of DOM checks. Measure the rest with a named snippet or mark it NOT VERIFIED: contrast of text it did not sample (nav, footer, hover and focus states, the dark scheme); focus-ring colour against its adjacent backgrounds; primary tap targets at 44 px; H1 line counts; hero block rectangles; CTA zones (SECT-005, COPY-003); section gaps; the list of outer `box-shadow` layers; hidden-state selectors.
- **When to apply:** After QA-003 is clean, before self-critique.
- **Why:** A clean FLAGS line proves none of these (QA-003 Constraints); the draft rules named scripts and capture fields that were never shipped (section 7), so reviewers need one place with working snippets.
- **Implementation:** Run `review/qa-snippets.js` through `python scripts/capture.py <entry> <out> --frames "" --eval review/qa-snippets.js` (fields and blind spots: `review/qa-snippets.md`); focus-ring contrast is built into capture.py (`focus_pass[].ring_contrast`). Manual remainder: contrast of `getComputedStyle(el).color` against the resolved background by WCAG luminance; `focus` ring from `outline-color` and the nearest opaque ancestor background; H1 lines `Math.round(h.getBoundingClientRect().height / parseFloat(getComputedStyle(h).lineHeight))`.
- **Constraints:** Snippets run in the page (DevTools or a CDP evaluate); if no browser can run them, mark the item NOT VERIFIED.
- **Anti-pattern:** Claiming focus-ring contrast from `focus_pass`, which only proves an outline or shadow exists.
- **Validation:** The QA notes list each item above with the snippet used and its result, or NOT VERIFIED.
- **Evidence:** scripts/capture.py report fields · A11Y-003 (WorkOS ring 1.61:1 passes `focus_pass`) · references-db/research/engineering.md section 5 (extension request, not implemented)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-003 · supports A11Y-002, A11Y-003, A11Y-007, TYPO-005, HERO-003 · related QA-005

### QA-007 · Hand over a completion report a reviewer can re-run
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** The completion report lists: mode and stack; paths to DESIGN-DIRECTION.md, IMPLEMENTATION-PLAN.md, SELF-CRITIQUE.md, the entry file and the capture folders; the quoted FLAGS, transfer, fonts and lab-vitals lines; the Exceptions table; the PLACEHOLDERS list with fidelity levels (ART-007); the Verified / Not verified table (QA-005). When the builder cannot spawn agents it ends with `READY FOR INDEPENDENT REVIEW`. The self-critique (16 questions from the captures, Stage 7) fixes the top weaknesses and grants nothing.
- **When to apply:** End of Stage 7, before dispatching or requesting review.
- **Why:** The reviewer treats the report as claims to verify; a reproducible report shortens the loop and prevents unverifiable assertions.
- **Implementation:** `templates/self-critique.md` for the critique; one `COMPLETION.md` with the lists above.
- **Constraints:** Do not paste images or long logs; link the folders.
- **Anti-pattern:** "All done, looks great" with no paths.
- **Validation:** The report has each listed heading; every path exists; the quoted FLAGS lines match a re-run.
- **Evidence:** SKILL.md workflow table and "If you cannot spawn agents" · review/reviewer-brief.md (builder's report is claims, not evidence)
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on QA-003, QA-005 · supports REVIEW-001, REVIEW-003

### REVIEW-001 · An independent, fresh-context reviewer judges every full build and every scoped change
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Dispatch a fresh-context reviewer with no edit role and no part in the build, using the prompt of `review/reviewer-brief.md`. New page, full redesign, identity change, design-system implementation or a major revision after a review gets the full review (engineering pass, then design-lead pass with final authority); a hero, section, asset, motion or responsive change gets the scoped review plus a regression glance; copy-only or a bug fix with no visual change runs QA-003 only. A builder that cannot spawn agents stops after Stage 7 with `READY FOR INDEPENDENT REVIEW` and the paths (QA-007).
- **When to apply:** Stage 8, and every re-review.
- **Why:** The builder's eye is calibrated to its own work; the suite's definition of done includes independent review (SKILL.md non-negotiable 5). Reviews 1 and 2 of this research found HIGH defects the specialists had passed.
- **Implementation:** Agent tool with the read-only `reviewer` type if present, else any fresh subagent told not to edit; the orchestrator saves the returned report verbatim to `reviews/REVIEW-<n>.md` and adds a row to `REVIEW-LOG.md`.
- **Constraints:** A reviewer that is a continuation of an earlier review is allowed only for verification rounds (REVIEW-004).
- **Anti-pattern:** "I'll review it myself, I know it's good"; reviewing in the same context that built the page.
- **Validation:** `reviews/REVIEW-<n>.md` exists; its header states `fresh context: yes` and lists the capture folders the reviewer made itself; REVIEW-LOG has the row; the completion report does not say "approved" before a verdict exists.
- **Evidence:** SKILL.md non-negotiable 5 and red-flags table · review/reviewer-brief.md · references-db/research/research-review-1.md, research-review-2.md
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-007 · supports REVIEW-002, REVIEW-003, REVIEW-004 · related REVIEW-008

### REVIEW-002 · The builder never approves its own work, never closes a finding, never writes the review
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** The builder does not approve, mark a finding resolved, edit a review, or write a `REVIEW-<n>` for its own artefact; the self-critique grants nothing. A builder that thinks a finding is wrong writes counter-evidence in `CORRECTIONS-<n>.md` for the next reviewer to rule on. The orchestrator, not the reviewer or builder, saves reviews verbatim.
- **When to apply:** Every review and correction round.
- **Why:** "The reviewer is being picky; I'll explain why it's fine" is a listed red flag; a finding closed by its author cannot be trusted.
- **Implementation:** Findings carry ids `F-<n>-xx`; status changes only in the reviewer's "Verification of previous findings" table.
- **Constraints:** In REVIEW mode the agent acting as reviewer did not build the page; it may follow the reviewer procedure directly.
- **Anti-pattern:** Answering a finding with an explanation and no change to the artefact.
- **Validation:** No builder-authored file contains a verdict line; each RESOLVED finding has a reviewer-verified mark; `REVIEW-<n>.md` text equals the reviewer's return (no edits).
- **Evidence:** SKILL.md core principle and red flags · review/correction-loop.md steps 3, 6
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on REVIEW-001 · supports REVIEW-004

### REVIEW-003 · Reviewer procedure: capture it yourself, fill the rule matrix, score 13 dimensions, critique taste, list what is not verified
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** The reviewer captures the page itself (QA-001 set, including reduced-motion and, where applicable, no-JS, dark and forced-colours), looks at every image, reads the code, and treats the builder's report as claims. It fills the compliance matrix for every applicable MUST and the relevant SHOULD, AVOID and CONSIDER rules with PASS, FAIL, PARTIAL, NOT APPLICABLE or NOT VERIFIED, using only IDs from `rules/INDEX.md` and quoting evidence; scores the 13 rubric dimensions with evidence (an invented fact caps dimension 13 at 2 and is a HIGH finding); writes the taste critique against the direction (naming the template a generic page resembles); lists everything it could not verify; and decides the verdict by the rubric thresholds.
- **When to apply:** Every review.
- **Why:** A rule matrix with no silent skips and thresholds applied mechanically are what keep a high average from compensating for a failed hero, weak type or repeated sections.
- **Implementation:** `review/report-template.md`; thresholds: REJECTED on any dimension at 2 or less, any star dimension at 3 or less, an open CRITICAL or HIGH, a MUST FAIL without an accepted exception, or a direction not achieved.
- **Constraints:** A MUST the reviewer could not check is NOT VERIFIED with the reason, never PASS. SHOULD deviations with a recorded reason are accepted, not findings (REVIEW-007).
- **Anti-pattern:** Reading the builder's notes instead of capturing; a matrix of PASS with no evidence.
- **Validation:** The report follows the template; the matrix has a row for every applicable MUST; the reviewer's own capture folders exist; the verdict equals what the thresholds give.
- **Evidence:** review/reviewer-brief.md procedure · review/rubric.md thresholds · review/report-template.md
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-001, QA-005, REVIEW-001 · supports REVIEW-004, REVIEW-006, REVIEW-007 · related ANTI-001, COPY-007

### REVIEW-004 · Corrections are verified by the reviewer, not asserted by the builder
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Every round: save `REVIEW-<n>.md` verbatim and add a REVIEW-LOG row (`n | date | verdict | CRIT/HIGH/MED/LOW open | star scores | reviewer`); convert each actionable finding into one task keyed by its F-id, CRITICAL first; fix the artefact (page, asset or code), never answer with explanation alone; document `F-id | change | how checked | still uncertain` in `CORRECTIONS-<n>.md`; recapture; the re-reviewer receives the previous review and CORRECTIONS-<n> as claims and fills "Verification of previous findings". A finding is RESOLVED only when the reviewer verified it. From round 2, new findings must be regressions, items unverifiable before, or HIGH/CRITICAL.
- **When to apply:** After any REJECTED or LIMITATIONS verdict with open findings.
- **Why:** Rounds that add cosmetic findings never end; findings closed by assertion come back.
- **Implementation:** Severity table in `review/correction-loop.md`: CRITICAL and HIGH must be fixed, MEDIUM fixed unless the reviewer accepts a documented reason, LOW may remain with a note.
- **Constraints:** Each round must close findings; two consecutive rounds with none closed on the failing star dimensions triggers REVIEW-005.
- **Anti-pattern:** New LOW findings each round; a fix described but not made.
- **Validation:** Each REVIEW-n for n of 2 or more has a verification table with one row per earlier finding; REVIEW-LOG has a row per round; no finding is RESOLVED without the reviewer's mark.
- **Evidence:** review/correction-loop.md
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on REVIEW-002, REVIEW-003 · supports REVIEW-005, REVIEW-006

### REVIEW-005 · Escalate instead of polishing forever; never approve because a limit was reached
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** After round 3, or after two consecutive rounds with no improvement on the failing star dimensions, stop and escalate: name the persistent blocker and its kind (technical; visual, meaning the concept is weak; resource, meaning an asset, tool or licence is missing); reconsider the strategy rather than the pixels (a different hero concept, a real asset instead of an approximation, simpler motion, another archetype); report to the user the blocker, the unresolved findings with severities and the options with their cost; leave the work explicitly unapproved if it is.
- **When to apply:** Round 3 or the no-improvement trigger.
- **Why:** "Round 3, close enough, approve it" is a listed red flag; a persistent failing star dimension usually means the concept, not the pixels.
- **Implementation:** An ESCALATION row in REVIEW-LOG with the three parts; the report to the user is part of the completion report.
- **Constraints:** The user may accept an unavoidable limitation; that is then APPROVED WITH DOCUMENTED LIMITATIONS only under REVIEW-006.
- **Anti-pattern:** Approving at the round limit; relabelling a defect as a limitation to end the loop.
- **Validation:** After round 3 REVIEW-LOG contains the ESCALATION row with blocker kind, strategy options and user report; no APPROVED verdict follows without every threshold met.
- **Evidence:** review/correction-loop.md "Escalation" · SKILL.md red-flags table
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on REVIEW-004 · related QA-003, REVIEW-006

### REVIEW-006 · A limitation is a missing capability, never a defect
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Use APPROVED WITH DOCUMENTED LIMITATIONS only for (a) a verification capability that does not exist here (no browser for a target engine, no device lab), stated NOT VERIFIED, or (b) an asset or licence that cannot be obtained, with the best feasible alternative built, the fidelity gap told plainly to the user and judged acceptable by the reviewer. Never use it for broken layouts, missing focus states, failed contrast, console errors, dead CTAs or generic design: those are defects and the verdict is REJECTED until they are fixed.
- **When to apply:** Every verdict that is not a plain APPROVED or REJECTED.
- **Why:** Relabelling defects as limitations is the cheapest way to end a review loop and the most damaging.
- **Implementation:** A limitations table `item | missing capability or asset | best alternative built | user disclosure` in the review and in the completion report.
- **Constraints:** APPROVED needs every threshold met, every star dimension at 4 or more, no MEDIUM finding the reviewer judges cheap to fix, and nothing material NOT VERIFIED.
- **Anti-pattern:** "Limitation: mobile layout overflows on small phones."
- **Validation:** Each row names a missing capability or asset and its disclosure; no row falls in the defect classes above; `capture.py` FLAGS are clean in the final run.
- **Evidence:** review/rubric.md verdict thresholds · review/correction-loop.md "Approved with documented limitations"
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on REVIEW-003, REVIEW-004 · related REVIEW-005, ART-007, QA-005

### REVIEW-007 · Every recorded exception is ruled on; an unrecorded deviation is a finding
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** The reviewer rules on every row of the direction's Exceptions table: accepted when the deviation improves the composition and the reviewer can see how, a finding when it hides a weakness. A deviation from a MUST or SHOULD that is not in the table is a finding even when it looks good, because nobody decided it. Tier 0 and 1 rules cannot be excepted: a decorative effect that breaks them is removed.
- **When to apply:** Every review.
- **Why:** Precedence makes exceptions legitimate only when recorded (tiers 3-5); this is how the system stays adaptable without becoming arbitrary.
- **Implementation:** An "Exceptions ruling" table in the review: `Rule ID | accepted / finding | evidence`.
- **Constraints:** A SHOULD deviation with a recorded reason is accepted unless the reviewer shows it hides a weakness.
- **Anti-pattern:** Accepting a failed-contrast hero because the screenshot "looks premium".
- **Validation:** The review lists a ruling for each Exceptions row and a finding for each FAIL matrix row that has no row; no ruling accepts a tier 0 or 1 exception.
- **Evidence:** rules/precedence.md "Deliberate exceptions" and tiers
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-008, REVIEW-003 · related ANTI-001

### REVIEW-008 · Scope the review and use the strongest model for the design verdict
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Choose full, scoped or no design review by the change (REVIEW-001). Run the design-lead pass on the most capable model the environment allows; a cheaper model may run the engineering pass. Give the reviewer the brief, direction, plan, code and entry, cited references, rules index, rubric, report format, previous reviews and CORRECTIONS (when re-reviewing), and the builder's report labelled as claims.
- **When to apply:** When dispatching.
- **Why:** The design verdict has final authority and is the costliest to get wrong; the engineering pass is mostly mechanical.
- **Implementation:** The prompt template in `review/reviewer-brief.md`, every field filled.
- **Constraints:** If only one model is available, use it for both passes and say so in the review header.
- **Anti-pattern:** Sending only the code path; omitting the direction document.
- **Validation:** The review header states scope and model; the dispatch prompt contains each input listed above.
- **Evidence:** review/reviewer-brief.md "Which review" and prompt template
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on REVIEW-001 · related REVIEW-003
