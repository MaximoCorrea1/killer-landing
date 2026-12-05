# Brand and direction rules

Scope: the decisions made before any component exists (Stages 1, 2 and 4): the product truth, the existing identity, personality as checkable decisions, the archetype by elimination, a producible signature, REFINE mode, the written direction as the bar, the self-repetition check and the handling of explicit user instructions. These are process and quality-bar rules; none prescribes a look. The corpus behind the evidence is a curated, survivorship-biased sample of premium English software pages; counts describe that sample, not the web. Evidence citations of the form `study §n`, `OBS-...` and `T1..T9` resolve to `references-db/research/<domain>.md` (typography, layout, color-surfaces, content, engineering, hero, motion, assets).

### BRAND-001 · Preserve a strong existing identity; replace it only when the user asks
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Before choosing a direction, inspect the project for an existing identity (logo, palette, typefaces, voice, published copy, design docs, tokens) and record the verdict strong, weak or none in DESIGN-DIRECTION.md section 1. A strong identity is preserved in BUILD and REFINE mode: keep its logo, brand hue, licensed faces and voice, and elevate everything around them. A rebrand needs the user's explicit request.
- **When to apply:** Stage 1, every mode, before any archetype is shortlisted.
- **Why:** Users recognise the identity they already have; silent replacement destroys that recognition and can break font and asset licences (tier 2 of precedence). The unguided baseline shows the opposite habit, one default taste applied to every brief (RED R1, R2).
- **Implementation:** Table in section 1: `element | existing value (file:line) | keep / elevate / replace | reason`. Strong means at least a logo plus a palette or a type system used consistently across the existing site or brand guide. Elevate means new section forms, imagery, motion and spacing inside the existing tokens.
- **Constraints:** With a weak or absent identity the direction chooses freely (BRAND-005). If a brand colour fails contrast, keep the hue as an accent and change its usage (ink, scrim, larger size) and tell the user (BRAND-010). A user-requested rebrand is recorded with the user's words.
- **Anti-pattern:** Warm paper and a display serif imposed on a brand with a blue sans system; recolouring the logo for contrast.
- **Validation:** Section 1 holds the verdict and the keep/elevate/replace table; every "replace" row cites a user instruction; grep the final CSS for the kept brand hex values and family names: present, or the row says replaced with the user's quote. A strong identity with no table, or replaced without instruction, is a CRITICAL finding.
- **Evidence:** workflow/1-project-intelligence.md section 1 · SKILL.md non-negotiable 7 · rules/precedence.md tier 2 · RED R1, R2
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-003 · supports BRAND-002, BRAND-005, BRAND-007, COLOR-003, TYPO-001 · related BRAND-010

### BRAND-002 · Reuse the project's tokens, components, licensed faces and design docs before inventing parallel ones
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Inspect the repository (framework, styling system, components, design docs, fonts, assets, installed motion and 3D libraries) and build on what exists. Add a token set, component or dependency only with a stated gap in the implementation plan; never ship a font without a licence record.
- **When to apply:** Stage 1 inspection and Stage 4 plan.
- **Why:** Parallel tokens and components fork the system and add cost; existing decisions are constraints (workflow 1). Real product assets beat any approximation.
- **Implementation:** The plan lists `found: tokens, components, fonts, assets, libraries` and, for each new item, `gap: ...`. Existing `components.json`, theme files and DESIGN.md are read before inventing values.
- **Constraints:** A brand-new project has nothing to reuse; then IMPL-002 sets the tokens.
- **Anti-pattern:** A second `:root` token file that duplicates the project's; a new animation library when the project ships one.
- **Validation:** The plan has the found-list and a gap line per new item; `package.json` and CSS diffs add nothing without a gap line; no duplicate token file (grep for a second `:root` block of colour tokens).
- **Evidence:** workflow/1-project-intelligence.md section 2 · SKILL.md non-negotiable 8
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on BRAND-001 · supports IMPL-002, IMPL-004 · related TYPO-022

