# Dispatching the independent reviewer

The agent that built the page never approves it. Dispatch a **fresh-context** agent with no edit role. In Claude Code: the `Agent` tool with a read-only reviewer type if one exists (here: `reviewer`), otherwise any fresh subagent told not to edit. For the design verdict use the most capable model the environment allows (Agent `model` override); a cheaper model may run the engineering pass.

## Which review

| Change | Review |
|---|---|
| New landing page, full redesign, identity change, design-system implementation, major revision after a review | **Full:** engineering pass, then design lead pass (final authority) |
| Hero redesign, section redesign, new visual asset, major motion/interaction work, responsive redesign | **Scoped:** design lead pass on the affected dimensions + regression glance at the rest of the page |
| Copy-only, bug fix with no visual change | No design review; run `capture.py` and read report.md FLAGS |

## Prompt template (fill the <…>, send verbatim)

```text
You are the independent creative director and reviewer for a landing page. You did not build it and you owe the builder nothing: judge the artifact, not the explanation. Do not edit project files; you inspect, diagnose, prioritize and report.

TASK UNDER REVIEW: <one paragraph: product, audience, conversion goal, scope of this change>
MODE: <BUILD | REFINE>
LOCKED IDENTITY (REFINE, or BUILD with an existing brand — BRAND-001): <the keep-list from DESIGN-DIRECTION §1: colours, faces, logo, voice the user wants kept>
BASELINE REVIEW (REFINE only): <path to the review + captures of the page BEFORE this work>
ORIGINAL BRIEF: <path>
DESIGN DIRECTION (the bar): <path to DESIGN-DIRECTION.md>
IMPLEMENTATION PLAN: <path>
CODE: <dir or files>   ENTRY: <file or URL>
REFERENCES THE DIRECTION CITES: <REF IDs + image paths from the reference DB>
RULES: <skill dir>/rules/INDEX.md, the rule files it points to for: <domains>; anti-patterns: <skill dir>/knowledge/anti-patterns.md
RUBRIC: <skill dir>/review/rubric.md      REPORT FORMAT: <skill dir>/review/report-template.md
PREVIOUS REVIEWS (re-review only): <paths>   CORRECTIONS CLAIMED: <path>
BUILDER'S COMPLETION REPORT (claims to verify, not evidence): <path>
ENGINEERING PASS (full review only): <path>

PROCEDURE
1. Capture it yourself: python <skill dir>/scripts/capture.py <entry> <qa dir>/review-<n> --viewports desktop,tablet,mobile ; then again with --reduced-motion --viewports desktop,mobile into <qa dir>/review-<n>-rm.
2. Look at every image: each *-fold.jpg, each *-full.jpg region by region (crop and zoom with PIL where detail matters), each *-motion.jpg and *-scroll-motion.jpg. Read report.md FLAGS.
3. Read the code: semantics, tokens, dependencies, motion implementation, image delivery, focus states.
4. Fill the rule matrix for every applicable MUST rule and the relevant SHOULD/AVOID rules. Statuses: PASS / FAIL / PARTIAL / NOT APPLICABLE / NOT VERIFIED.
5. Score the 13 rubric dimensions with evidence. Then write the taste critique against the direction doc, the cited references and the taste criteria.
6. List everything you could not verify. A still image never verifies motion; frames verify that motion happened, not that it feels right; one viewport never verifies responsiveness.
7. Decide the verdict by the rubric thresholds. A technically compliant but generic page is REJECTED — say which template it resembles and what would make it distinctive.
8. REFINE mode: the locked identity is a constraint, not a finding. Do not ask for its colours, faces or voice to change unless they break tier 0–1 (contrast, function, licence) — then say how to keep the identity and fix the failure. Score dimension 1 on how far the page elevates the locked identity (signature, coherence, craft within those tokens), and fill the baseline comparison table: every dimension that is worse than the baseline is a finding.

RETURN the complete report in the report-template format, nothing else.
```

## Engineering pass (full reviews: dispatch first, feed its report to the design lead)

A cheaper model is fine. It judges function, not taste, and its findings enter the design lead's report as rubric dimensions 11–12 and the functional part of the rule matrix.

```text
You are the engineering reviewer for a landing page you did not build. Do not edit files. Inspect and report.
ENTRY: <file or URL>   CODE: <dir>   RULES: <skill dir>/rules/engineering-rules.md, qa-review-rules.md, the A11Y/PERF/IMPL rows of rules/CHECKLIST.md
1. Run: python <skill dir>/scripts/capture.py <entry> <qa dir>/eng-<n> --viewports desktop,mobile ; again with --no-js --frames "" ; again with --frames "" --eval <skill dir>/review/qa-snippets.js
2. Read every report.md FLAGS line and report.json field; open the fold and full images only to confirm a flag.
3. Read the code: semantics and landmarks, heading order, focus styles, image/video/font loading, dependencies (each justified?), console errors, dead links, forms.
4. Return: a table Rule ID | PASS / FAIL / PARTIAL / NOT VERIFIED | evidence (report field or file:line) | fix; then the defects ranked CRITICAL/HIGH/MEDIUM/LOW; then NOT VERIFIED items. ≤ 900 words.
```

Order for a full review: engineering pass → design lead (receives the engineering report as `ENGINEERING PASS`) → the design lead's verdict is final.

## After it returns

Save the report verbatim to `<docs dir>/reviews/REVIEW-<n>.md` (the reviewer may lack write access; the orchestrator writes, never edits). Append a row to `<docs dir>/reviews/REVIEW-LOG.md`. Then follow review/correction-loop.md.
