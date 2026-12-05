# How rules are written

Every rule file in this folder (and killer-visuals/rules.md, killer-motion/rules.md) uses exactly this shape, which scripts/rule_index.py validates and indexes:

```markdown
### HERO-004 · Establish a dominant focal point
- **Priority:** MUST | SHOULD | CONSIDER | AVOID
- **Scope:** universal | archetype:<name> | context:<observable condition>
- **Instruction:** one decision, imperative, specific
- **When to apply:** the observable trigger
- **Why:** the design reasoning
- **Implementation:** concrete CSS/HTML/React/library guidance (code ≤ 12 lines)
- **Constraints:** when not to apply; legitimate exceptions
- **Anti-pattern:** the specific wrong version
- **Validation:** an observable check with a pass threshold
- **Evidence:** REF-011 (OBS-011-004) · live-site:<site> · skill:<name> <file:lines> · benchmark:<run> · general
- **Confidence:** VERIFIED | STRONG INFERENCE | WEAK INFERENCE | GENERAL RECOMMENDATION
- **Relations:** depends-on X · conflicts-with Y (resolution) · overrides Z when …
```

- **What a MUST may be.** Every MUST is a gate of one of four kinds: accessibility/function, honesty (licences, proof, disclosed gaps), process (direction before code, capture, independent review), or a quality bar that holds for any look (one dominant focal mass, no run of three same-anatomy sections). A MUST never prescribes a look — no hero alignment, nav shape, palette or tracking value. A MUST whose Confidence is GENERAL RECOMMENDATION is a usability or process gate justified by reasoning; corpus-measured values become SHOULD or CONSIDER with an archetype scope, never MUST on their own (audited 2026-12-02: 63 MUSTs, all four kinds).
- **Paths in rule text.** `scripts/…`, `review/…`, `knowledge/…` in any rule, card or checklist mean `<skill dir>/…` (the killer-landing folder): run them as `python "<skill dir>/scripts/capture.py" …` from the user's project.
- **Deliberate MUST retentions.** HERO-008 (one dominant primary action) stays MUST although its Confidence is GENERAL RECOMMENDATION: it is a usability gate, not a corpus statistic; the curated-sample observations moved to HERO-019 (SHOULD).
- **MUST** fails review unless an accepted exception applies (tiers in precedence.md). **SHOULD** is the default; deviation needs a recorded reason. **CONSIDER** is a situational tool. **AVOID** names a trap.
- Numbers are ranges with their kind: `baseline`, `contextual`, `observed` (measured on a reference, not a law), `exception`.
- After editing any rule file: `python scripts/rule_index.py` (regenerates INDEX.md, CHECKLIST.md and references-db/evidence-index.md; exits non-zero on schema errors). Version bumps and retirements follow evolution/improvement-protocol.md.
