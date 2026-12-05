# Anti-pattern rules

Scope: the default-signature traits and decorative tropes that two unguided baseline runs produced for opposite briefs (RED R1-R10), plus the honesty gate against simulated functions and proofs. A trait is allowed when a brief fact justifies it; the defect is the unexamined default. The corpus behind the evidence is a curated, survivorship-biased sample of premium English software pages; counts describe that sample, not the web. Evidence citations of the form `study §n`, `OBS-...` and `T1..T9` resolve to `references-db/research/<domain>.md` (typography, layout, color-surfaces, content, engineering, hero, motion, assets). The RED traits are observed on n=2 runs, so they are hypotheses the skill applies, not base rates.

### ANTI-001 · Complete the default-signature check; every trait you share needs a brief-specific reason
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Compare the direction and the build with the unguided default and record each trait as absent or present with a brief fact that justifies it: T1 a display serif (Fraunces or a similar soft serif) over Inter or Figtree with a mono accent; T2 a warm off-white page field; T3 a tracked small-caps eyebrow above most section headings; T4 a 3-card feature grid numbered 01/02/03; T5 a numbered 3-step how-it-works; T6 a dark band, two-column FAQ and coloured final CTA band in that order; T7 decorative circles or blobs with no job; T8 an italic accent word with a squiggle underline; T9 a logo row set as plain serif words; T10 a hero of only rebuilt UI cards on a flat field.
- **When to apply:** Stage 2 before building, Stage 7 self-critique, and in review.
- **Why:** Both unguided baselines produced the same signature for opposite briefs (a premium AI SaaS and a playful consumer app): R1 to R10. Competent output with one taste is the failure the suite exists to prevent (rubric dimension 3 is "generic"). The traits are observed on n=2 runs, so each is allowed with a reason; the defect is the unexamined default.
- **Implementation:** Ten-row table in the direction `trait | present? | brief reason`. Machine hints: `fontsLoaded` lists a soft serif and Inter/Figtree together; computed body background in OKLCH has L at least 0.94, hue 70-95 and chroma 0.005-0.03; more than half the sections open with a letter-spaced uppercase element of 14 px or less above the H2 (TYPO-012); `headings` or cards contain 01/02/03.
- **Constraints:** A trait is allowed with a stated brief fact (a warm-editorial brief may use a serif on warm paper; a developer tool may use mono labels). An identity that already has the trait (BRAND-001) is a reason.
- **Anti-pattern:** Warm paper, a display serif and an eyebrow on every section for a payments product and for a children's app alike.
- **Validation:** The table has ten rows; every present trait cites a brief fact or BRAND-001; the reviewer confirms with the machine hints and the overview capture. A trait present without a reason is a finding; three or more without a reason fail the rule.
- **Evidence:** references-db/research/RED-baseline-observations.md R1-R10 · workflow/2-design-direction.md step 10 · SKILL.md red-flags table
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-005, BRAND-008 · related TYPO-001, COLOR-003, TYPO-012, COMP-003, ILLUS-002, ART-002, ANTI-002, ANTI-004, ANTI-005, REVIEW-003

### ANTI-002 · Avoid the default section skeleton
- **Priority:** AVOID
- **Scope:** universal
- **Instruction:** Do not ship the sequence hero, logo row, three feature cards, numbered steps, dark band, FAQ, CTA band because it is what landing pages look like. Take the order from the arc (SECT-001) and the audience's doubts (COPY-010). If five or more of the seven stations appear in that order, the direction names the brief fact that requires it.
- **When to apply:** Section planning and review.
- **Why:** R4, R5 and R6 repeated in both baselines; SECT-003's skeleton is a content-coverage checklist and is misused when read as a layout.
- **Implementation:** Write `n | job-question | form` for the page and compare with the seven stations: hero; logo row; 3-card grid; numbered steps; dark band; FAQ; CTA band.
- **Constraints:** Objection-driven pages legitimately have a FAQ and a final CTA. The trap is the unreflective whole sequence, 3-card numbered grids and numbered steps for a product with no sequence.
- **Anti-pattern:** "Three things, done carefully" as 01/02/03; "Point / Measure / Follow".
- **Validation:** Count the stations in order in the section list; five or more needs a recorded reason, otherwise a finding.
- **Evidence:** RED R4, R5, R6 · SECT-003 · references-db/research/installed-skills-survey.md (landing-page skill skeleton is cookie-cutter rhythm)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on SECT-001 · related SECT-003, COMP-003, ANTI-001, ANTI-004

### ANTI-003 · Avoid generic stock, clip-art and substitute imagery
- **Priority:** AVOID
- **Scope:** universal
- **Instruction:** Do not use stock photographs of people at laptops, corporate flat-people packs, emoji or mixed icon families as illustration, default 3D blobs, a gradient orb standing in for a 3D object, or an AI-sheen gradient mesh with no brand reason as the page's imagery. Use the product's own UI, supplied photography, authored SVG or CSS, a rendered object or typography, and disclose fidelity (ART-007).
- **When to apply:** Asset planning and review of every image.
- **Why:** The rubric's dimension 7 score-1 anchor is "placeholder, stock cliche, blobs, fake 3D, broken crops"; a stand-in presented as the real thing is a fake capability (ANTI-006).
- **Implementation:** Each image row in `assets/PROVENANCE.yaml` has an origin; classify every image in the capture as product, supplied, authored, rendered or typographic; icons from one family (ILLUS-001).
- **Constraints:** A playful brand may use a CC0 people pack as its deliberate medium (ILLUS-001); photography supplied by the user is not stock.
- **Anti-pattern:** A stock handshake; a gradient sphere behind a phone captioned as 3D; Lucide beside emoji.
- **Validation:** No provenance row is `stock-generic` without a direction reason; every image seen in QA-002 is classified; one icon family (grep).
- **Evidence:** review/rubric.md dimension 7 · RED R7, R10 · references-db/research/installed-skills-survey.md (no image generator installed)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on ART-001, IMG-004 · related ILLUS-001, ILLUS-002, ART-003, ART-007, ANTI-006

