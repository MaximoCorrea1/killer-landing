# Improvement protocol — how the skill learns without rotting

Goal: get better with every project without accumulating contradictory or one-off rules.

## 1. Every task leaves a record
At the end of a killer-landing task, fill templates/task-record.md into the project's `docs/landing/TASK-RECORD.md` and, when the skill folder is writable, copy it to `evolution/task-records/<YYYY-MM-DD>-<project>.md` (a global or read-only install keeps only the project copy). Copy the review history, not the whole reviews.

## 2. Promotion test (all five must hold before a finding becomes a permanent rule)
1. It is a reusable principle, not a preference of one brief or one reviewer.
2. It is supported by evidence: two or more task records, a benchmark result, reference-corpus observations, or sound engineering reasoning stated in the rule.
3. It does not conflict with an existing rule — or the conflict is resolved explicitly (scope split, precedence entry in rules/precedence.md, or the old rule retired).
4. It adds independent value (not a rewording of an existing rule; check rules/INDEX.md and the anti-patterns).
5. It would have improved a past result (name the task record or benchmark it would have changed).

## 3. Triggers to investigate
- **Recurring failure:** the same finding class in ≥ 3 task records from different projects → consider a MUST rule or a new validation step in the reviewer procedure.
- **Misfiring rule:** a rule flagged under "Rules that misfired" in ≥ 2 records → check whether it is too broad, badly scoped or wrong; narrow its Scope, add a Constraint, or retire it.
- **Benchmark regression** (evolution/benchmarks/README.md) → block the change that caused it.

## 4. Versioning
- Rule IDs are permanent. A substantive change bumps the rule's version in rules/INDEX.md (`TYPO-003 v2`) and adds a CHANGELOG entry: date · rule · old → new (one line each) · reason · evidence (task records / benchmarks) · benchmark re-run result.
- Retired rules stay in the index as `RETIRED → <replacement>`; their IDs are never reused.
- Fundamental principles (knowledge/foundations.md, the review thresholds in review/rubric.md, the independence of review) change only with evidence from ≥ 2 projects or a benchmark result — never because of one isolated preference.

## 5. Adding references to the corpus
1. Put the images in the corpus folder; give them the next REF IDs.
2. Tile long captures: `python scripts/tile_corpus.py` (edit its REFS table first).
3. Analyse with the record schema (references-db/schema.md): one YAML record + OBS lines per image.
4. Re-run `python scripts/refq.py check` and `tags`; update references-db/index.md.
5. New patterns become rules only through the promotion test above.
