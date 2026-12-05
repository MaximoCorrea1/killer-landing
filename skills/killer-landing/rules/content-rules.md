# Content, conversion and narrative rules (COPY, SECT)

Scope: the words (H1, sub, CTA labels, proof, objections, pricing, voice) and the story (arc, section jobs, length, order, endings) of a landing page; layout, type and imagery of these elements live in their own rule files. Source study: `references-db/research/content.md` (section numbers cited as "study §n"); other `study §n`, `A1..A6 principle n`, `T1..T9` and `OBS-...` citations in `Evidence:` resolve to `references-db/research/<domain>.md` (`typography`, `layout`, `color-surfaces`, `content`, `engineering`, `hero`, `motion`, `assets`). Skills are reused by reference: `marketing-skills:copywriting` and `marketing-skills:cro`; the rules add placement logic and checkable validations. Corpus caveat: the corpus is a curated, survivorship-biased sample of premium English software pages (centred, blue, glassy); counts describe that sample, not the web, and no rule is a law because "most" of the sample does it. Number kinds: `observed` (measured on named REFs), `baseline` (safe default), `contextual` (adjust by condition). Capture facts come from `scripts/capture.py` (`report.json` fields, flags `--reduced-motion`, `--no-js`, `--dark`, `--forced-colors`).

Absorbed (survivor keeps the points, evidence appended): HERO-009 → COPY-005 (one line of proof by the primary button) · IMG-008 → COPY-007 (invented people, logos and proof) · ART-006 → SECT-008 (final band echoes the hero) · SPACE-003 → SECT-003 (page length).

---

## COPY: words, actions, proof

### COPY-001 · The H1 names the thing and passes the swap test
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Write an H1 that states the category or the outcome in the product's own nouns, and that stops working if the brand name is removed and a competitor's is pasted in.
- **When to apply:** Every landing page, before layout.
- **Why:** The first 5 seconds decide whether the page is understood (cro SKILL L38-41). Corpus: 13 of 17 live subs and most H1s name a concrete object; the failures (001 "Software for business, reimagined.", concept 019/031 template headline shared by two brands, OBS-031-010) are exactly the lines a competitor could sign. Curated sample, not a base rate.
- **Implementation:** Draft 5 candidates, one per formula in study §2 (two-beat pair, literal category, metaphor + literal sub, outcome with resolved verb, inline object). Keep 2-10 words (observed median 4, range 2-10). Remove the brand, read it against a competitor. If it survives only with a differentiator you lack, write `[NEED: differentiator]` in the copy-brief, not filler.
- **Constraints:** Editorial or story pages (REF-005 "conversation design") may open with a chapter title if the page has no conversion goal and says so in the copy-brief. A metaphor H1 (010, 015) is allowed only with a literal sub (COPY-002). A 1-word statement is allowed for a type-as-image hero (TYPO-019).
- **Anti-pattern:** "Make Your Business Payment Fast and Secure, with Gabrun"; "The product team's secret weapon, Meet Monopol!"; "[Product], reimagined."
- **Validation:** Agent-runnable (study section 15, "COPY-001 swap-test procedure"): (1) extract H1 and sub text; (2) word count of the H1 is 2-10 (1 word is allowed for a type-as-image hero, TYPO-019); (3) remove the brand tokens listed in the copy-brief, then the remainder must contain at least one category or job noun from the brief's Step 0 product facts (string match), and must not match the generic regex `reimagin|redefin|the future of|all-in-one|powerful|seamless|next-gen|solution` unless a brief noun is also present; (4) write the H1 with the brand replaced by `[COMPETITOR]` and answer in the report: names category (yes/no), names job (yes/no), carries a differentiator from the brief (yes/no); pass = first two yes. Line counts are owned by TYPO-005. A human 5-second read is an optional extra, not a gate.
- **Evidence:** REF-002, 003, 004, 014, 016, 017 (specific) vs REF-001, 019, 031, 033 (generic); OBS-031-010, OBS-033-CO-1; study §2; skill:marketing-skills:copywriting SKILL L113 (swap test)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-013, BRAND-003 · related TYPO-005, COPY-002

### COPY-002 · The sub carries the mechanism; the H1 carries the voice
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Write the sub as one sentence (12-25 words) that contains at least one concrete noun, number, platform or named integration. If the H1 is figurative, the sub must be literal.
- **When to apply:** Any hero with a sub (17 of 18 live pages have one).
- **Why:** The literal sub lets the H1 be short and voiced. The four vague subs (001, 007, 010, 012) are the same pages flagged as generic; REF-024's sub ("scans your Gmail or iCloud inbox, finds every subscription you're paying for, and tells you which ones to cut") is the best in the corpus because it names inputs, action and decision.
- **Implementation:** Pattern: `[Product] [verb] your [named input], [verb] [named output], and [decision/outcome].` Names beat adjectives: SSO, role-based access, audit logs (002); macOS Dock layouts (016); Gmail, iCloud (024).
- **Constraints:** Micro-taglines under 10 words are valid when the H1 is already literal (006 "two habits. one simple tracker", 015). A sub of up to 32 words is acceptable when it is two short sentences of problem then product (011), never one run-on.
- **Anti-pattern:** "Make sense of everything with powerful tools"; "Our engineers streamline customized solutions to make your business work better, faster" (001); a sub that ends in a trailing pile-on ("...ensuring nothing slips through the cracks").
- **Validation:** Count words (pass 12-25 unless a declared micro-tagline). Count concrete tokens (proper noun, number, platform, file type, feature noun): pass at 1 or more. Fail if the sentence contains a ban-list phrase (COPY-013 grep).
- **Evidence:** REF-002, 016, 024 (strong) vs REF-001, 007, 010, 012, 032 (vague); OBS-032-CO-1; study §3; skill:marketing-skills:copywriting ai-tells (trailing pile-on) · the classification of the 17 subs is the author's; the REF IDs are listed so it can be re-judged
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-001 · related COPY-013

