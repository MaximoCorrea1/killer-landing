# Content, copy and page narrative
> **Read when:** writing the Copy brief (design-direction section 7b), choosing headline, CTA, proof and section order, or judging copy (rubric dimension 13). **Rules:** COPY-001 to 014, SECT-001 to 009 (with COMP-003, TYPO-005, TYPO-015, HERO-008, NAV-002, ANTI-002). **Evidence:** references-db/research/content.md (sections 1-17; corrections log first).

**Corpus bias.** The counts below come from 18 full pages (REF-001 to 018), a curated, survivorship-biased sample of premium English software and app pages (centred, blue, glassy). They show what premium-looking pages do, not what converts and not a base rate. Concept designs (REF-019 to 033) feed headline and sub patterns only, never section order. Mobile copy behaviour is UNKNOWN (no 390 px captures). Counts are illustration; the mechanism and the skill sources carry the rules.

## Core idea
- Copy is decided before layout: product facts, then the user's moment, then one value proposition, then one action, then a reading order. Layout serves that order.
- Specific beats voiced beats clever: a named noun, number, platform or integration makes a line unswappable.
- The page's job is to answer doubts in the order they arise, with one repeated action. Ornament in the copy (device, pun, label) is rationed.
- Never invent a fact (COPY-007, tier 0). Missing input is written `[NEED: x]`, not filled.

## Decisions

### 1. Runtime method: fills "Copy brief" (design-direction 7b)
Run before any HTML. Save the result in the direction doc; the reviewer checks the page against it.

| Step | Do | Fills 7b field |
|---|---|---|
| 0 Product facts | Record supplied facts: category noun · what it does (one verb phrase) · mechanism · differentiator (what a competitor page cannot say) · proof (names, counts, ratings, awards, quotes, attestations) · price/offer · risk reversal · primary action + real destination. Missing item: `[NEED: x]`. Never estimate a number. | "Product facts supplied" |
| 1 User and moment | One sentence: *[role] who [trigger] and currently [workaround]*. Pick the dominant objection: price, trust, switching, skill, platform, "is it real". | "User and moment" |
| 2 Value proposition (internal, never printed) | *For [user] who [trigger], [product] is a [category] that [outcome] by [mechanism], unlike [alternative].* Test: remove the name; if a competitor could sign it, add the differentiator or flag `[NEED: differentiator]`. | "Value proposition" |
| 3 Conversion design | Choose the one primary action and its entry: store badge or platform download, access gate, task input in the hero, trial button, email pill, vote, contact. Choose the secondary's job (explore, sales-assist, community, risk reversal). Choose the cost/risk microcopy and where the primary repeats. | "CTA labels" |
| 4 Message hierarchy | L0 category (H1 or sub, first viewport) · L1 H1 promise · L2 sub = mechanism in the product's nouns · L3 microcopy by the button · L4 H2 chain reads alone as the story · L5 one proof object per feature · L6 close = ask restated. | "Message hierarchy" |
| 5 Voice | Pick the register from the archetype (table below). One casing system (TYPO-015), one person (you / we / product name). | feeds section 2 (personality) |
| 6 Section plan | Name the arc (SECT-001); list each section with its job-question (SECT-002); mark proof and objection placements; choose the ending (SECT-006/008). | section 8 table |
| 7 Write, then QA | Draft five H1s, each from a different formula (below); list three in section 7 of the direction; run the checks at the end. | section 7 headline rows |

Rules: COPY-007 (facts), COPY-001/002 (H1, sub), COPY-003/004/005 (CTA), COPY-006/010 (proof, objections), SECT-001/002 (arc, jobs).

### 2. Hero headline (COPY-001, COPY-002)
Observed (18 live H1s): median 4 words, range 2-10; 11 end in a full stop (TYPO-015 owns casing and punctuation, so treat as corpus note); 7 address "you"; 2 contain the product name; 0 state a problem.

