# ADR-001 — Suite architecture: three skills, one authority, an independent reviewer

Date 2026-12-02 · Status: accepted · Decider: orchestrator (brief delegated the decision: "Determine whether these should be…")

## Capabilities inspected (this Claude Code environment, verified in-session)
- Skills are folders with SKILL.md under `.claude/skills/` (project) or `~/.claude/skills/` (user); the harness lists each skill's description in every session and the model loads the body via the Skill tool. Probe: the three drafts appeared in the session's skill list as soon as their SKILL.md existed.
- Subagents of type `worker` and `reviewer` have the Skill tool, so a specialist subagent can load a specialist skill into its own context; the orchestrator's context stays lean.
- Subagents cannot spawn agents (no Agent tool in worker/reviewer definitions) → a page built by a subagent cannot dispatch its own reviewer. The skill therefore mandates a hand-back ("READY FOR INDEPENDENT REVIEW").
- Supporting files load only when read (progressive disclosure); descriptions cost tokens in every session.
- The `reviewer` agent has no Edit/Write tools → structurally unable to "fix while reviewing", which is the independence the brief demands. The orchestrator saves its report verbatim.

## Options
| Option | For | Against |
|---|---|---|
| A. One skill with specialist reference folders | one description; no cross-skill paths | specialist knowledge cannot be invoked on its own ("add scroll animations", "make the hero 3D object") without loading the whole orchestrator; one huge context |
| B. Three separately invocable skills, main skill owns direction | standalone use for asset/motion tasks; specialist subagents load only their domain; matches the brief's role split | two more descriptions in every session; cross-skill paths assume side-by-side install |
| C. Main skill that always invokes the specialists | enforced coordination | forces motion/asset loading on pages that need neither; specialists still need standalone entry points |

## Decision
**B**, with the coordination property of C where it matters: killer-landing routes Stage 3 to killer-visuals and Stage 5 motion work to killer-motion, but only when the page needs them. Rules for ART/IMG/ILLUS/3D live in killer-visuals/rules.md and MOTION/INTERACT in killer-motion/rules.md so each specialist is self-contained; one generated index (killer-landing/rules/INDEX.md) covers the suite.

Authority: killer-landing owns the design direction (DESIGN-DIRECTION.md). Specialists read it first, may propose changes, never impose a new direction. With no direction doc, a page-wide request to a specialist routes to killer-landing first.

Review: not a fourth skill. The review protocol (review/) lives in killer-landing and is executed by a fresh-context agent with no edit role; REVIEW mode lets the main agent act as reviewer only for pages it did not build.

## Consequences
- The suite must be installed side by side (relative links `../killer-visuals/…`).
- Specialist skills restate the deference rule in their own SKILL.md so standalone use cannot drift.
- Benchmarks exercise the orchestrator path; standalone specialist use is covered by the adversarial scenarios.