### COPY-003 · One primary action, one label, repeated verbatim
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Define one primary action and give it one label that appears identically in the nav, the hero, after the proof climax and in the final band. A secondary action, if present, has a different job and a visibly quieter style.
- **When to apply:** Every page with a conversion goal.
- **Why:** A learned target reduces decision cost (cro skill). Priority note: downgraded from MUST in research-review-1 (F14) because the count is 8 of 16 closers, half of a curated sample; the mechanism comes from the cro skill. Observed, not a base rate: at least 8 of the 16 closing CTAs repeat the hero label exactly (002, 003, 007, 008, 009, 010, 016, 018); the pages that split attention are flagged: 017 (three sign-up methods plus three nav CTAs, "crowded"), 012 (about 13 labels, "Learn more" x6), 004 (primary paler than the nav button, "muddy hierarchy").
- **Implementation:** Secondary jobs seen in the corpus: explore ("See how it works", 003), sales assist ("Book a demo", 012), community ("star on github", 018), risk reversal as a link ("14-day money-back guarantee", 016). Style: primary filled (dark or brand), secondary ghost/outlined, same height and radius.
- **Constraints:** Platform variants may change the label ("Download for Mac" / "Download for Windows"). Event or editorial pages may replace the button with an explicit next step (023 "Vote for your city", 005 "Any thoughts?"). Two equal hero buttons are acceptable only when the product has two real entry modes and the copy-brief says so.
- **Anti-pattern:** Three different primary labels on one page (nav "Sign up", hero "Get started", close "Try it free"); a row of competing hero buttons (017: three sign-up methods plus three nav CTAs).
- **Validation:** DOM, inline (no script ships): `const t=q=>[...q].map(e=>e.textContent.trim().toLowerCase()).filter(Boolean), all=[...document.querySelectorAll('a,button')].filter(e=>!e.closest('header,nav')), k=Math.ceil(all.length/4), nav=t(document.querySelectorAll('header a,header button,nav a,nav button')), hero=t(all.slice(0,k)), end=t(all.slice(-k)); [...new Set(nav.filter(x=>hero.includes(x)&&end.includes(x)))]`. Pass: exactly one label is common to the nav, the hero (first 25 % of body links) and the final band (last 25 %); platform-name variants of it count as one. Fail: none, or two unrelated labels. Then count filled buttons in each viewport capture: at most one dominant (HERO-008).
- **Evidence:** REF-002 (OBS-002-028), 007 (OBS-007-002), 008 (OBS-008-034), 009 (OBS-009-031), 010 (OBS-010-031); weakness notes REF-004, 012, 017; study §4; skill:marketing-skills:cro SKILL L62-74
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on SECT-008 · related HERO-008, NAV-002, COPY-004

### COPY-004 · CTA labels are verb plus object; generic labels are avoided
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Label every button with an action verb plus what the click gets, the platform, or the outcome (2-5 words, baseline). The MUST is the ban: never ship Submit, Learn More, Click Here or Download Now as a primary label. Treat "Get Started" as AVOID unless nothing more specific is true.
- **When to apply:** All buttons, especially hero primary and form submits.
- **Why:** The platform or object in the label pre-qualifies the click ("Email me the Mac link" pre-empts the Windows visitor, 003; "Download free for Linux", 004). Observed: 14 of 16 live hero primaries are a verb plus a named object, platform or method; the generic ones are 015 "Get Started" and 006 "Download Now" (saved by the App Store badge beside it). The copywriting skill bans the generic set (SKILL L192-195); the building-landing-home skill uses "Get Started" (installed-skills-survey L173), so this rule resolves the conflict in favour of specificity. Curated sample, not a base rate.
- **Implementation:** Formula `[Verb] + [what they get] + [qualifier]`: "Get Dockset", "Download for Mac", "Request early access", "Connect my app". First-person labels ("Email me the Mac link", "Connect my app") are valid for access or task entries (003, 011).
- **Constraints:** A submit button inside a form may say "Send" only when the form is one field and the heading above names the outcome. A secondary link may say "Learn more about 3D" if the object is named (012).
- **Anti-pattern:** "Submit", "Learn more" (x6, 012), "Click here", "Get Started" as the only hero button.
- **Validation:** Grep labels for `^(submit|learn more|click here|download now)$` (case-insensitive): 0 as primary. `get started` or `sign up` as the primary label needs a written reason. Label length 2-5 words (baseline; observed median 3).
- **Evidence:** REF-003, 004, 008, 010, 011, 016 (specific); REF-012 (13 labels), 015 (generic); skill:marketing-skills:copywriting SKILL L192-211
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-003 · conflicts-with skill:building-landing-home "Get Started" (resolution: specific verb plus object wins)

### COPY-005 · Put one line of proof or risk answer within 60 px of the primary button
- **Priority:** SHOULD
- **Scope:** context: a hero or final-band primary action
- **Instruction:** Place exactly one line directly beneath the primary button in the hero and the final band: risk-reversal microcopy (price, trial length, "no card", guarantee, platform or requirement), a real rating or count, or an award strip. Use only facts the brief supplies, or clearly labelled sample data.
- **When to apply:** Any hero or final-band primary action: paid, trial, install, sign-up or other commitment.
- **Why:** Doubt peaks at the click. Observed distances: REF-024 microcopy 15 px under the badges ("7-day free trial - No bank account needed", OBS-024-005); REF-023 first proof row 29 px under the button (OBS-023-CO-1, PIL measured); REF-016 price and guarantee at y 720-758 under the CTA (OBS-016-006); REF-013 rating line directly under the badge (OBS-013-005); 017 "No credit card required"; 011 "7 days free, no card"; BM-A "14 days free. No card. Setup in about 10 minutes." 9 of 18 live pages carry a one-line qualifier under the CTA (003, 004, 007, 010, 011, 013, 016, 017, 018) and 2 more an award or rating strip in that slot (006, 014); A6 places proof 15-40 px below the button (024, 023). Invented round numbers ($3,050.00, 42 %, 10X) prove nothing. The placement counts come from a small curated sample; the conversion effect is a general recommendation.
- **Implementation:** `<p class="cta-note">14 days free. No card.</p>` at 13-15 px (observed), 8-16 px margin-top (baseline), muted but at least 4.5:1. State only what the brief supplies. An award or rating strip (006, 014) is a valid form of the line: one strip, not a row of laurels. Margin and size are observed values, not limits other than the 60 px.
- **Constraints:** Skip when there is no cost or commitment (a download-only free tool whose label already says "free"). Do not stack three claims (negation list, COPY-013). If no real proof exists, say what is true (price, trial length, platform) rather than invent a count.
- **Anti-pattern:** Risk copy in the footer only; "No credit card. No contract. No commitment." (negation list). A logo strip of generic names in serif type as the only proof (baseline A); a four-badge row with made-up numbers.
- **Validation:** In the fold capture of each viewport: exactly one proof or qualifier line; the distance from the primary button's bottom edge to the first line of the note is 60 px or less (observed 15-45 px, measured on the crop); the note has a `contrast[]` entry with `fail` false (4.5:1, A11Y-002); every number traces to the brief or is labelled "sample data".
- **Evidence:** REF-024 (OBS-024-005), REF-023 (OBS-023-CO-1), REF-016 (OBS-016-006), REF-013 (OBS-013-005); BM-A NOTES; skill:marketing-skills:cro SKILL L83-103 · hero.md Table 3 modifiers · OBS-013-HE-1 · OBS-023-HE-1 · A6 principle 5 · RED R9, R12
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-003 · supports COPY-007, COPY-014