### BRAND-003 · Write the product truth before any visual decision
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Fill DESIGN-DIRECTION.md section 1 from the brief, README, docs and existing copy: what the product is in one sentence a stranger understands, who it is for and what they want or fear, the one conversion and its fallback, the proof that actually exists, and the constraints (stack, brand, deadline, performance, legal, accessibility level). If what-it-is, who-for or the conversion is unknown, ask the user once, in one batch of short questions, each with your best assumption.
- **When to apply:** Stage 1, before the direction.
- **Why:** Every later choice must trace to the product, the audience or the conversion. The list of real proof is also the only legitimate source for numbers, logos and quotes (COPY-007).
- **Implementation:** Section 1 template; unknown facts written as `[NEED: ...]`; assumptions marked ASSUMED and repeated in the completion report when the user is unavailable.
- **Constraints:** Do not ask what the repository answers. One batch of questions, not a conversation.
- **Anti-pattern:** Starting from "a modern SaaS landing page" and inventing the product; inventing customers to fill the proof slot.
- **Validation:** Section 1 contains the five items; the proof list is the only source of digit-bearing claims, logos and quotes on the page (COPY-007 table); assumptions are marked.
- **Evidence:** workflow/1-project-intelligence.md section 3 · SKILL.md non-negotiable 3 · RED R12 (the baseline's specific copy came from supplied facts)
- **Confidence:** STRONG INFERENCE
- **Relations:** supports BRAND-004, COPY-001, COPY-007, SECT-001

### BRAND-004 · Turn personality into decisions you can check
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Write three adjectives the brand is and three it is not. For each "is", write the visual or verbal decision that proves it and name the token, rule ID or element that carries it (type, colour, space, motion, copy). An adjective with no decision is deleted. Each "is not" names the default you refuse.
- **When to apply:** Stage 2, step 2, before the archetype is chosen.
- **Why:** "Premium", "modern" and "trustworthy" cannot fail; a decision can. Both unguided baselines changed nothing between opposite briefs (R1, R2); the rubric's taste criteria (sophistication, brand appropriateness) are only judgeable against stated decisions.
- **Implementation:** `adjective | decision | where it shows | how a reviewer sees it`. Example: "calm: one accent hue, 96 px section gaps, 600 ms ease-out entrances, no looping motion".
- **Constraints:** Fewer than three each only when the brief gives fewer; contradictory adjectives need a stated priority.
- **Anti-pattern:** "Clean, modern, trustworthy" over default tokens.
- **Validation:** Each "is" row names at least one checkable decision (a token, a rule ID or a measurable property) and the reviewer finds its trace in the capture; two briefs with different adjectives do not share type, field and hero (ANTI-001).
- **Evidence:** workflow/2-design-direction.md step 2 · review/rubric.md taste criteria · RED R1, R2
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-003 · supports BRAND-005, TYPO-001, COLOR-003, COPY-012, ART-001 · related ANTI-001

### BRAND-005 · Choose the archetype by elimination and name what you change from it
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Shortlist three archetypes that fit the product, audience and price point; pick one; record the two rejected with reasons; then list at least two departures from the chosen archetype's defaults so the page is not its genre template. State the corpus bias (centred heroes, atmospheric skies, SaaS genre): choosing those needs a product reason, not a corpus reason.
- **When to apply:** Stage 2, step 3.
- **Why:** An archetype chosen by habit reproduces the unguided default (R1, R2, R10); the corpus is a curated, survivorship-biased sample, so frequency is not fit.
- **Implementation:** `shortlist(3) | chosen | rejected + reason | departures(2 or more)` in the direction; references from `scripts/refq.py` opened and recorded as principle taken, surface not copied.
- **Constraints:** If the user names an archetype, record it as a user instruction (BRAND-010) and still list departures.
- **Anti-pattern:** Centred stack over a blue sky because most references have one.
- **Validation:** The row exists with three candidates and two reasons; at least two departures appear in the capture; a centred stack or an atmospheric sky carries a product reason (HERO-001, ART-004).
- **Evidence:** workflow/2-design-direction.md step 3 · SKILL.md non-negotiable 1 · review/rubric.md dimension 1
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-003, BRAND-004 · supports BRAND-006, HERO-001, SECT-001, TYPO-001, COLOR-003, ART-001 · related ANTI-001

### BRAND-006 · Name a signature that can be produced, and say how it will be made
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Name one or two ownable moves before building (a hero concept, a material, a typographic gesture, one deliberate grid break, an interaction). The asset plan states how each is produced, sourced and licensed and its honest fidelity (ART-007). If no signature can be named, stop and find one; if it cannot be produced, choose a producible one or disclose the gap.
- **When to apply:** Stage 2, step 5, and before Stage 3.
- **Why:** Without a signature the page is generic (rubric dimensions 1 and 7; R10). A signature that cannot be produced gets faked (ANTI-006).
- **Implementation:** `signature | built by (CSS, render, photograph, type) | fidelity F1-F4 | recurs in (hero, closing)`.
- **Constraints:** Typographic or minimal pages may use the type move (TYPO-019) or a grid break (COMP-004) as the signature.
- **Anti-pattern:** "Clean layout with subtle gradients" as the signature.
- **Validation:** The direction names it and the asset-plan row; the capture shows it in the hero and again in a later section; judgement, not a gate: with the wordmark masked, at most one other product category could use the image unchanged.
- **Evidence:** workflow/2-design-direction.md step 5 · SKILL.md non-negotiable 1 · review/rubric.md dimensions 1, 7 · RED R10
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-004, BRAND-005 · supports ART-001, ART-002, SECT-008, HERO-001 · related ART-007, ANTI-005

### BRAND-007 · REFINE mode: review the current page first and change its weakest dimensions
- **Priority:** MUST
- **Scope:** context: an existing landing page must be improved rather than replaced
- **Instruction:** Capture the current page (QA-001), score it on the 13 rubric dimensions with evidence (a baseline review, by a reviewer who did not build the new version where an agent is available), keep what scores 4 or more or carries the identity (BRAND-001), list the weakest dimensions with their causes, and make targeted changes. The re-review compares against the baseline dimension by dimension. Do not restart from a blank page.
- **When to apply:** Mode REFINE, Stage 1.
- **Why:** The user asked for better, not different; unscored changes cannot be shown to improve, and whole-page redesigns destroy recognition.
- **Implementation:** `docs/landing/BASELINE-REVIEW.md` in the report-template format; the direction's section 1 lists preserved elements; each change cites the finding it addresses (F-id).
- **Constraints:** If most dimensions score 2 or less and nothing is worth keeping, a rebuild may be proposed; get the user's confirmation in one message first.
- **Anti-pattern:** Re-skinning with the default signature; changes with no baseline numbers.
- **Validation:** BASELINE-REVIEW.md exists with 13 scores and evidence; the later REVIEW-n contains a baseline comparison and no star dimension is below its baseline; the preserved list matches the code diff.
- **Evidence:** SKILL.md modes table · workflow/1-project-intelligence.md section 1 · review/correction-loop.md
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on BRAND-001, QA-001, REVIEW-003 · related BRAND-009

### BRAND-008 · The written direction is the bar: complete before the first component, deviations recorded as exceptions
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** DESIGN-DIRECTION.md is complete before any component is written: product truth, personality table, archetype by elimination, signature, systems (type, colour, layout, motion), hero concept, copy brief, narrative plan, asset plan and the default-signature check. Every deviation from a MUST, a SHOULD or the direction during the build is recorded in its Exceptions table (`Rule ID | what we do instead | why it improves this page | how the reviewer can see it`). A departure from an existing identity or from the user's instructions is confirmed with the user in one message first.
- **When to apply:** Gate between Stage 2 and Stage 3; update in Stage 5.
- **Why:** Precedence tier 3 makes the direction the bar the reviewer judges; an unrecorded deviation is a finding even when it looks good, because nobody decided it.
- **Implementation:** `docs/landing/DESIGN-DIRECTION.md` from `templates/design-direction.md`; "specific enough to fail" means numbers, tokens or rule IDs rather than adjectives.
- **Constraints:** The Exceptions table may read `none`. Exceptions to tier 0-1 rules are not allowed.
- **Anti-pattern:** A direction of adjectives; building first and writing the direction from the result.
- **Validation:** The file exists with every template section filled; the plan or file timestamps show it precedes the first component file; the Exceptions table is present; the reviewer checks at least 5 direction claims against the capture.
- **Evidence:** SKILL.md non-negotiable 1 · workflow/2-design-direction.md gate · rules/precedence.md deliberate exceptions
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-003, BRAND-004, BRAND-005, BRAND-006 · supports REVIEW-007, ANTI-001, IMPL-002

### BRAND-009 · Run the self-repetition check against previous task records
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Before locking the direction, skim earlier task records (the project's docs/landing/TASK-RECORD.md history, records the user points to, and `evolution/task-records/` when it has entries). If archetype, palette and type repeat the previous project's, justify the repetition with a brief fact or change one of the three.
- **When to apply:** Stage 2, step 11.
- **Why:** The unguided baseline reuses one taste across briefs (R1, R2); the suite can fall into a house style of its own.
- **Implementation:** One line in the direction: `previous: <records read> · repeats: none | archetype/palette/type + reason`.
- **Constraints:** A kept identity (BRAND-001) and a family of pages that share a system repeat by design.
- **Anti-pattern:** Three consecutive projects on the same field, serif and eyebrow system.
- **Validation:** The line exists and names the records read, or states there are none.
- **Evidence:** workflow/2-design-direction.md step 11 · RED R1, R2
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on BRAND-008 · related ANTI-001, BRAND-001

### BRAND-010 · Follow the user's explicit instructions; flag conflicts with honesty, law and accessibility
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** An explicit user instruction (a colour, a sky, a serif, a section, a layout) overrides defaults, archetype choices and SHOULD rules and is recorded in the direction as a user instruction. If it would break tier 0 or 1 (invented proof, an unlicensed asset, failed contrast, hidden content), tell the user once, state the cheapest compliant alternative and build that; tier 0-1 are never waived by instruction. Never comply silently and never refuse silently.
- **When to apply:** Any time an instruction meets a rule.
- **Why:** Precedence puts the user above the direction and the archetype, and honesty and function above the user.
- **Implementation:** Direction line `user-instruction: "<verbatim>" | overrides: <rule IDs> | conflict: none | <tier 0-1 rule + alternative>`; the completion report repeats any conflict.
- **Constraints:** An instruction that is ambiguous is clarified once with a proposed reading.
- **Anti-pattern:** Shipping a requested pale-sky white headline at 1.6:1; ignoring a requested serif because the default differs.
- **Validation:** User instructions are listed verbatim with the rule IDs they override; each conflict with tier 0-1 appears in the completion report with the alternative chosen.
- **Evidence:** rules/precedence.md tiers 0-2 · SKILL.md non-negotiable 7 · ART-004 constraint
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-008 · related BRAND-001, ART-004, COPY-007, A11Y-002