| Formula | Count | Example | Works when / fails when |
|---|---:|---|---|
| F1 two-beat pair | 5 | "You talk. Vovy builds." | Second beat resolves the first; fails when it is filler ("Reimagined.") |
| F2 literal category | 4 | "The open source screen recorder for everyone." | Cheapest, passes with no help; collides unless the noun is narrow |
| F3 metaphor / craft | 3 | "Your shortcut to everything." | Only with a literal sub; two vague layers fail (REF-001) |
| F4 outcome, resolved verb | 2 | "All the work around meetings, handled." | Names the end state, not the feature |
| F5 rank in headline | 1 | "#1 Undetectable AI..." | Needs a visible source; otherwise unsupported (COPY-007) |
| F6 headline as component | 2 | inline toggle or sprite in the line | Needs a real asset |
| F7 chapter title | 1 | "conversation design" | Editorial pages only |

- Problem-led H1: 0 of 18 live, 1 of 9 concepts ("Forgotten subscriptions? Never again."), strong only beside a mechanism sub.
- Template-with-slots ("Make Your [noun] Fast and Secure, with [Brand]") fails the swap test by construction (two concepts share one line).
- H1 length 2-10 words; line counts are owned by TYPO-005. A 1-word statement is allowed for a type-as-image hero (TYPO-019).

**Sub (COPY-002).** Median 17 words (range 5-32, n=17); 13 of 17 name a concrete noun, number, platform or integration; the 4 vague subs (001, 007, 010, 012) sit on pages flagged generic. Best in corpus (REF-024, concept): "scans your Gmail or iCloud inbox, finds every subscription you're paying for, and tells you which ones to cut." Pattern: input + action + decision. Rule of thumb: the H1 may be a metaphor only if the sub is literal; a mechanism sub lets the H1 be shorter. One sentence, 12-25 words unless a deliberate micro-tagline.

### 3. CTA architecture (COPY-003, 004, 005; SECT-005)

| Decision | Do | Evidence (corpus) |
|---|---|---|
| Label | Verb + object, platform or outcome. Never "Submit", "Learn more", "Click here"; "Download now" and "Get started" only if nothing specific is true (COPY-004 MUST bans the generic ones; "Get Started" stays AVOID). Length 2-5 words is a baseline (median 3). | 2 of 16 hero primaries generic; platform in the label pre-qualifies the click (7 pages) |
| Primary vs secondary | One filled, dominant primary per viewport; secondary visibly quieter (ghost, outline) with a different job (explore, sales-assist, community, risk-reversal link). Visual hierarchy is HERO-008. | 7 pages ship one hero button only; 5 ship two |
| Repeat | One label, verbatim, in nav, hero and final band (platform variant counts as one). COPY-003 (SHOULD). | 8 of 16 closers repeat the hero label |
| Cadence | Primary reappears at least once per about 3 viewports of scroll; mobile persistent bar counts (SECT-005, baseline). | gaps of 7,400 / 11,000 / 17,000 px flagged on 009, 013, 015 |
| Microcopy | One line of cost, risk or proof within 60 px of the primary when anything is asked (price, card, time) (COPY-005). | observed 15 px (024), about 20 px (016), 29 px (023) |
| Destinations | Real. No `href="#"`; a placeholder is declared in the notes (ANTI-006). | BM-A and BM-C NOTES.md do this |
| Fold | At 390 px the primary sits inside the first 844 px viewport. | general recommendation |


### 3b. Conversion without a backend (ANTI-006, COPY-004, COPY-005)
A static page has no server: the primary action must still work or be visibly disabled. Pick one honest pattern in step 3 and write its microcopy so the user knows what happens next. General recommendation; none is corpus-measured.

| Pattern | Build | Copy it needs |
|---|---|---|
| Call, text or mail link | `tel:+...`, `sms:+...?&body=...`, `mailto:a@b.c?subject=...&body=...` (URL-encode; keep the body under about 1,500 characters) | Label the verb and the channel: "Call the shop", "Email your order" |
| Form that composes an email | `<form action="mailto:..." method="post" enctype="text/plain">` or JS building a `mailto:` from the fields; real labels, required fields validated | One line under the button: "Your mail app will open with this filled in. Nothing is sent until you press send." |
| Form that copies the order | Button writes the order text with `navigator.clipboard.writeText` (fallback: a selected `<textarea>`); status in an `aria-live` region | "Copy your order, then paste it into a message to us at [channel]." State the real channel |
| Printable order slip | `@media print` sheet: fields, items, totals, shop address; a "Print slip" button calls `window.print()` | "Print this and hand it over, or send a photo of it" |
| Third-party service the user names | A link to the booking, order or payment page the user supplied (their provider, their URL); say it leaves the site | "Book on [provider name]" with the real URL; never invent a provider |
| Hours and location as the conversion | Opening hours, address, map link, phone, what to bring, walk-in rules | The visit is the action: "Open Tue-Sat 8-14. Come by." Mark hours as `[NEED: hours]` until supplied |