### COPY-006 · Proof appears where doubt arises, scaled to what exists
- **Priority:** SHOULD
- **Scope:** universal (types are contextual)
- **Instruction:** Put the strongest real proof inside the first viewport or directly under the hero, and scale it to what the brief supplies: awards and ratings, customer or integration logos, a count, three named quotes, a founder note, or product output with specific data.
- **When to apply:** Every page; choose the type by what exists.
- **Why:** At least 8 of 18 pages place a proof or risk element inside the first viewport (004, 006, 007, 011, 013, 014, 016, 018) and a proof strip is the second section on 8 of 18 (6 logo walls, 2 awards: study §6). Proof by output beats logos where the product is visual (A4 principle 7: 015 templates, 017 mock recaps). Pre-proof products substitute a human artefact (009 founder memo; 016 first-person note; 018 honest sample disclosure). Priority is SHOULD: placement rests on 8 of 18 curated pages; the honesty half is COPY-007 (MUST).
- **Implementation:** Ladder: (1) hero chip or line under the button, one line; (2) strip under the hero; (3) product output with specific mock data labelled as sample; (4) 3 named quotes with source (and date if available); (5) late security/compliance band when data trust is the objection. A few honest quotes beat a laurel wall: 006 stacks 2 large + 9 micro laurels + press before explaining the product (OBS-006-008, -010) and is flagged overloaded.
- **Constraints:** If no proof exists, do not fabricate: use `[NEED: proof]`, a human artefact, or specific product output (SECT-007). Concepts and benchmarks must label placeholders.
- **Anti-pattern:** A "10K+ already subscribed" chip with no source (032); a logo row of fictional names (028); proof placed only at the bottom.
- **Validation:** The fold capture contains at least one proof or risk element when proof exists in the brief. Every proof item traces to a brief fact or carries a "sample" label (COPY-007 check).
- **Evidence:** REF-004, 006, 007, 011, 013, 014, 016, 018 (hero proof); REF-009, 016, 018 (human artefact); A4 principle 7; A5 principle 10; A6 principle 5; study §5
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-007 · related SECT-007, COPY-005

### COPY-007 · Never invent a fact; label samples; flag gaps
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Use only facts the brief supplies for numbers, customers, logos, ratings, awards, quotes, prices and security claims. Mark gaps as `[NEED: ...]` in the copy-brief; label illustrative mock data as sample on the page. Do not invent customer logos, testimonials, avatars or stock faces posing as customers, ratings or user counts, and do not use photography that implies endorsement (licence note in IMG-004); if nothing is supplied, use a labelled sample, a human artefact, or omit the section.
- **When to apply:** Every page, especially concepts and benchmark builds.
- **Why:** Invented round numbers are the commonest concept-page defect (019 "+10,000 users", 033 "10X", "42%", "More than 20,000 users already joined!", 028 fictional logo wordmarks). The baselines show the standard: BM-A uses only supplied facts and labels "Sample data"; REF-018 footer discloses "the bots, chats and numbers shown on this page are samples." Avatars are never essential in the corpus (0 of 6) and logo walls only half (3 of 7); proof devices that are real (named people REF-010, App Store laurels REF-006, a founder letter REF-009) outperform placeholders; Pexels forbids implying endorsement by identifiable people (read in the research pass, not re-verified); third-party marks belong to their owners. Grade note: Observed defects and the baseline's discipline are measured; the rule's scope is a general recommendation. Curated sample, not a base rate.
- **Implementation:** On-page label near any mock UI: `<small>Sample data</small>` or a footer sentence. For testimonials without real quotes, show none and say so in the build notes. If nothing is supplied, replace a logo row with a human artefact (founder note, plain-language pricing: A5 principle 10) or omit it; a placeholder that must stay is marked `data-placeholder` and listed in the report (ART-007).
- **Constraints:** Brief-supplied quotes may be shown with the supplier's attribution; if the brief calls them fictional, say so in the footer (BM-A: "Sample data and quotes on this page are fictional."). Initial avatars inside an HTML mock are fine when the mock is labelled sample (IMG-002).
- **Anti-pattern:** Round numbers with no source; an unsourced rank ("#1", 008); borrowed brand logos; invented user counts. A "Trusted by" row of invented company names; stock faces captioned with invented quotes.
- **Validation:** List every digit-bearing claim, logo, quote and rating: each row points to the brief line or carries the visible `Sample data` label (pass = 100 %); `grep -rn data-placeholder` hits are all listed in the report. A miss caps rubric dimension 13 at 2 (REVIEW-003).
- **Evidence:** REF-019, 030, 033 (invented), REF-018 footer (OBS-018-033), BM-A NOTES; skill:marketing-skills:copywriting SKILL L61-70 ("Claims Must Be Supportable") · assets.md s.1 (essential counts) · A5 principle 10 · Pexels licence (assets.md s.8) · A6 trend 3
- **Confidence:** VERIFIED
- **Relations:** depends-on BRAND-003 · supports COPY-006, SECT-007 · overrides any instruction to make the page look credible

