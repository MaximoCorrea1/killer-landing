# Stage 2 — Design direction (decide WHAT before HOW)

Output: DESIGN-DIRECTION.md from templates/design-direction.md, complete before any component is written. The reviewer will judge the page against it, so every line must be specific enough to fail.

## Method

1. **Start from product truth** (Stage 1). Every later choice must trace back to the product, the audience or the conversion.
2. **Personality.** Three adjectives it is and three it is not; for each "is", write the visual decision that proves it.
3. **Choose an archetype — by elimination, not habit.** Read knowledge/archetypes.md. Shortlist three that fit product, audience and price point; pick one; record the two rejected and why. Then write what you will change from the archetype's defaults so the result is not its genre template. The corpus is biased toward centred heroes and blue atmospheric skies (knowledge/archetypes.md explains the bias); choosing them needs a product reason, not a corpus reason.
4. **Pull references with the database, then look at them.**
   ```bash
   python <skill dir>/scripts/refq.py find id~'^REF-0(02|11|14|22|24)$'   # an archetype's members: copy its query from knowledge/archetypes.md "Find the members"
   python <skill dir>/scripts/refq.py find hero.composition~<pattern> visual_assets.type~<asset>
   python <skill dir>/scripts/refq.py get REF-0XX signature_moves
   ```
   Open the 2–4 best matches (references-db/index.md lists image and tile paths) and write, per reference, the *principle* you take and the *surface* you will not copy. A reference is a teacher, not a template.
   **When the database has no close match** (the corpus is software and app pages only — no food, craft, hardware, print, hospitality or publishing): take principles from the corpus, and take surfaces from the brand's own world — its printed matter, packaging, signage, menus, labels, manuals, editorial conventions, the physical product. Describe those references in words in the direction doc and mark them "outside the verified corpus".
5. **Generate three concepts, then choose one.** Originality comes from a method, not a quota. Write three genuinely different concepts, each derived from a different source:
   - *the product's own mechanism* (Alder: every number carries its citation — the footnote becomes the visual system);
   - *the product's artefact or material* (a titanium ring's brushed metal; e-paper's matte grey; a receipt, a label, a ticket);
   - *the audience's world* (the bakery's chalkboard and order slips; the writer's manuscript margin);
   - *the constraint turned into style* (offline single file → a typeset, print-like page; no photos → type and rules as the picture);
   - *the promise as a place or metaphor* (focus = a train window; flow = air) — only when the metaphor is the product's, not the genre's.
   For each: one-line idea · the hero described as a picture · the signature move · how it is produced here (asset plan) · the risk. Choose by: fits the product truth, producible honestly in this environment, ownable (a competitor could not use it unchanged), legible on mobile. Record the two rejected concepts. A product-native mechanism or typographic device counts as the signature — it does not need a decorative non-UI extra. If no concept survives, the brief needs more product truth: ask, don't decorate.
6. **Set the systems** using the knowledge docs: typography.md (workhorse + voice face, sizes, licences), color-and-surfaces.md (field, ink, one dominant hue, accent budget, depth model), layout-and-composition.md (container, grid, spacing scale, rhythm plan), and the motion philosophy (killer-motion).
7. **Hero concept** from knowledge/hero-systems.md: composition type, dominant focal point, the fold, three headline candidates (knowledge/content-and-narrative.md).
8. **Page narrative**: section plan with each section's job, form and density. No run of three sections shares the same anatomy (COMP-003); density alternates on purpose; the page breaks its own grid once; the ending is designed, not a default CTA band.
9. **Asset plan**: invoke killer-visuals (or dispatch a specialist who invokes it) to decide how every important visual is produced and licensed, and what fidelity is honestly achievable.
10. **Default-signature check** (knowledge/anti-patterns.md): compare against the unguided default — warm off-white paper, display serif, tracked small-caps eyebrow on every section, 3-card grid, numbered steps, dark band, FAQ, CTA band, decorative blobs. Each shared trait needs a brief-specific reason.
11. **Self-repetition check**: skim earlier task records — the project's own docs/landing/TASK-RECORD.md history, any records the user points to, and `evolution/task-records/` when it has entries; if this direction repeats the previous project's archetype, palette and type, justify it or change it.

## Gate to Stage 3
- Every section of the template is filled with decisions, not adjectives.
- The signature exists and is producible (asset plan says how).
- If the direction departs from an existing identity or from the user's explicit instructions, confirm it with the user in one short message before building; otherwise proceed and record it.