### ANTI-004 · Avoid the decorative-flourish tropes
- **Priority:** AVOID
- **Scope:** universal
- **Instruction:** Do not repeat these without a brief reason: an italic accent word with a hand-drawn or squiggle underline; gradient text on headlines; numbered 01/02/03 labels on every card or step; a pill eyebrow with a sparkle or emoji above every heading; a glow behind every card; the same rhetorical or typographic device on every section heading.
- **When to apply:** Heading and card styling; review.
- **Why:** R4 and R8; a device used on every section reads as a template (COMP-003, TYPO-012, COPY-012).
- **Implementation:** grep CSS for `background-clip: text`, `text-fill-color: transparent`, `wavy`; count `0[1-9]` labels in headings and cards; eyebrow count per TYPO-012.
- **Constraints:** One deliberate device on at most two headings with a reason is fine; a wavy underline can be a brand mark; numbering is right for a real sequence.
- **Anti-pattern:** "it *lives*." with a squiggle in the hero and the same italic on every H2.
- **Validation:** The greps are run and counted; a device on more than two headings, or numbering on non-sequential content, needs a recorded reason or is a finding.
- **Evidence:** RED R4, R5, R8 · TYPO-010, TYPO-012 · review/rubric.md taste criterion restraint
- **Confidence:** STRONG INFERENCE
- **Relations:** related TYPO-010, TYPO-012, COPY-012, ILLUS-002, ANTI-001, ANTI-002

### ANTI-005 · Avoid a hero made only of rebuilt UI cards on a flat field
- **Priority:** AVOID
- **Scope:** universal
- **Instruction:** Do not ship a hero whose only visual is the page's own UI components assembled into a card or dashboard on a flat or lightly tinted field. Add one owned element (an illustration, a rendered object, a directed photograph, an inline object in the headline, an oversized type move or a distinctive staged product) or choose the typographic archetype deliberately.
- **When to apply:** Hero concept and review of the fold capture.
- **Why:** Both baselines (R10) are UI cards on a flat field with no art-direction moment; rubric dimension 2 anchors a standard arrangement at 3 and a remembered image at 5. The causal claim rests on n=2 baselines against hand-picked references, so it is a hypothesis the skill applies.
- **Implementation:** List the hero's visual layers with origin (product UI, owned asset, type); at least one owned non-UI layer, or the direction names the TYPO-019 move.
- **Constraints:** A product whose real interface is distinctive may be the hero when it is staged (IMG-003) and real; the trap is the generic assembled card.
- **Anti-pattern:** A 560x600 UI card on the right, text on the left, flat field behind (BM-A).
- **Validation:** The hero's layer list shows one owned element with file, source and licence, or a TYPO-019 move; the reviewer names which layer is not UI.
- **Evidence:** RED R7, R10 · review/rubric.md dimensions 2, 7 · HERO-010 (merged into ART-002)
- **Confidence:** WEAK INFERENCE
- **Relations:** depends-on ART-002 · related BRAND-006, ANTI-003, ILLUS-002, HERO-003

### ANTI-006 · Never simulate a function, a proof or a capability the page does not have
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Every control, demo, badge, rating, logo, chat bubble, metric and screenshot on the page either works or is visibly a labelled sample. No link goes nowhere, no tab switches nothing, no "live" demo is a static image, no store badge points at an invented URL, no invented customer or number is presented as real, and no substitute asset (a gradient for a 3D object, a mock for a photograph) is passed off as the real thing. Gaps are disclosed in the report (ART-007).
- **When to apply:** Every build and review.
- **Why:** Tier 0 honesty. An agent can fill any gap with decoration; SKILL.md non-negotiable 3 forbids faking a capability or an asset; concept pages in the corpus carry invented counts and logos (COPY-007).
- **Implementation:** Placeholders carry `data-placeholder` and visible "Sample data" or "Placeholder" text; the completion report has a PLACEHOLDERS list with one row per item and its fidelity level. For a primary action with no backend, use an honest pattern (mailto/tel link, email-composing form, copy-to-clipboard order, print slip, a named third-party service, hours and location) from `knowledge/content-and-narrative.md` section 3b.
- **Constraints:** A labelled sample inside a mock is allowed (IMG-002); a link to a page that does not exist yet is allowed only as a disabled, labelled control.
- **Anti-pattern:** "Trusted by" logos of invented companies; a tab bar with one panel; a play button with no video.
- **Validation:** `deadLinks` empty and `unlabeledButtons` 0 in every run; `grep -n 'href="#"'` returns nothing; every `[role=tab]` switches content (INTERACT-004); every `[data-placeholder]` is listed in the report and visibly labelled; the COPY-007 table is complete.
- **Evidence:** SKILL.md non-negotiable 3 and red-flags table · RED R7, R9, R10 · COPY-007 · ART-007
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-007, ART-007 · related INTERACT-004, IMG-002, QA-005, A11Y-006, ANTI-003