### COPY-008 · Turn features into outcomes with a mechanism line and a proof object
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** For each feature section, write the H2 as the outcome in the user's moment, put the mechanism in one sentence beneath, and show one proof object (mock UI with specific data, an example command, a real output) instead of an adjective.
- **When to apply:** Every feature, bento cell, tab and card.
- **Why:** The corpus's best feature lines state the end state: "Works while you sleep." (011), "Stop recording. The link is already copied." (004), "Hold fn + Control. Say what you want." (003), "You forgot you had them. Your inbox didn't." (026). Their sections attach specific objects: $96,000 and 1,200 leads (002), "Put my app live" (003), "Q2 Hiring Review" (017).
- **Implementation:** Recipe (study §9): feature in product nouns -> who feels it, when -> outcome in the user's words -> one mechanism sentence -> one proof object. A tag-over-benefit heading (014: "Plan Smarter" over "Sync with Your Calendar") is a valid compact form.
- **Constraints:** Technical or developer pages (010) may stay literal ("Clipboard history") if the line is short and dry. Do not invent outcomes the product cannot deliver.
- **Anti-pattern:** "Powerful tools for seamless workflows"; "All-in-one" with no list; a card with title + two vague lines + stock icon.
- **Validation:** For each feature section: the H2 contains a verb or an end state; the supporting sentence contains one concrete noun; a proof object is present. Pass at 100 % of feature sections.
- **Evidence:** REF-002, 003, 004, 011, 014, 017, 026; study §9
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-001, COPY-009

### COPY-009 · Section headings are claims; the H2 chain reads as the story
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Write every non-utility H2 as a claim or outcome, not a label, and check that the H2s read in sequence summarize the page.
- **When to apply:** Every page; utility headings (Pricing, FAQ, Footer links) may be plain.
- **Why:** Heading grammar is the corpus's strongest repeated device: one H2 size, period-terminated sentences (A1 principle 2; OBS-002-013, -031; OBS-011-012; OBS-018-017). The weak counter-case is label headings in REF-006 ("Features", "What makes us stand out", "Frequently Asked Questions") and BM-A "Before you start.", which spend a heading on nothing.
- **Implementation:** Extract H2s into a list; read them aloud as a paragraph. Each H2 answers one doubt (SECT-002). Example chain (BM-A without edits): "The analyst you would hire if you could afford one" -> numbers in five tabs -> every number cited -> ask in Slack -> live in ten minutes -> built to be checked.
- **Constraints:** Keep FAQ and Pricing plain if the section is a utility. Apply COPY-012 to avoid making every claim the same rhetorical shape.
- **Anti-pattern:** Eyebrow + generic H2 ("Features") + paragraph on every section (RED R3, R4).
- **Validation:** List all H2s; at least 80 % are claim/outcome sentences (contain a verb or an end state); the list read alone yields a coherent argument (reviewer judgment, recorded).
- **Evidence:** REF-002, 004, 011, 017 (claims) vs REF-006 (labels); RED R3, R4; A1 principle 2; study §13 T9
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on SECT-002 · conflicts-with COPY-012 (resolution: every H2 is a claim, the rhetorical shape varies)

### COPY-010 · Map the top objections and answer each where it arises
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** In the copy-brief list the 3-5 doubts for this audience (price, trust/security, switching cost, skill, platform, "is it real") and place one answer for each in a named location.
- **When to apply:** Every page, at the section-planning step.
- **Why:** Corpus placements: price and guarantee at the first button (016), platform in the CTA label (003, 004), security band mid-page (002 dark band, 004 seals, 013 HIPAA/SOC 2), switching offer late ("Import from Loom", "Import from TripIt"), skill and process objections in the FAQ directly before the final CTA (SECT-004), a human escape hatch (003 "BOOK A FOUNDER CALL").
- **Implementation:** Table in the copy-brief: objection | evidence available | location (hero microcopy / feature section / pricing / FAQ / footer). Put the biggest doubt nearest the first ask.
- **Constraints:** Do not answer an objection the audience does not have; do not add a security band without security facts.
- **Anti-pattern:** An FAQ of marketing re-statements; 17 rows with none of the real doubts; "Is it secure? Yes, security is our priority."
- **Validation:** Copy-brief objection table exists; every listed objection maps to an element on the page (grep or DOM); FAQ question set (if present) includes the top two objections.
- **Evidence:** REF-003 (FAQ "Do I need to know how to code?"), 004, 014, 016, 009; BM-A FAQ ("How do I know a number is right?"); study §10; skill:marketing-skills:cro SKILL L94-103
- **Confidence:** STRONG INFERENCE
- **Relations:** supports SECT-004

### COPY-011 · Present pricing as a short decision: at most 3 tiers, one highlight, plain headline
- **Priority:** SHOULD
- **Scope:** context: the brief supplies prices
- **Instruction:** Show at most 3 plans with the price numeral as the largest element, mark the recommended tier by inversion, border or chip (never a new hue), add a period toggle with an explicit discount chip only if annual pricing exists, and head the section with a plain statement of the offer.
- **When to apply:** 6 of 18 pages have pricing (003, 004, 007, 009, 011, 018); apply when the brief includes prices.
- **Why:** 5 of 6 pricing pages use a monthly/yearly toggle, 4 of those carry a chip ("SAVE UP TO 33%", "Save 33 %", "2 months free"); the recommended tier is marked on 4 of 6 by inversion/gradient/chip (003, 011, 007, 004); 018 marks none and is flagged ("identical white pills, no recommended tier"). Price numerals sit at 44-56 px (observed). 009's one-sentence pricing with a competitor fee comparison (1% vs 20%) is the early-stage alternative. Curated sample, not a base rate.
- **Implementation:** Headline types: "Simple pricing." (003), "Every module on every plan. Pick the size that fits." (011), "start free. add dusk cloud..." (018). Cards 360-430 px wide with equal height; the highlighted card inverts (dark fill or gradient) with a chip.
- **Constraints:** Fee-based, one-time or "from" pricing may live as one line (009, 016 "From $14.99 - One-time purchase"). A headline that claims "simple" or "honest" must be earned by a short grid.
- **Anti-pattern:** Four-plus tiers with feature checklists of 10 rows; every plan with an identical CTA and no recommendation (018); a "simple" headline over a dense grid.
- **Validation:** Count plan cards (3 or fewer); one plan visually distinct; price numerals larger than any other text in the card; if a toggle exists, discount chip text is present and numerically true (sums match the brief).
- **Evidence:** REF-003 (OBS-003-021/022), 004 (OBS-004-030), 007 (OBS-007-027), 009 (OBS-009-029), 011 (OBS-011-028), 018 (OBS-018-025); study §11; A1 principle 11
- **Confidence:** STRONG INFERENCE
- **Relations:** related SECT-004