Dishonest, never build (ANTI-006, COPY-007):
- A form that shows "Thanks, we got your message" or "Order placed" with nothing sent.
- A simulated checkout, cart total or payment step with no payment behind it; "live" availability from a static array.
- A newsletter box that stores nothing; a "waitlist count" that is invented.
- A placeholder link (`href="#"`) as the primary; if the destination is missing, ship a disabled, labelled control and list it in the PLACEHOLDERS report.

Test the path in the capture: click the primary, confirm the `mailto:`, `tel:`, clipboard text or print preview carries the entered data.

### 4. Proof devices and placement (COPY-006 SHOULD, COPY-007 MUST, SECT-007)

| Device | Place | Note |
|---|---|---|
| Proof chip / rating / trust line | By the hero button (y under about 700) | 8 of 18 have proof or risk reversal in the first viewport |
| Proof strip (logos, press, awards) | Second section on 8 of 18 pages | Only 3 show real customer logos; the rest are integrations or press |
| Security seals, honesty line ("samples") | Mid-late, footer | Answers data trust; 018 and BM-A label sample data |
| Real product output | Hero and feature sections | Mock data with specific numbers; prove with output, not adjectives |
| Counts and metrics | Mid page | Source or `Sample data` label required; REF-008's stats lack one |
| Testimonials | Late (walls at median 0.64) | Name + source + date; unlabeled faces fail |
| Human artefact (founder note, named signature) | Late | Stand-in when external proof does not exist (009) |

When proof is missing: omit the section or use a human artefact; never invent (COPY-007, SECT-007). Proof before explanation overloads (REF-006: laurels before the product is explained).

### 5. Objection map (COPY-010)
Answer each where it arises: price + guarantee at the first button; compatibility next to the platform CTA; security mid page after features; process objections in the FAQ right before the final CTA (FAQ on 8 of 18, at position 0.71-0.91; pricing precedes FAQ on 5 of 5 pairs). Pricing (COPY-011): at most 3 tiers, one highlight, plain headline; one-time and fee-based products can use in-hero or sentence pricing.

### 6. Section order and narrative arcs (SECT-001, SECT-002, SECT-003, SECT-004)
Sections per page: median 11, range 8-16, 14 of 18 within 8-12 (SECT-003: plan 8-12; more only if each is a distinct job-question).

Position and frequency (pages of 18, median position 0 to 1): final CTA 16 (0.89) · feature card grid 13 (0.44) · product showcase 10 (0.38) · feature alternating 9 (0.38) · logo wall 8 (0.10) · FAQ 8 (0.79) · pricing 6 (0.67) · testimonial wall 6 (0.64) · manifesto 6 (0.27).

The default skeleton (hero, proof strip, 3-5 features of mixed form, trust band, testimonials, pricing, FAQ, final CTA, footer) is a **coverage checklist, not a layout** (ANTI-002). The arc wins when they disagree. Anatomy: no run of three sections in one anatomy (COMP-003).

