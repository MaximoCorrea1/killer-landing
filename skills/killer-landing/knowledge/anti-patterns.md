# Anti-patterns: the unguided default and the 2024-26 genre cluster
> **Read when:** writing the default-signature check (Stage 2 step 10), planning sections, styling headings, picking imagery, or reviewing a capture for "template" signals. **Rules:** ANTI-001..006 plus the catching IDs in each row. **Evidence:** references-db/research/synthesis.md sections c, h; references-db/research/RED-baseline-observations.md (R1-R12); references-db/research/hero.md section 7.

## Core idea
- The unguided agent (n=2 baselines: a premium AI SaaS and a playful consumer app; same model, no skill) is competent, not a strawman: specific voiced copy, contrast fine, working toggles (R12). It has one taste and applies it to every brief.
- A skill that enforces only hierarchy, contrast and spacing does not beat it. The defects are sameness, decoration instead of direction, one repeated anatomy, no owned picture, and QA that misses defects.
- A shared trait is a finding only when unexamined. Each present trait needs a brief-specific reason (ANTI-001). Evidence is n=2 for the baseline traits and survivorship-limited for corpus failures; formal blind scoring is pending.

## Decisions

### The unguided default signature (precisely)
| T | Trait | Observed in | Machine hint |
|---|---|---|---|
| T1 | Display serif (Fraunces or similar) over Inter or Figtree, plus a mono accent | BM-A Fraunces + Inter + JetBrains Mono; BM-C Fraunces + Figtree (R1) | `fontsLoaded` lists a soft serif with Inter/Figtree |
| T2 | Warm tinted off-white field (#F6F4EE, #FFF5E6; OKLCH C .008-.023, H 78-91) | both, for opposite briefs (R2) | body background OKLCH L at least .94, H 70-95, C .005-.03 |
| T3 | Tracked small-caps eyebrow, short serif H2, body, block: on every section | both (R3) | more than half the sections open with an uppercase letter-spaced element of 14 px or less (TYPO-012) |
| T4 | 3-card feature grid numbered 01/02/03 | "Three things, done carefully"; "Point / Measure / Follow" (R4) | `0[1-9]` in headings or cards |
| T5 | Numbered 3-step how-it-works | both (R5) | same |
| T6 | Dark band, two-column FAQ, coloured final CTA band, in that order | both (R6) | section list |
| T7 | Decorative circles or blobs with no job | BM-C lavender and peach discs (R7) | graphic with no stated job |
| T8 | Italic accent word with a hand-drawn squiggle underline | BM-C "it *lives*." (R8) | grep `wavy`, italic spans in headings |
| T9 | Logo row set as plain serif words | BM-A "Stripe HubSpot Snowflake" (R9) | text-only logo strip |
| T10 | Hero of only rebuilt UI cards on a flat field, entirely inside the fold, no photograph, texture, 3D or illustration system (R10) | both | hero layer list has no owned non-UI layer |

Around the traits: left-aligned split hero; constant section gaps (CV 0.04-0.10); no grid break; desktop horizontal overflow missed by its own QA (BM-C scrollWidth 1469 at 1440, R11).

### When a shared trait is legitimate
- A brief fact justifies it: a warm-editorial brief may use a serif on warm paper; a developer tool may use mono labels; a real sequence deserves numbers; objection-driven pages legitimately have an FAQ and final CTA (ANTI-002).
- An existing strong identity that already has the trait is a reason, and in REFINE mode that identity outranks this file (BRAND-001). Keep it and elevate around it.
- One deliberate device on at most two headings, with a reason, is fine (ANTI-004).
- Three or more present traits with no reason fail ANTI-001.

## Anti-patterns, ranked
Ranked by frequency in the baselines and corpus failures, cost (conversion, legibility, trust, recall) and certainty. Columns: looks like | why it fails | instead | catching rule.

| # | Looks like | Why it fails | Instead | Rules |
|---|---|---|---|---|
| 1 | One direction (field, type pair, anatomy) for every brief | The page is the model's taste, not the product's (R1-R3) | Archetype by elimination with a rejected alternative | ANTI-001, BRAND-005, ART-001, TYPO-001, COLOR-003 |
| 2 | Headline or sub on atmosphere under the contrast bar | 9 of 11 light-text heroes under 4.5:1 at the median; the sub always lower than its H1; 029 line 3 worst 1.35:1 | Value zones, dark ink, local scrim; per-line worst decile | A11Y-002, COLOR-007, HERO-012 |
| 3 | One section anatomy beyond three sections | Habituation (Cap x7, Tripsy x9, both baselines) | Vary form, flip the field, interrupt with a statement or scene | COMP-003, COMP-006, SECT-002, ANTI-002 |
| 4 | Voids, content hidden by default, pinned runways with no fallback | Broken first paint; 6 of 18 captures hold 700+ px blanks; Cluely CTA inline `opacity:0` | Armed reveals, static fallback, designed idle states | MOTION-001, MOTION-011, QA-004 |
| 5 | Decoration with no job (pastel circles, faint grids and beams, blobs) | Noise; signals "generated" (R7) | Name the job or remove it | ILLUS-002, ILLUS-004, ANTI-004 |
| 6 | Fabricated proof: round numbers ($3,050.00, 42 %, 10X), fake logos, stock faces, unsourced "#1" | Unverifiable; lowers trust in everything else | Real proof, labelled sample data, a human artefact (founder memo) | COPY-007, COPY-006, ANTI-006 |
| 7 | Mixed asset mediums (anime cloud over a clean sans UI, glossy 3D beside flat discs) | Reads as stock assembly | One medium, one light | ART-003, ILLUS-001, ANTI-003 |
| 8 | Glass, pill nav, sky as house style with no reason | The most crowded cluster (15 of 28 sky; 14 of 28 pill) | Reason-gated use with fallbacks | ART-004, SURF-005, NAV-001 |
| 9 | Flat hierarchy (H1 about H2) or numerals larger than the headline | No first fixation (014 54 vs 43 px; 033 numerals taller) | One dominant mass; weight and space if the ratio is small | HERO-003, COMP-001, TYPO-003 |
| 10 | Hero fully inside the fold, nothing crossing | A closed rectangle, no continuation cue | Peek the stage 30-45 %; one crossing element | HERO-006, COMP-004, ANTI-005 |
| 11 | No hero CTA, competing CTAs, "Learn more" repeated | Lost path; split decision (012 has 13 labels) | One dominant primary, second lighter, same label repeated | HERO-008, COPY-003, COPY-004, HERO-005 |
| 12 | Grey follow-up or quiet line under its size's contrast | The quiet half fails and is skipped (010 3.85:1 at 20 px; 011 about 3.0:1) | At least 24 px and 3:1, or 4.5:1 below | TYPO-009, A11Y-002 |
| 13 | A serif or italic accent used once and dropped; italic word with squiggle | Inconsistent voice; the AI-template tell (008; R8) | Carry the voice as a system, or drop it | TYPO-010, TYPO-001, ANTI-004 |
| 14 | Mobile as scaling; horizontal overflow; report FLAGS ignored | Zoomed-out desktop; BM-C overflowed and its QA missed it (R11) | Re-authored states, overflow gate, FLAGS cleared | RESP-006, TYPO-018, QA-001, QA-003 |
| 15 | Constant section gaps with no beat | Metronome (baselines CV 0.04-0.10) | Token plus chapter beat; change of form is the real discriminator | SPACE-001, SPACE-002 |
| 16 | Template copy: "Make Your [noun] Fast and Secure, with [Brand]", "reimagined", era openers, negation triples, one rhetorical device on every H2 | Fits any brand; AI tell | Concrete sub, claim H2s, devices rationed | COPY-001, COPY-009, COPY-012, COPY-013 |
| 17 | System fallback font shown instead of the intended face | Wide, heavy, off-brand (003 cause UNKNOWN; 014 UNRESOLVED) | Verify computed families; metric-matched fallback | TYPO-020 |
| 18 | Logos as plain serif words or invented wordmarks | Weakest proof device (R9; 028) | Real logos with permission, or no strip | COPY-007, ANTI-006 |
| 19 | Eyebrow on every section as the anatomy | Uniform rhythm (R3); 015 is the one counter-example (voiced mono system) | A voiced eyebrow as a system in one chapter, or none | TYPO-012, ANTI-001 |
| 20 | Gradient text, thin white headlines with glow, glow to rescue contrast | Contrast failure disguised as style (027, 029; 011 final CTA glow about 2:1) | Ink on pale, deeper lane, scrim; glow only from a source | A11Y-002, SHADOW-005, ANTI-004 |
| 21 | Stock people, clip-art packs, emoji or mixed icon families, gradient orb as "3D" | A stand-in passed off as real; rubric dimension 7 floor | Product UI, supplied photos, authored SVG/CSS, rendered object; disclose fidelity | ANTI-003, ILLUS-001, ART-007 |
| 22 | A simulated function: dead links, a tab bar with one panel, a play button with no video, an invented store URL | Honesty breach (tier 0) | Works, or visibly labelled sample or disabled | ANTI-006, INTERACT-004 |

## Trend versus principle
The corpus is one 2024-26 snapshot with no dated series; shelf life is judged from mechanism and prevalence (WEAK). Keep the durable principle, gate the costume.

| Trend (corpus count) | Durable principle underneath | Use when | Avoid when |
|---|---|---|---|
| Atmospheric sky (15 of 28) | Depth by image plane; value zones; saturate the peak, release below | The sky is the story and a ramp exists | Payments, infrastructure; no owned asset |
| Glass cards, double stroke (alpha .14-.30 + rim) | Lift the action to the highest value | Over a real image plane, opaque fallback | Default for every card; over flat fields |
| Floating widgets, fanned cards | Show the product's own output, staged | Widgets are real outputs (016, 3-12 degrees) | One big screen; invented data |
| Centred stack (24 of 28) | A short claim in one fixation; stage cut by the fold | Headline about 7 words or fewer, wide UI proof | Long copy, object-led, long-word languages (GENERAL) |
| Two-tone headline (11 of 18) | Separate claim from payoff in one face | Quiet line passes A11Y-002 | Small text; stacked with gradient text |
| Pill nav (14 of 28) | Persistent, low-weight nav with a mirrored CTA | Short link list on a calm field, separated by an edge | Many destinations; busy atmosphere |
| macOS-window product frame (5) | A framed, labelled screen is legible | Desktop product; wallpaper carries meaning (004) | Mobile-first product; generic wallpaper |
| Period-terminated headlines (11 of 18) | Declarative calm | Calm voice, concrete sentences | Every heading by default |
| Mono eyebrows (3 strong) | Third texture at no size cost | Developer audience; meta only | Consumer or warm briefs; every section |
| Serif accent in a sans page | A second voice carried as a system | Human, editorial or craft voice, carried | Used once and dropped |
| Dark chapter on a light page | Field flip as chapter marker | The trust story or finale; at most 3 flips | Decoration |
| Inline glyph or object in the headline | Replace a word with its object | The brand owns a sprite or mascot (TYPO-024) | Borrowed from a pack |
| Bento grid (6 pages) | One grid unit recombined | Many features of mixed importance | Features of equal weight: use a list |
| Large radii (25 of 28 cards 20-32 px) | One radius family keyed to size | Product UI itself rounded | A sharp or technical brand |

## How it changes by archetype
| Archetype | Which "defaults" are not defects there |
|---|---|
| Editorial Luxury, Documentary | Warm field and serif are the point. The defect of the unguided default is the costume without the substance: no asymmetry, no owned typographic gesture, no plates or drawn depictions. Photography is one form of plate: the photo-free form of Editorial Luxury (typographic plates) is valid |
| Typeset / Printed Ephemera | Paper field, rules, mono columns and ornament are the system; the defect is the costume without a printed-format logic (sepia and a typewriter face on a product with no menu, label or receipt) or invented prices and receipts (ANTI-006) |
| Technical Blueprint, Night Stage, Swiss | Mono labels and hairline grids are the system; the defect is a grid with no job |
| Sky and Glass, Scene as Place | Sky and glass only with a story reason and fallbacks |
| Playful World, Playful Maximalist | Numbering, mascots, stickers and decoration are legitimate if they form one system (ILLUS-003); the defect is confetti with no grid |
| Quiet Product Stage | The rebuilt-UI hero (T10) is allowed when staged, real and carried by one owned move (ANTI-005) |

## Failure modes
| Failure | Fix |
|---|---|
| Passing the check by listing every trait as "justified" with a generic reason | The reason must be a brief fact or BRAND-001; the reviewer confirms with the machine hints |
| Swapping one default for another (Fraunces for a different soft serif, same anatomy) | Change direction and anatomy, not the font name |
| Removing a trait and leaving no signature | BRAND-006 and ART-002: name the owned move that replaces it |

## Checks
- Ten-row table `trait | present? | brief reason` in the direction (ANTI-001); three or more reasonless traits fail.
- Section list compared with the seven stations hero, logo row, 3-card grid, numbered steps, dark band, FAQ, CTA band; five or more in order needs a recorded reason (ANTI-002).
- Greps for `background-clip: text`, `text-fill-color: transparent`, `wavy`, `0[1-9]` labels; eyebrow count (ANTI-004, TYPO-012).
- Hero layer list names one owned non-UI layer (ANTI-005); provenance has no `stock-generic` row without a reason (ANTI-003).
- `report.json`: `deadLinks` empty, `unlabeledButtons` 0, `horizontalOverflow` false at all four captures, FLAGS clear (ANTI-006, RESP-006, QA-003).