### COPY-012 · One voice, matched to the art direction, with devices rationed
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Choose the copy register from the direction doc's archetype (study §15 step 5), keep one person, and use any single rhetorical device (two-beat, aphorism, rhetorical pair) on at most two section headings. Casing and terminal punctuation follow TYPO-015.
- **When to apply:** Every page; check again when copy is edited.
- **Why:** Voice is a brand differentiator the corpus uses deliberately: terse imperatives on a dark technical page (010), personified product (003, 018), first-person maker (016, 009), thesis sentences (005). The baselines prove the opposite failure: BM-A and BM-C have strong specific voice, yet apply one device to nearly every heading (4 of 8 BM-A marketing H2s are two-beat/aphorism; 5 of 6 BM-C H2s carry a wry second beat) and the same anatomy everywhere (RED R3, R4). Voice is not the gap; uniformity is. Curated sample, not a base rate.
- **Implementation:** Copy-brief fields `register` and `person`. Cast of device: list the 2-3 headings where the signature device is used; the rest are plain claims.
- **Constraints:** Do not flatten a supplied brand voice. A page may carry one deliberate break (a one-word section, a lowercase aside) if the copy-brief names it.
- **Anti-pattern:** "Built to be checked." "Done carefully." "Trusted because it shows its work." as a run of three; Title Case brochure voice on a quiet art direction; exclamation marks.
- **Validation:** List the H2s with a shape tag (two-beat, aphorism, rhetorical pair, plain claim); no tag on more than 2.
- **Evidence:** REF-003, 005, 009, 010, 015, 016, 018; RED R3, R4, R12; OBS-BM-CO-1, OBS-BM-CO-2; study §8, §13 T10
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-004 · conflicts-with COPY-009 (resolution: claims first, form varied) · related TYPO-015

### COPY-013 · No AI-slop copy: structural bans plus the landing-page tells
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Apply the bans and caps in `marketing-skills:copywriting` `references/ai-tells.md` (contrast reveal, negation lists, trailing pile-ons, self-answered questions, colon reveals, em dashes in short copy, era openers, marketing-phrase and vocabulary lists), plus the corpus-specific tells T1-T13 in study §13: slot-template headlines, "reimagined/redefined" tails, "secret weapon", invented round numbers, exclamation marks and Title Case brochure voice, run-on or ungrammatical sentences, label headings, one device on every heading.
- **When to apply:** Before and after writing any visible text; again in review.
- **Why:** The concept designs show the cost: 5 of 9 concept headlines are generic or tell-laden; REF-033's sub ("Organize, prioritize and control track your tasks more efficiently in our trusted platform") and cards ("Unlock effortless automation Your gateway to effortless automation") fail on reading. The ban is a judgment about patterns, not a ranking: shipped REF-006 uses "Nothing loud. Nothing bloated. Just a calm companion." and keeps its audience through product proof (OBS-006-CO-1); the rule is stricter than the corpus on purpose, because a reviewer cannot tell a deliberate device from a default. Curated sample, not a base rate.
- **Implementation:** Run the text-extraction recipe (study §15) and the two greps listed there; each hit goes to a human edit that replaces the word with the fact it stood in for ("seamless" -> "imports your Stripe data in about 90 seconds": ai-tells Vocabulary note). A negation is allowed once when it is the differentiator and sits beside the CTA ("No bank account needed", 024).
- **Constraints:** A single "without"/"Never X again" headline is fine (ai-tells "Still fine"). FAQ questions are exempt. A brand voice supplied by the brief overrides a cap, not a ban.
- **Anti-pattern:** "Say goodbye to spreadsheets"; "It's not a tool, it's a teammate"; "Fast, secure, and scalable"; "The result? 3x faster."; "Join thousands of happy customers".
- **Validation:** Greps from study §15 return 0 unreviewed hits; each remaining hit has a written justification. Each em dash or exclamation mark in the H1, sub or CTA is justified in writing; a brief-supplied voice may keep them.
- **Evidence:** REF-019, 031, 032, 033 (OBS-032-CO-1, OBS-033-CO-1), REF-006 (OBS-006-CO-1), RED R3-R4; skill:marketing-skills:copywriting SKILL L96-117 and references/ai-tells.md
- **Confidence:** STRONG INFERENCE
- **Relations:** supports COPY-001, COPY-002, REVIEW-003 · related ANTI-004

### COPY-014 · The final band restates the promise as an instruction or invitation
- **Priority:** SHOULD
- **Scope:** universal (where a final CTA exists)
- **Instruction:** Write the final headline in 2-8 words as an instruction or invitation that echoes the hero promise, then the same primary label.
- **When to apply:** Final CTA band.
- **Why:** The corpus's best closers echo the promise: "Hold fn + Control. Say what you want." (003), "Take the short way. Download and use Raycast for free." (010), "Make your next video with Artec." (007), "Make yourself at home." (016), "meet your first bot." with "it could be working in two minutes. free on your own computer." (018). The weak closer is the generic readiness question: "Ready to upgrade how you communicate?" (004's banner; its mid-page banner "Try it on your next recording" is better).
- **Implementation:** Pick the closing type: promise echoed as instruction; reframe of the promise (008); invitation (011 "Bring the whole fleet aboard.", 014 "Your next trip starts here"); bare action at poster size (001 "Let's talk", 100 px). Final headline may be larger than the H1 (004, 001) when deliberate.
- **Constraints:** Editorial pages end on a human line (005 "Any thoughts?"). Wordmark-only closers (015) trade conversion for brand and must be a stated choice (SECT-008).
- **Anti-pattern:** "Ready to get started?"; a closer with a different verb than the hero; grey button on black (014) or white on pale grey (011, 2:1).
- **Validation:** Final headline 2-8 words; final primary label equals hero primary label (COPY-003); button contrast at least 4.5:1 against its band; headline contrast at least 4.5:1.
- **Evidence:** REF-001, 002, 003, 004, 007, 008, 009, 010, 011, 013, 014, 016, 018; OBS-011-033 (2:1 weakness); study §12
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-003, SECT-008


---

## SECT: arcs, order, endings