| Arc | Opens by | Corpus | Fits | Risk |
|---|---|---|---|---|
| Product-led | Promise + product UI, then modules | 10 of 18 | Default; products with a visible UI | Uniform anatomy (004 repeats one grammar 7 times) |
| Demo-led | Hero is a working or state-driven demo | 003, 008, 011, 015 | Value is a process; demo is the proof | Needs a static fallback (MOTION-001) |
| Problem-led | Names the pain, then the product | 0 of 18 live; concepts 024-026 | Pain-removal products | Strong only with a mechanism sub |
| Manifesto-led | Worldview statement at heading scale before features | 009, 010, 015, 018 (position under 0.20) | Brand-led, craft, indie | Floats unless real product visuals follow (015's 470-746 px gaps) |
| Story / chapter-led | Sequential chapters, one statement each, field flips | 005, 017, 013, 018 | Editorial and onboarding-shaped | 005 has no nav, no CTA, unreadable stills (1.41:1) |
| Proof-first | Awards or ratings before explanation | 006, 013, 014 | Apps with real store awards | Overload (006) |
| Action / event | One question, why, act, live evidence | 023 | Single-action pages | The hero is the page |

Deviations: 8-9 section pages (one idea, each section larger) vs 14-16 (readable by varying form); no pricing and no FAQ on 9 of 18 (download-led or early access; some may sit in capture voids); a manifesto section in the first 20 % on 4 pages.

### 7. Editorial, minimal and experimental pages (SECT-009)

- Editorial / essay (005): lowercase chapter titles, thesis sentences at 64-88 px, first person, no hard sell. Keep a readable still state for scroll-linked word reveals.
- Minimal / typographic (011, 015, 016, 018): short claim with full stop, the product's own nouns, no hype adjectives, honest disclaimers. One claim, one concrete line, stop.
- Dark technical (010): terse imperatives, white lead + grey follow-up, one wry line per section, counts as proof.
- Playful / personified (003, 018): named product or mascot, example commands as proof; jokes that explain.
- Warm indie (009, 016): first-person founder note; name and photo substitute for proof only when findable.

Editorial or event pages may replace the button with an explicit next step; state it in the brief (HERO-005 exemption). Not checked: expanded FAQ copy, microcopy under 11 px, non-English variants.

### 8. The ownable ending (SECT-006, SECT-008, COPY-014)
13 of 18 pages end with at least one ownable element in the final band or footer; none on 001, 004, 012, 014, 017. Final headline restates the promise in 2-8 words as instruction or invitation (never "Ready to get started?"): "Hold fn + Control. Say what you want." / "Make yourself at home." / "meet your first bot."

Ownable elements seen: oversized brand mark cropped by the page bottom (003, 006, 007, 015, 016) · scene or illustration finale (005, 009, 013, 018) · hero asset echoed at a different crop (002, 007, 008, 009, 010) · human maker line, "Made by..." (006, 009, 011, 016, 018).

Pass needs one (SECT-006 checklist): A brand text at 200 px or more or clipped; B an image/svg/canvas/video at least 50 % of container width outside a link column; C hero asset re-used in the final band; D a "made by [Name]" sign-off line. Fail: link columns, legal text and a normal-size logo only. The band changes the ground and repeats the verb (SECT-008). Contrast failures ruin it (011 2:1, 014 grey on black).

### 9. The AI-slop ban list (COPY-013 MUST; sources: marketing-skills:copywriting ai-tells)
Zero em dashes and exclamation marks in H1, sub and CTAs; each hit justified in writing (a brief-supplied voice may keep them). Also: grids of identical CTAs ("Learn more" x6), founder filler ("passionate", "journey").

| Tell | Example | Fix |
|---|---|---|
| Template headline with slots | "Make Your [noun] Fast and Secure, with [Brand]" | Rewrite from the brief's noun and mechanism |
| "Reimagined / redefined" tail | "Your Dock. Reimagined." | Say how: the concrete sub carries it |
| Intensifier + abstract noun | "unlock effortless automation", "supercharge", "seamless", "next-gen" | Name the object and the action |
| World / era opener | "in a constantly distracted world" | Start from the user's situation |
| Invented round numbers, unsourced rank | "More than 20,000 users already joined!", "#1" | COPY-007: supplied or labelled sample |
| Title Case + "!" brochure voice | "Meet Monopol!" | One casing system (TYPO-015) |
| Negation or reflexive triple | "Nothing loud. Nothing bloated. Just calm." | State the absence once, plainly, by the CTA, only when absence is the product |
| Section labels instead of claims | "Features", "Frequently Asked Questions" | Claim-style H2s so the chain tells the story (COPY-009) |
| One device on every H2 | 4 of 8 (BM-A), 5 of 6 (BM-C) two-beat or pun | Tag each H2 shape; no shape on more than 2 (COPY-012) |

Grep for review: `—|reimagin|redefin|secret weapon|unlock|seamless|effortless|supercharge|game.?chang|next-gen|cutting-edge|journey|in today|learn more|get started|submit|click here`. Patterns flag candidates; a human decides.

### 10. Do not over-rewrite good copy
RED baselines (R12): BM-A and BM-C copy was already specific and voiced ("Net new MRR rose to $48.2k", "This time, it lives.") and used only supplied facts. Their failures are structural: the same anatomy and device repeated, generic section labels, a logo row as plain words. Contribution: hierarchy, proof placement, CTA architecture, variety. Preserve voice and every supplied fact. If a user's copy passes COPY-001 and COPY-013, change structure, not words. Never replace specific with polished.

## How it changes by archetype

| Archetype | Register | Section arc default | Watch |
|---|---|---|---|
| clean-light-saas | Plain declaratives, benefit first, named integrations (002, 003, 004, 011, 017) | Product-led | Uniform anatomy |
| dark-technical | Terse imperative, white lead + grey follow-up (010) | Product- or demo-led | Wry line per section, not per heading |
| editorial | Thesis sentences, lowercase chapters, first person (005) | Story-led | Readable still state; state the next step |
| minimal-typographic | Short claim + one concrete line (011, 015, 016, 018) | Manifesto- or product-led | Specific noun in every line |
| playful / retro | Personified product, example commands (003, 018) | Demo- or story-led | Jokes that explain |
| atmospheric / glass | Outcome-led; highest generic-copy risk: demand a mechanism sub and verified numbers (007, 008, 013, 017) | Product-led | Concepts 019, 031-033 are the cautions |

Loud art: literal copy. Quiet art: voiced copy (016, 018, 015). Nothing here forces one voice on every page.

## Recipes

**Swap-test procedure (COPY-001, agent-runnable).** (1) Extract H1 and sub (text recipe below). (2) Count H1 words, 2-10. (3) Delete brand tokens from the brief; the remainder must contain the category or job noun from step 0, and must not match `reimagin|redefin|the future of|all-in-one|powerful|seamless|next-gen|solution` without one. (4) Rewrite the H1 with `[COMPETITOR]` for the brand and answer in the report, yes or no each: names category / names job / carries a differentiator; pass needs the first two. Line counts: TYPO-005.

**Text extraction.** Strip `script|style|svg`, break lines at block tags, `html.unescape`, drop tags, write one line per text node to `text.txt` (stdlib `re` + `html`, 5 lines). Read H1, sub, CTA labels, H2 chain and final band from it.

**CTA label zones (COPY-003, about 15 lines of stdlib `html.parser`).** Collect `a`/`button` text (1-40 chars) in three zones: inside `header`/`nav`; the first 25 % of body links (hero); the last 25 % (final). Print any label present in all three. Pass: exactly one label (platform variants count as one). Positional heuristic; read the output. Checked only on a small synthetic page.

## Failure modes

| Failure | Fix |
|---|---|
| Template headline survives into the build | Rewrite from step 0 facts; run the swap test |
| Proof before explanation | Move laurels below the sub, keep one line by the button |
| Quiet badge as final CTA; no hero-body CTA (nav pill only on 001, 014) | One filled primary in the final band and in the hero body |
| 17-row FAQ without the real objections | Derive rows from the objection map |
| Same rhetorical device on every H2 | Tag shapes, rotate (COPY-012) |
| Rewriting good copy into generic polish | Section 10: change structure, keep facts and voice |

## Checks
- COPY-001 swap test table filled in the report; COPY-002 sub has a concrete noun; COPY-013 grep output with each hit justified.
- COPY-003 label-zone script prints one label in all three zones; COPY-004 no generic primary; COPY-005 a proof or risk line within 60 px of the hero and final primary (DOM: distance between button bottom and line top).
- COPY-007 table: each digit-bearing claim, logo, quote, rating points to a brief line or carries `Sample data`; a miss caps rubric dimension 13 at 2 (REVIEW-003).
- SECT-002 each section has a job-question; COMP-003 longest same-anatomy run 2 or fewer, 4 or more anatomies on pages of 8+ sections; SECT-003 count 8-12 or state why.
- SECT-005 DOM: y of every `a,button` whose text equals the primary label; max gap at most 3 x `innerHeight`.
- SECT-006 ending checklist A-D named in the brief; SECT-008 final band repeats the verb and changes the ground.
- capture.py: `deadLinks` empty (real destinations); `headings` (the H2 chain read alone tells the story); `h1Count` 1.
