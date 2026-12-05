# Dispatching a builder (when the orchestrator delegates the build)

Use when the agent running killer-landing hands Stages 3–7 (or part of them) to a subagent. The builder loads the skill itself; the orchestrator keeps the direction, the review and the loop.

## Before dispatch (orchestrator)
- Stages 1–2 are done by the orchestrator: DESIGN-DIRECTION.md exists and is specific enough to fail. A builder never invents the direction.
- Split work by section or by layer only if the direction, tokens and component boundaries are written down; one builder per page is the default (coherence beats parallelism for a single page).

**Turn budget.** A full page through Stages 3–7 took 95–105 tool calls per builder in the 2026-12-02 benchmarks; three of four builders capped at 80 hit the limit before handing back. Give a full-page builder ≥ 120 turns if the environment allows it, or split the work (orchestrator: Stages 1–2; builder A: Stages 3–5; builder B or the orchestrator: Stages 6–7). A builder that hits its limit is resumed with a bounded "finish Stages 6–7 and hand back" message, never restarted.

## Prompt template (fill the <…>)

```text
Build <scope: the landing page / the hero / sections X–Y> for <product> in <repo path>.
First invoke the Skill tool with skill "killer-landing" and follow it from Stage 3. Invoke "killer-visuals" for assets and "killer-motion" for motion when the skill routes you there.
THE BAR: <path>/docs/landing/DESIGN-DIRECTION.md — do not change the direction; if you believe it is wrong, say why in your report and build it anyway.
STACK AND RUN: <framework, entry file, how to start it — or "static files">
CONSTRAINTS: <no new dependencies without approval | allowed CDN imports | fonts | assets supplied at …>
WRITE: docs/landing/IMPLEMENTATION-PLAN.md, the code, docs/landing/SELF-CRITIQUE.md, docs/landing/COMPLETION.md (template: <skill dir>/templates/completion-report.md); captures in .landing-qa/.
YOU ARE A SUBAGENT: you cannot dispatch the independent reviewer and you never review or approve your own work. Finish Stages 3–7, then return exactly:
READY FOR INDEPENDENT REVIEW — <path to COMPLETION.md> — <one line: what is still weak>.
```

## After it returns (orchestrator)
1. Read COMPLETION.md; do not accept it as evidence.
2. Dispatch the reviewer(s) per review/reviewer-brief.md (engineering pass first for a full build, then the design lead).
3. On REJECTED: send the builder the review verbatim (continue the same builder so it keeps context), require CORRECTIONS-<n>.md, recapture, re-review (review/correction-loop.md).