### SECT-001 · Choose the narrative arc from the product, and name it
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Before sectioning, pick one primary arc: product-led, demo-led, problem-led, manifesto-led, chapter/story-led, proof-first, or action/event, and write it in the copy-brief with the reason.
- **When to apply:** After the value proposition, before layout.
- **Why:** The arc decides what the first two sections after the hero do. Counts: product-led 10 of 18; demo-led 003, 008, 011, 015 (+022, BM-A); manifesto-led sections on 6 of 18 (005, 006, 009, 010, 015, 018); chapter/story-led 005, 017, 013, 018; proof-first 006, 013, 014; problem-led only in concepts (024-026) and sub-lines (009, 011). The baselines default silently to product-led with one anatomy (RED R3-R6), which is why a named choice is needed. Curated sample, not a base rate.
- **Implementation:** Selector: pain-removal product with an emotional trigger -> problem-led (024-026 pattern); a process is the value -> demo-led (hero is the demo, with a static fallback); strong worldview or craft product -> manifesto-led with product output after the statement (015 pattern); sequential life cycle -> chapters (017 Book/Prep/Capture/Follow up); store awards exist -> proof-first, but explain the product before the third proof tier (006 lesson); everything else -> product-led.
- **Constraints:** A manifesto-led or chapter-led page still needs a conversion path (COPY-003) unless the page is editorial by design (005).
- **Anti-pattern:** Defaulting to hero -> three feature cards -> three steps -> FAQ -> CTA for every brief (RED R3-R6).
- **Validation:** The copy-brief names the arc with a one-sentence reason; two pages built for different briefs do not share the same section sequence and anatomy (reviewer compares section-type lists).
- **Evidence:** REF-003, 005, 008, 009, 011, 013, 014, 015, 017, 018, 024-026; RED R3-R6; study §7
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-003, BRAND-005 · supports SECT-002, SECT-003

### SECT-002 · Every section has one job-question and a distinct form
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** List each section with the single doubt it answers; no section without a job; forms rotate per COMP-003.
- **When to apply:** At the section-planning step and at review.
- **Why:** The corpus fatigues where one anatomy repeats: Cap runs heading + sub + panel 7 times (OBS-004-036), Tripsy 9 times (OBS-014-032), Butter's 50/50 text+panel pattern becomes predictable (A4 weakness); A2 principle 3 and A1 principle 7: keep a repeating grammar but break it once or twice. RED R3: both baselines use eyebrow -> serif H2 -> body -> block on every section.
- **Implementation:** Plan table: `n | job-question | form (grid, alternating, bento, tabs, showcase, statement, demo, stats, quote) | proof object`. Rotate form every 1-2 sections; insert one grid-break (statement band, inverted chapter, full-bleed visual).
- **Constraints:** Short one-idea pages (8-9 sections: 002, 003, 008, 016, 017) may repeat an anatomy twice in a row if each section is large and the content varies (three in a row fails COMP-003).
- **Anti-pattern:** Three adjacent 3-card grids; a 01/02/03 numbered trio plus a numbered 3-step how-it-works (RED R4, R5).
- **Validation:** Every section has a written job-question in the copy-brief; at least one section differs in anatomy from the page's default (visible in the full-page capture). The run-of-three test is COMP-003's.
- **Evidence:** REF-004 (OBS-004-036), 014 (OBS-014-032), 015, 017 (OBS-017-017); A1 principle 7; A2 principle 3; RED R3-R5; study §6
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on SECT-001 · supports COMP-003, COPY-009

### SECT-003 · Default skeleton and length: 8-12 sections, hero -> proof -> features -> trust -> pricing -> FAQ -> close
- **Priority:** SHOULD
- **Scope:** universal as a default; deviate only with a stated reason
- **Instruction:** Plan 8-12 sections (corpus median 11, 14 of 18 within 8-12; range 8-16); exceed 12 only when each extra section is a distinct job-question and COMP-003 holds. The observed skeleton (hero, a proof strip if proof exists, 3-5 feature sections of mixed form, a trust or integration band if relevant, testimonials, pricing, FAQ, final CTA, footer) is a content-coverage checklist, not a layout order: when ANTI-002 and the arc of SECT-001 disagree with it, the arc wins.
- **When to apply:** Section planning.
- **Why:** Corpus: median 11 sections (mean 11.1, range 8-16). Section frequency and median position: final-cta 16/18 at 0.89; feature-card-grid 13 (0.44); product-showcase 10 (0.38); feature-alternating 9 (0.38); logo-wall 8 (0.10); FAQ 8 (0.79); pricing 6 (0.67); testimonial-wall 6 (0.64). Pages with 14-16 sections (004, 014, 015, 018) have many modes and vary form; pages with 8-9 (002, 003, 008, 016, 017) are one-idea products. Grade note: Counts come from analyst-assigned section types; blank runs bias them downward. Curated sample, not a base rate.
- **Implementation:** Pick the count from the number of distinct jobs (SECT-002), not a template. The hero-adjacent proof strip appears on 8 of 18 pages (logo wall 6, awards 2).
- **Constraints:** Skip pricing and FAQ for download-led apps and pre-launch pages (001, 002, 005, 010, 012, 013, 014, 015, 017 omit both; partly capture voids, so a floor). Editorial pages (005) follow chapters, not this skeleton. Do not pad to reach 12; product complexity decides.
- **Anti-pattern:** A fixed 12-section template reused for every brief; padding to 12 with a "stats" band that restates the hero.
- **Validation:** Count sections in the full-page capture (artifacts excluded): 8-12, or the copy-brief states the reason; each section beyond 12 has its own job-question.
- **Evidence:** REF-001 to 018 section data (study §6); A2, A5 cross-references; installed-skills-survey L127 (landing-page skeleton is content coverage, not layout) · layout.md table 1 (effective length median 9,620 px; the longest pages lean on repeated modules or scene breaks)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on SECT-001 · related COMP-003, ANTI-002 · supports COMP-006

### SECT-004 · FAQ goes last before the close; pricing goes before FAQ
- **Priority:** SHOULD
- **Scope:** context: the page has a FAQ or pricing
- **Instruction:** Place pricing, then FAQ, then the final CTA; fill the FAQ with the real objections from COPY-010 (5-10 questions), and use no FAQ at all when the page has no real doubts left to answer.
- **When to apply:** Pages with FAQ (8 of 18) or pricing (6 of 18).
- **Why:** All 8 FAQs sit at normalized position 0.71-0.91 (003, 004, 006, 007, 008, 011, 016, 018); on 7 of 16 pages with a final CTA the FAQ is directly before it; where both exist, pricing precedes FAQ on 5 of 5 pages. The FAQ answers residual doubt at the moment of commitment. Question counts observed: 4 (003), 5 (007), 6 (006, 008), 8 (018), 9 (016), 10 (004), 17 + AI input (011). Curated sample, not a base rate.
- **Implementation:** Group long FAQs by category tabs (003 uses four) when over 8 rows. Keep answers 1-3 sentences. Put the highest-doubt questions first.
- **Constraints:** Pages with a security band (002, 013) or a founder note (009) may put those before the final CTA instead.
- **Anti-pattern:** FAQ between features and pricing; an FAQ of marketing statements; 17 rows of padding.
- **Validation:** In the section list, FAQ index is greater than pricing index and equals final-CTA index minus 1 (or minus 2 with a stated intervening band). The FAQ includes the top two objections from the copy-brief.
- **Evidence:** REF-003, 004, 006, 007, 008, 011, 016, 018 (study §6, §10); BM-A (6 questions: connect, change systems, training, accuracy, setup, card)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-010, COPY-011

### SECT-005 · Mid-page CTA cadence: no stretch of more than about 3 viewports without the primary
- **Priority:** SHOULD
- **Scope:** universal (long pages especially)
- **Instruction:** Repeat the primary CTA (same label) after the proof or feature climax and before any long run of content; keep the gap between primary CTAs at or below about 3 viewports (3240 px at 1080 high; baseline), counting the sticky nav button only if it is persistent.
- **When to apply:** Pages over 6000 px tall.
- **Why:** The batch logs flag long stretches without a CTA as structural weaknesses: REF-009 none between hero and y~8500 (7,400 px); REF-013 no mid-page CTA between y1100 and y12355 (OBS-013-037); REF-015 none after the hero in 17,000 px (OBS-015-034); REF-014's only hero path is a 32 px nav pill. By contrast, REF-004 adds a mid-page banner "Try it on your next recording" (REF-004 record, section 4, y 5027-5180). Grade note: The 3-viewport threshold is weakly inferred; the weakness pattern is observed on 4 pages.
- **Implementation:** Inline band or card (full-width, 120-200 px tall) with the primary label and the COPY-005 microcopy; or a sticky nav CTA that stays visible (BM-C also uses a sticky mobile bar).
- **Constraints:** Editorial and brand-led pages may trade cadence for pacing if the copy-brief says so (015 closes on a wordmark by choice). Not a license for 7 identical buttons (007).
- **Anti-pattern:** A single CTA at the top and one at the bottom of a 17,000 px page; a mid-page CTA band with different copy.
- **Validation:** DOM: list the y of every `a,button` whose text equals the primary label (or run `--eval review/qa-snippets.js` and read `eval.ctaMaxGapViewports`); the maximum gap between consecutive y, and from the page top and bottom, is at most 3 x `innerHeight`. Mobile: a persistent bar counts.
- **Evidence:** REF-009, 013, 014, 015 (weakness notes); REF-004 mid-page banner; GENERAL RECOMMENDATION for the 3-viewport number
- **Confidence:** WEAK INFERENCE
- **Relations:** depends-on COPY-003 · related NAV-002, INTERACT-007

### SECT-006 · End on an ownable sign-off, not a link grid alone
- **Priority:** SHOULD
- **Scope:** universal for brand-led and consumer pages; CONSIDER for utilitarian B2B
- **Instruction:** Give the page's last 1200 px one signature move that belongs to this brand: an oversized brand mark cropped by the page edge, a scene or illustration finale, an echo of the hero asset, or a human maker line with a real name.
- **When to apply:** Final band and footer.
- **Why:** 13 of 18 pages carry at least one ownable element in the CTA band or footer (003, 005, 006, 007, 008, 009, 010, 011, 013, 015, 016, 018, 002); none on 001, 004, 012, 014, 017. Wordmark at scale: 003 (1070 px pixel wordmark + mascot), 006 (330 px wordmark over a runner illustration), 007 (1450 px "ARTEC"), 015 (full-width script wordmark). Scene: 018 (pixel sea with ~20 bots), 009 (painted mountain), 005 (night finale), 013 (flat-lay of real objects). Echo: 007 (overflowing iPhone), 010 (keyboard lit at C-V-B), 008 (keycaps). Maker line: 018, 009, 016, 011, 006. Curated sample, not a base rate.
- **Implementation:** Pick one: (1) wordmark clipped by the page bottom (observed widths 1070 px on 003, about 1450 px on 007, about 1745 px on 015); (2) one illustrated scene tied to the product (not stock); (3) reuse the hero object in the band, breaking its container; (4) a single human line (name, place, honest disclosure) in the footer's last row. Footer link columns stay quiet and accessible.
- **Constraints:** Use (1) only when the brand mark is distinctive (015's script wordmark replaces the CTA: a stated trade-off). A scene finale needs a real asset (IMG/ILLUS rules); do not fake it with decorative gradients.
- **Anti-pattern:** Logo + 4 link columns + copyright and nothing else; a generic mountain/gradient with no connection to the product; a maker line without a real name.
- **Validation:** Agent-runnable checklist, run on the last 1200 px of the page: pass if at least one of A-D is true and named in the copy-brief. A: a text node equal to the brand name has computed font-size at least 200 px or sits in an `overflow:hidden` or clipped ancestor; B: an `img`, `svg`, `canvas` or `video` at least 50 % of the container width that is not inside a link column or a logo row; C: the hero asset's `src` or class re-appears in the final band; D: the extracted text contains a line matching `(made|built|written|designed|drawn) (by|in) [A-Z]` or a first-name plus place sign-off. Fail: only link columns, legal text and a logo of normal size. The "cover the logo" attribution test is advisory taste, not a gate.
- **Evidence:** REF-003 (OBS-003-028), 006 (OBS-006-034), 007 (OBS-007-032), 015 (OBS-015-031), 016 (OBS-016-030), 018 (OBS-018-032, -033), 009 (OBS-009-032, -033), 005 (OBS-005-037), 013 (OBS-013-029), 010 (OBS-010-031); A3 P7; A4 principle 11; study §12
- **Confidence:** STRONG INFERENCE
- **Relations:** related SECT-008, ART-002, COPY-014

### SECT-007 · Sequence proof: strip under the hero, output through the features, quotes late; stand-ins when proof is missing
- **Priority:** SHOULD
- **Scope:** context: proof exists (or must be substituted)
- **Instruction:** Order proof as: hero chip or microcopy (COPY-005/006) -> strip right under the hero -> product output inside feature sections -> testimonials mid-late (position about 0.6) -> security/compliance when relevant. When no third-party proof exists, substitute a named human artefact or specific product output and say so in the copy-brief.
- **When to apply:** Section planning.
- **Why:** 13 of 18 pages have a third-party proof section; the 5 without (002, 003, 005, 009, 017) show three substitutes: UI mock data and example commands (002, 003, 017), a founder memo with name, photo and signature (009, OBS-009-030), and editorial credit (005). Median position of testimonial walls 0.64 (004, 007, 012, 013, 014, 016); logo strips 0.10. Awards and laurels recur as strip, stat row and card strip on 006 and become noise; 014 orders awards under the H1 before the product image (A2 principle 5). Curated sample, not a base rate.
- **Implementation:** Quote cards carry a name, source and date when available (014 tags source and date; 004 uses handles). Show 3 honest quotes over a wall of anonymous faces (012's 7 unlabeled portraits are flagged). Founder memo: real name, photo, handwritten signature, 100-180 words, no generic filler (OBS-009-CO-1).
- **Constraints:** For pre-launch products do not manufacture a testimonial section. REF-006's three-tier laurel repetition is an overload, not a model.
- **Anti-pattern:** An unnamed 7-face testimonial section (012); proof only at the bottom; a founder memo of generic "journey" phrases with no name.
- **Validation:** Proof elements map to the brief (COPY-007); a strip exists within 2 sections of the hero when proof is available; testimonials have at least a name and role/source; no more than 2 proof tiers stack before the first feature section.
- **Evidence:** REF-004, 006, 007, 009, 010, 012, 013, 014, 016; A4 principle 7; A5 principle 10; study §5
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-006, COPY-007

### SECT-008 · The final band echoes the hero and changes the ground
- **Priority:** SHOULD
- **Scope:** universal (pages with a final CTA)
- **Instruction:** Make the closing band a bookend: reuse a hero asset or palette, repeat the primary label, and change the page ground (colour shift, fade, dark mass, or inverted container) so the ending reads as a different beat.
- **When to apply:** Final CTA band.
- **Why:** Final CTA echoes the hero in all four of batch A1 (OBS-002-028, OBS-007-030, OBS-018-032, OBS-011-033) and all three of A5 (OBS-009-031, OBS-010-031, OBS-013-029). A2 principle 10: the page ending differs from the body (black band 014, saturated-blue fade 003, lavender fade 008, rounded container + grey footer 004). Bookending also recurs in A3 P7 (octopus band REF-016, runner REF-006, moon REF-005).
- **Implementation:** Band height observed 372 px (007) to about 1080 px (011); hero object cropped or overflowing (007: iPhone overflows the panel top by ~64 px); headline per COPY-014; the same primary button; ground change by a 300 px gradient (003: white to #277ecd over y 6690-7000) or a dark band (014) with the button at 4.5:1 or better. Reuse the same raster/CSS asset at a different crop; avoid a second source of imagery.
- **Constraints:** A wordmark-only close (015) is a deliberate alternative; editorial pages end with a human line (005). Do not make the final button lower-contrast than the hero's (014, 011 flagged). Typographic wordmark endings (REF-015) are valid for brand-led products without a conversion goal.
- **Anti-pattern:** Final band in the same ground as the body with a link grid below; a dark-grey button on black; text at 2:1 contrast.
- **Validation:** Hero asset or palette appears in the final band (visual check); ground colour differs from the preceding section; button and headline contrast at least 4.5:1 (sample in the capture). The band's screenshot also contains the primary CTA label.
- **Evidence:** REF-002, 003, 007, 008, 009, 010, 011, 013, 014, 018; A1 principle 8; A2 principle 10; A5 principle 9 · A3 P7 · REF-016 (OBS-016-030), REF-006 (OBS-006-034), REF-005 (OBS-005-037)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-014, COPY-003 · related ART-002, SECT-006

### SECT-009 · Editorial, minimal and experimental pages keep their own rules, but never an unreadable still state
- **Priority:** SHOULD
- **Scope:** archetype:editorial | minimal-typographic | retro-nostalgic | experimental
- **Instruction:** For these archetypes: write one thesis sentence per chapter (64-88 px), keep proof as output rather than adjectives, and ensure every scroll-revealed line is legible in the no-JS, reduced-motion and screenshot state; still state the next step the reader can take.
- **When to apply:** When the direction doc chooses an editorial, typographic-minimal or experimental archetype.
- **Why:** REF-005 shows both sides: thesis statements at 64-88 px with one statement per chapter, field flips (sky/white/night) as chapter marks, and a personal close ("Any thoughts?"); but unread text is #13a1c5 on #31c0e3 (1.41:1) and word-by-word reveals leave the capture unreadable (OBS-005-008, -009). Minimal pages (015, 016, 018, 011) hold a one-idea-per-section claim with output as proof and honest disclaimers. 018 and 003 communicate by personification and example commands. Grade note: The REF-005 observations are strong; that the pattern generalises is weak (one editorial page in the corpus).
- **Implementation:** Statement section: 3 centred lines at 64-88 px (observed OBS-005-010: 88 px, 3 lines, 989 px wide; OBS-005-021: 64 px, 3 lines); reveal by word with a static fallback: `@media (prefers-reduced-motion: reduce){.word{opacity:1;transform:none}}` and `<noscript>` full text. Closing: one personal line plus a link path.
- **Constraints:** Do not use thesis-only pages for products that need a purchase decision; add the conversion path (COPY-003).
- **Anti-pattern:** Dimmed first-word-black reveal that never completes in a still; tone-on-tone titles below 3:1; a page with no nav, no CTA and no stated next step (005's hero covered by clouds and bubble, no who/why until the end).
- **Validation:** In the `--reduced-motion` and `--no-js` captures, all statement text passes A11Y-002 (no `contrast[]` fail) and no word is dimmed; one next step exists at the end; a copy-brief line states why the page has (or lacks) a primary CTA.
- **Evidence:** REF-005 (OBS-005-008 to -011, -021, -038, -043), 015 (OBS-015-009), 018 (OBS-018-012), 016, 003; study §8; A3 P10
- **Confidence:** WEAK INFERENCE
- **Relations:** depends-on A11Y-002, MOTION-001 · overrides SECT-003 (editorial archetypes)
