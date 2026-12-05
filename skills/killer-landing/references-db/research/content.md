# Content, conversion and page narrative: domain study

Specialist: content (COPY, SECT). Inputs: 33 records (`python tools/refq.py`), A1-A6 batch logs, installed-skills-survey.md, the two RED baselines (`benchmarks/runs/BM-A-baseline`, `BM-C-baseline`, `RED-baseline-observations.md`), `.claude/skills/killer-landing/review/rubric.md`. Rules: `research/specialists/content-rules.md`.

## 0. Method notes and honest limits

- **Curated, survivorship-biased sample.** The 33 records were chosen because they look premium or were collected as references; weak, ugly or failed landing pages are mostly absent. Every frequency below (H1 median 4 words, 11 of 18 H1s ending in a full stop, 8 of 16 closers repeating the hero label, sections median 11) describes that sample, not the web, and is not a base rate. A count shows what premium-looking pages do; it does not show that doing it converts. Rules therefore rest on skill sources and mechanism first and use the counts as illustration.
- **Unit of analysis.** The 18 full pages (REF-001 to 018) carry every section statistic. REF-019 to 033 are 9 concept designs plus 2 live hero captures (REF-022 = REF-002's hero, REF-023 ContextCon). Concepts have idealized copy and no responsive proof; they are used for headline and sub patterns, never for section order.
- **Section data is analyst-assigned.** `sections.type` comes from six analysts' records. I removed capture artifacts (`other:void`, `other:blank-*`, `other:nav`, `other:sheet-edge`) before counting. Footers exist on 17 of 18 pages per OBS lines (OBS-001-023, OBS-006-033, OBS-011-035, OBS-012-037, OBS-015-030) even where the record has no `footer` type (006, 011); REF-005 closes on a credits finale with no link footer. Footer frequency is reported from OBS, not from the table.
- **Voids bias position stats.** REF-011 (46 % blank), 001, 005, 010, 013, 015, 017 have unrendered stretches (A1, A3, A4 batch logs). Sections that never rendered are UNKNOWN, not absent; the counts below are a floor for those pages.
- **Copy drifts.** REF-011's live H1 is now "Sleep easy. The job is still getting done." (live-site-forensics.md L51); the capture's "Your apps, run by agents." is a snapshot. Treat verbatim copy as evidence of a pattern, not of the brand's current voice.
- **Classification is mine.** Formula classes (section 2), vague/concrete sub labels (section 3) and arc labels (section 6) are my reading of the verbatim text; each table lists the REF IDs so it can be re-judged.
- **Not checked:** hover/focus microcopy, form error text, any copy under ~11 px (laurel micro-labels, mock UI), non-English variants, alt text, meta/OG copy, what the collapsed FAQ rows say (most are collapsed in the captures).
- **Skill reuse by reference.** AI-tell vocabulary and structural bans live in `marketing-skills:copywriting` (`references/ai-tells.md`, SKILL.md "No AI Tells" L96-117) and the 7-dimension CRO diagnosis in `marketing-skills:cro` (SKILL.md L38-114). This study does not restate them; it adds corpus evidence, landing-page-specific tells, and the runtime procedure. Survey entry: installed-skills-survey.md L132-137.

## 1. Quantitative overview (18 full pages unless stated)

| Metric | Result | REFs |
|---|---|---|
| Sections per page (artifacts removed) | median 11, mean 11.1, range 8-16 | 001 9, 002 9, 003 8, 004 15, 005 12, 006 12, 007 10, 008 8, 009 10, 010 12, 011 9, 012 12, 013 12, 014 14, 015 14, 016 9, 017 8, 018 16 |
| Hero H1 length | median 4 words, range 2-10 (n=18) | shortest 005 (2), longest 009 (10) |
| Hero sub length | median 17 words, range 5-32 (n=17; REF-005 has none) | 006 5, 012 7, 015 9 ... 011 32 |
| Hero sub names something concrete (feature noun, number, platform, integration) | 13 of 17 | vague: 001, 007, 010, 012 |
| H1 ends in a full stop | 11 of 18 | 001, 002, 003, 004, 007, 010, 011, 012, 014, 016, 017 |
| H1 addresses the user ("you/your") | 7 of 18 | 003, 009, 010, 011, 013, 014, 016 |
| H1 contains the product name | 2 of 18 (003, 018); concepts 019, 030, 033 | |
| H1 states a problem | 0 of 18; 1 of 9 concept designs (REF-024) | |
| Hero-body CTAs | 0: 001, 005, 014 (nav pill only); 1: 007, 008, 009, 011, 013, 015, 016 (016 adds a guarantee link); 2: 002, 003, 004, 012, 018 (two buttons), 006 (button + store badge), 010 (button + news pill); 3 sign-up options: 017 | |
| Primary CTA label length | median 3 words, range 2-5 | |
| Closing CTA repeats the hero label | at least 8 of 16 (002, 003, 007, 008, 009, 010, 016, 018) | OBS-007-002, OBS-008-034, OBS-009-031, OBS-010-031, OBS-002-028 |
| Closes with no button at all | 2 of 18 (005 by design, 015 closes on a wordmark) | OBS-005-038, OBS-015-031 |
| Proof or risk-reversal element inside the first viewport | at least 8 of 18 | 004, 006, 007, 011, 013, 014, 016, 018 (OBS-004 sub, OBS-006-008, OBS-007-003, OBS-013-005, OBS-014-007, OBS-016-006) |
| Any third-party proof section (logo wall, awards, testimonials, stats) | 13 of 18; none: 002, 003, 005, 009, 017 | |
| Pricing section | 6 of 18 (003, 004, 007, 009, 011, 018) | |
| FAQ section | 8 of 18 (003, 004, 006, 007, 008, 011, 016, 018) | |
| Pages with both pricing and FAQ where pricing precedes FAQ | 5 of 5 | |
| Testimonials (wall or single) | 8 of 18 (004, 006, 007, 010, 012, 013, 014, 016) | |
| Human maker line in footer or close | 6 (005, 006, 009, 011, 016, 018) | OBS-009-032, OBS-011-035, OBS-016-031, OBS-018-033, OBS-006-034 |

## 2. Headline-formula taxonomy (18 live H1s, verbatim)

| # | Formula | Verbatim examples | Count | Why it works / where it fails |
|---|---|---|---|---|
| F1 | **Two-beat pair**: two short sentences, the second resolves the first | "Vibe-code anything. Secure everything." (REF-002, 022) · "You talk. Vovy builds." (003) · "All your trip details. Finally, in one place." (014) · "Your Dock. Reimagined." (016) · "Your beautiful freelance toolkit. From sending proposals to getting paid" (009) | 5 | The pair gives display type a built-in line break and a rhythm; the antithesis (002) or cause-effect (003) defines the product by two verbs. Fails when the second beat is filler ("Reimagined."). 016 is rescued only by its concrete sub. |
| F2 | **Literal category statement**: say what it is | "The open source screen recorder for everyone." (004) · "Interior Design, All In One Place." (012) · "Your Connected Health Coach" (013) · "steps & water" + "two habits. one simple tracker" (006) | 4 | Passes the 5-second test with no help. Cheapest formula; collides with competitors unless the noun is narrow (006 is the narrowest). |
| F3 | **Metaphor or craft claim** | "Your shortcut to everything." (010) · "Engineered for Creativity" (015) · "Software for business, reimagined." (001) | 3 | Carries voice, loses specificity; works only because the product visual and sub do the explaining (015 sub: "the first video editor you can build on"). 001 fails the swap test. |
| F4 | **Outcome with a resolved verb** | "All the work around meetings, handled." (017) · "Your apps, run by agents." (011) | 2 | Names the end state, not the feature; the participle ending ("handled", "run by") reads as finished work. |
| F5 | **Rank or proof in the headline** | "#1 Undetectable AI for Meetings" (008) | 1 | Fast, but the rank is unsupported on the page (A2: stats are unsupported claims, REF-008 weakness). Needs a source to be believable. |
| F6 | **Headline as component / greeting** | "Create content on [toggle] Easy Mode." (007) · "meet [pixel cat] dusk bot" (018) | 2 | The inline object shows the product in the sentence. Brand-specific; needs a real asset (OBS-007-005, OBS-018-004). |
| F7 | **Chapter title** (no sell) | "conversation design" (005) | 1 | Editorial, no conversion intent; legitimate only on essay pages. |

Concept heroes (not counted above):

| Formula | Examples | REFs | Reading |
|---|---|---|---|
| Template with slots | "Make Your Business Payment Fast and Secure, with Gabrun" · "Make Better Payments Fast and Secure" | 019/020/030, 031 | Two designs share one headline (OBS-031-010). A template that two unrelated brands can use fails the swap test by construction. |
| Problem question + dismissal | "Forgotten subscriptions? Never again." | 024/025 | The only problem-led headline in the corpus; strong because the sub is mechanism-specific (see 3). |
| Brochure enthusiasm | "Experience The Magic Of Flight!" · "The product team's secret weapon, Meet Monopol!" | 021, 033 | Title Case, exclamation marks, "magic"/"secret weapon". Slop (section 8). |
| Platitude with contrast | "Focus in a Constantly Distracted World" | 032 | "World" opener (ai-tells "era opener") plus abstract noun. |
| Deadpan period voice | "A new kind of bliss" | 027 | A joke that works because the whole page is the joke (OBS-027-013). |
| Literal job | "Place for your tickets, booking and documents" | 029 | Clear, grammatically clumsy; the plain-literal formula of F2. |
| Two-beat | "Your business. In full flow." | 028 | F1 with a generic second beat. |

**Pattern.** Of the 9 concept designs, 5 carry headlines that fail a swap test or lean on ai-tells (Gabrun, Paywize, UIXSHUVO, Railroad.ai, Monopol). Of 18 live pages, 3 do (001, 008 partly, 016's second beat). Live products have constraints (a real product to name) that concept authors skip. The concepts' strongest copy (REF-024, REF-023) also comes from the concepts that know the product's job.

**Casing and punctuation system.** Live pages commit to one system and apply it to H1, H2 and CTA: sentence case with full stops (11 pages), lowercase (005, 006, 018), Title Case (012, 013, 015, 008 mostly). Concept slop is disproportionately Title Case with "!" (019, 021, 031, 032, 033). Cluster observation, not causal.

## 3. Subheadline patterns

| Pattern | Verbatim | Words | REFs |
|---|---|---|---|
| Mechanism sentence | "Build internal software with AI. Atlas secures every app with SSO, role-based access and audit logs." | 16 | 002 |
| Source + action + outcome | "CentryAI scans your Gmail or iCloud inbox, finds every subscription you're paying for, and tells you which ones to cut." | 22 | 024 (best in corpus: names input sources, action, decision) |
| Definition by analogy | "Vovy is a computer use agent that works like a technical co-founder. Say what you want and watch it build in any app on your computer." | 26 | 003 |
| Pain then product | "AI made building apps possible for anyone. Running them is still a challenge. Appdeck is an agentic brain that knows your app inside out and grows it to your next revenue goal." | 32 | 011 |
| Feature inventory | "Flights, stays, activities, expenses, and documents organized." (first sentence of a 27-word sub) | 27 | 014 |
| Micro-tagline (<10 words) | "two habits. one simple tracker" · "Do it all, much faster, with AI" · "Butter, the first video editor you can build on." | 5-9 | 006, 012, 015 |
| Proof folded into sub | "...Trusted by 100,000+ teams and creators, and free to start." | 30 | 004 |
| Platform + objects | "Save and switch your macOS Dock layouts, or add a separate Dock with widgets." | 14 | 016 |
| Vague aspiration (weak) | "Our engineers streamline customized solutions to make your business work better, faster, and most importantly, for you." | 17 | 001 |
| Vague aspiration (weak) | "Cut through the noise of notifications, endless feeds, and constant interruptions. Learn how to reclaim your attention and do meaningful work that truly matters." | 27 | 032 (concept) |

**Rules of thumb from the data.** Median 17 words; 13 of 17 live subs contain a nameable noun (SSO, Gmail, macOS Dock, wearables, PDFs). The four vague subs (001, 007, 010, 012) are exactly the pages whose analyst notes flag generic copy or feature walls. A sub that carries the mechanism (002, 016, 024) lets the H1 be shorter or more voiced (F1, F3). The H1 can be a metaphor only if the sub is literal (015, 016); two vague layers fail (001).

## 4. CTA language, pairing and microcopy

**Hero primary labels (live pages, verbatim):** "Request early access" (002) · "Email me the Mac link" (003) · "Download free for Linux" (004) · "Download Now" (006) · "Try for free" (007) · "Get for Mac" (008) · "Join beta" (009) · "Download for Mac" (010) · "Connect my app ->" (011) · "Try Rayon for free" (012) · "Download on the App Store" (013) · "Get Started" (015) · "Get Dockset" (016) · "Sign up with Google / Microsoft / email" (017) · "download for free" (018) · "Vote for your city ->" (023). Nav-only: 001 "LET'S TALK", 014 "Get the app".

| Class | Pages | Note |
|---|---|---|
| Verb + product/platform ("Get Dockset", "Download for Mac") | 004, 006, 008, 010, 016, 018, 013 (badge) | 7: the platform in the label pre-qualifies the click (003 "Email me the Mac link" pre-empts the Windows user). |
| Access gate ("Request early access", "Join beta", "Connect my app") | 002, 009, 011 (+003) | Pre-launch or high-commitment. 011 turns the CTA into a task input (OBS-011-005). |
| Trial or free ("Try for free") | 007, 012, 017 | |
| Generic ("Get Started", "Download Now") | 015 ("Get Started"); 006 ("Download Now", rescued by the App Store badge beside it) | "Get Started" is banned by the copywriting skill (SKILL.md L192-195). 004 and 018 use "Get Started" as a secondary mid-page label. 2 of 16 live hero primaries are generic. |
| First-person label ("Email me", "Connect my app") | 003, 011 | 2 of 16. |

**Pairing.** Primary is filled and dark or brand-coloured (black pill: 011, 014, 015, 016, 018; blue bevel: 003, 004, 008; vermilion: 012). Secondary is ghost, white or outlined. Secondary jobs: *explore* ("Watch the keynote", "See how it works", "See how Cap works": 002, 003, 004), *sales assist* ("Book a demo": 012), *social/community* ("star on github": 018), *risk reversal as a link* ("14-day money-back guarantee": 016), *news* ("Introducing Raycast MCP ->": 010). Seven pages ship one button only (007, 008, 009, 011, 013, 015, 016). Weakness notes: 007 repeats "Try for free" 6-7 times with no secondary (A1); 017 offers three sign-up methods plus three nav CTAs and reads crowded (A4); 012 carries about 13 CTA labels, 6 of them "Learn more" (A3 REF-012 CTA list).

**Microcopy beside the button (risk reversal).** REF-016 price "From $14.99 - One-time purchase" and the guarantee link, y 720-758 (OBS-016-006). REF-017 "No credit card required". REF-011 "7 days free, no card". REF-024 "7-day free trial - No bank account needed", 15 px below the badges (OBS-024-005). REF-023 vote counter and avatars: **OBS-023-CO-1** orange button bottom y=520, first proof ink y=549 on the 1847x977 original, a 29 px gap (PIL, VERIFIED). REF-013 rating line directly under the badge (OBS-013-005).

**Closing label.** At least 8 of 16 closing CTAs repeat the hero label (see section 1); variants exist (018: "download for free" + "get dusk cloud"; 004: "Upgrade to Cap Pro" + "Download for free"). The repetition is the learned target; the final band changes the ground and the headline, not the verb.

## 5. Proof devices and where they sit

| Device | Pages | Placement | Note |
|---|---|---|---|
| Proof chip or pill above/under H1 | 007 ("Loved by 40k+ creators", OBS-007-003), 014 trust trio under sub (OBS-014-007), 013 rating under badge (OBS-013-005), 004 stat inside sub, 018 platform pill, 032 "10K+ already subscribed" (concept) | y < 700 | The only placement that precedes doubt. |
| Awards/laurels | 006, 014, 013, 007 | hero, then again as stat row and card strip (006) | REF-006 stacks 2 large + 9 micro laurels + press row before explaining anything (OBS-006-008, -010, -012); micro-laurels at 13 px are decoration. |
| Logo wall immediately after hero | 007, 011, 012, 013, 015, 018 (6 of 8 logo walls); awards-press after hero: 006, 014 | pos 0.10 median | 8 of 18 pages put a proof strip right under the hero. Only 001, 012, 015 show customer logos; 006 press; 007 deal partners; 011, 013, 018 are integration or compatibility logos (trust by association, A1 shared pattern 7). |
| Real product output as proof | 002, 003, 008, 011, 015, 017, BM-A | in the hero and sections | Mock data with specific numbers ($96,000, 1,200 leads; "Q2 Hiring Review", "$150 deposit"), example commands ("Put my app live"). A4 principle 7: prove with output, not logos. |
| Counts and metrics | 004 (100,000+), 008 (300ms, 95%, 12+ languages), 010 (99.8% crash-free, 37k Slack), 006 (175+ countries, 4.7) | mid page, stats rows | 008's stats lack a source (weakness). 025 concept: "0 bank accounts required" is risk reversal styled as a metric (OBS-025-008). |
| Testimonials | 004 (9 X quotes with handles, late: OBS-004-029), 010 (three named people, boxed active card, OBS-010-022), 014 (9 review cards with source and date), 016 (3 short @handle quotes, OBS-016-026/027), 006 (one review, OBS-006-023), 007 (3 laurel review cards) | pos 0.64 median for walls | Quality depends on name, source, date. 012's quotes are 7 unlabeled faces; 016's are thin but real. |
| Human artefact in place of proof | 009 founder memo with name, photo, signature (OBS-009-030, **OBS-009-CO-1** below) · 016 first-person "I add new widgets regularly" · 018 honest "numbers shown are samples" | late page | A5 principle 10: replace missing external proof with a human artefact, add counts as the product matures. |
| Security/compliance seals | 004 (SOC 2 Type II, ISO 27001, HIPAA), 013 (HIPAA, SOC 2), 002 (dark band), BM-A | mid-late | Answers the data-trust objection (section 9). |
| Honesty disclosure | 018 footer; BM-A "Sample data" label | footer / inline | The only pages that tell the reader which numbers are illustrative. |

**What is absent matters.** REF-002 (early access), 009 (beta), 003 and 017 have no customer proof, and 002's record flags that trust "relies entirely on copy". REF-017's record lists no logo wall, quotes or numbers on a Calendly page (probably a capture void; UNKNOWN).

## 6. Section-order statistics (18 full pages)

Frequency (pages containing the type, n=18) and median normalized position (0 = first section, 1 = last), artifacts removed:

| Section type | Pages | Median position | REFs |
|---|---:|---:|---|
| hero | 18 | 0.00 | all |
| footer (record type) | 15 (17 by OBS: add 006, 011) | 1.00 | |
| final-cta | 16 | 0.89 | not: 012, 015 |
| feature-card-grid | 13 | 0.44 | 002, 003, 004, 005, 007, 008, 009, 012, 013, 014, 015, 016, 018 |
| product-showcase | 10 | 0.38 | 001, 002, 006, 008, 009, 010, 011, 014, 015, 016 |
| feature-alternating | 9 | 0.38 | 003, 004, 009, 010, 012, 014, 015, 016, 017 |
| logo-wall | 8 | 0.10 | 001, 006, 007, 011, 012, 013, 015, 018 |
| faq | 8 | 0.79 | 003, 004, 006, 007, 008, 011, 016, 018 |
| pricing | 6 | 0.67 | 003, 004, 007, 009, 011, 018 |
| testimonial-wall | 6 | 0.64 | 004, 007, 012, 013, 014, 016 |
| manifesto-statement | 6 (13 occurrences, 005 has 6) | 0.27 | 005, 006, 009, 010, 015, 018 |
| feature-bento | 6 | 0.36 | 007, 008, 010, 011, 013, 018 |
| integrations | 5 | 0.40 | 002, 003, 007, 010, 018 |
| feature-tabs | 5 | 0.36 | 004, 006, 013, 015, 017 |
| how-it-works-steps | 4 | 0.41 | 002, 009, 011, 018 |
| security-compliance | 3 | 0.43 | 002, 004, 013 |
| download-platforms, gallery | 3 each | 0.80, 0.68 | |
| use-cases, awards-press, stats, testimonial-single, community, interactive-demo | 2 each | | |

**What follows the hero:** logo-wall 6, awards-press 2, product-showcase 2, feature-card-grid 2, feature-tabs 2, manifesto-statement 2, integrations 1, feature-bento 1. A proof strip (logo wall or awards) is the second section on 8 of 18 pages.

**What precedes the final CTA (16 pages):** FAQ 7 (003, 006, 007, 008, 011, 016, 018), testimonial-wall 2 (013, 014), and one each: value-statement (001), use-cases (002), migration banner (004, right after its FAQ), resources (005), founder note (009), developer blueprint grid (010), gradient interlude (017). So FAQ sits directly before the close on 44 % of pages with a final CTA and at normalized position 0.71-0.91 on all 8 FAQ pages (the 004 migration banner is the single intervening item).

**Dominant skeleton (strong default).** hero -> proof strip (if proof exists) -> 3-5 feature sections of mixed form (grid, alternating, bento, tabs, showcase) -> trust/integration band (002, 004, 013, 010) -> testimonials -> pricing -> FAQ -> final CTA -> footer. Deviations are the information:

- **Short, one-idea pages (8-9 sections):** 002, 003, 008, 016, 017, 001, 011. Fewer sections, each larger.
- **Long, many-modes pages (14-16):** 004 (three modes plus AI plus agents plus compliance), 014 (nine feature chapters), 015, 018. They stay readable by varying form, not by shortening.
- **No-pricing, no-FAQ pages (9 of 18):** 001, 002, 005, 010, 012, 013, 014, 015, 017. Plausible reasons (INFERENCE, WEAK): download-led apps (013, 014) send the ask to a store listing, and 002 is early access; some of these sections may sit in capture voids (013, 015, 017, 010).
- **Narrative before features:** a manifesto/statement section inside the first 20 % of the page on 009, 010, 015, 018 (006 places it mid-page, position 0.45); median position over all manifesto sections 0.27.

## 7. Narrative arcs (with REFs)

| Arc | Opens by | Evidence | Where it fits |
|---|---|---|---|
| **Product-led** | Promise plus product UI, then modules | 001, 002, 004, 007, 008, 012, 013, 014, 016, 017 (10 of 18) | Default; most products have a visible UI. Risk: uniform anatomy (004 runs one section grammar 7 times, OBS-004-036; 014 nine times, OBS-014-032). |
| **Demo-led** | The hero is a working or state-driven demo; the page walks through states | 003 (voice prompt then app, example commands), 008 (live notes), 011 (pinned stepper, interactive demo), 015 (real editor), 022 (state change), BM-A (clickable cited numbers) | Products whose value is a process. The demo is the proof. Needs a static fallback (A1, A3, A4 principle: voids). |
| **Problem-led** | Names the pain before the product | 024/025/026 concepts ("Forgotten subscriptions? Never again.", "Small leaks. Big savings.", "You forgot you had them. Your inbox didn't."); partial: 009 (sub: "Forget emailing PDFs, late payments"), 011 (sub: "Running them is still a challenge"), BM-C ("You killed a plant once.") | Pain-removal products. Absent from live H1s (0 of 18). Strongest in 024, whose problem line sits beside a mechanism sub. |
| **Manifesto-led** | A worldview statement at heading scale before features | 015 ("Butter [swoosh] is the first video [logo] editor..." with 6 inline 3D tiles, OBS-015-009), 018 (3-line statement with 5 inline pixel icons, OBS-018-012), 006 ("What makes us stand out"), 010 (values), 009 (intro) | Brand-led, craft or indie products. Pair with real product visuals after the statement or it floats (015's 470/746 px gaps, OBS-015-010). |
| **Chapter/story-led** | Sequential chapters, one statement each; field colour flips mark chapters | 005 (sky / white / night; 6 manifesto statements; no nav, no CTA), 017 (Book / Prep / Capture / Follow up lifecycle), 013 (day-in-the-life headings), 018 (meet -> jobs -> where it lives -> free -> setup) | Editorial and onboarding-shaped products. 005 shows the cost: no nav, no CTA, copy unreadable in stills (1.41:1). |
| **Proof-first** | Awards or social proof before explanation | 006 (laurels before explanation), 014 (laurels under H1), 013 (compatibility and ratings first) | Apps with real store awards. 006's overload is the warning. |
| **Action/event page** | One question, why, act, live evidence | 023 (question, 29 px to proof, live counter, map as horizon) | Single-action pages. Hero is the page. |

BM baselines run **product-led** (BM-A: promise -> connectors -> problem -> three values -> Slack Q&A -> steps -> security -> quotes -> FAQ -> signup) and **problem-then-product** (BM-C: hero -> ticker -> "You killed a plant once." -> demo -> hospital -> Pip -> reviews -> pricing -> FAQ -> download). Both are the dominant skeleton with the same anatomy repeated (RED R3).

## 8. How editorial, minimal and experimental pages communicate differently

| Mode | REFs | Copy behaviour | Transferable lesson |
|---|---|---|---|
| **Editorial / essay** | 005 | Lowercase noun-phrase chapter titles ("conversation design", "emerging trends"); thesis sentences at 64-88 px; first-person essay voice ("I spent 2 months on this"); one statement per chapter; no nav, no CTA; closes "Any thoughts?" with a personal credit | Copy is the visual. The unit is a sentence that can sit at 88 px. Scroll-linked word reveals (OBS-005-009) pace the reading but must have a readable still state. |
| **Minimal / typographic** | 011, 015, 016, 018, 023 | Short claims with full stops; headings that are full sentences; one idea per section; vocabulary of the product's own objects (blocks, bots, dock); no hype adjectives (015); honesty ("samples", "the bots did most of it") | Restraint is a voice: claim, one concrete line, stop. Proof is output, not adjectives. |
| **Dark technical** | 010 | Terse imperatives ("Take the short way."); white lead sentence, grey follow-up (A5 principle 11); command-literate jokes ("Stop playing Clipboard ping pong"); counts as proof (99.8% crash-free); a second visual and copy register for developers (OBS-010-028/029) | Write for the keyboard reader: short, literal, one wry line per section. |
| **Retro / playful / personified** | 003, 018 | Product personified ("what to know about me", named bots); example commands as proof; lowercase (018); mascot inline in the H1 (003) | Voice is the brand: first-name product, plain verbs, jokes that explain ("meet your first bot. it could be working in two minutes. free on your own computer." OBS-018 close). |
| **Apple product marketing** | 006, 014 | Short benefit pairs; awards and press under the H1; "Finally"; feature name in colour over benefit in black (014: "Plan Smarter" / "Sync with Your Calendar") | A two-register heading (label + benefit) scans fast; needs a distinct label colour, and 014's flat scale shows it can flatten the page. |
| **Atmospheric / glass concepts** | 019-021, 027-033 | Aspirational one-liners, Title Case, exclamation, invented round numbers | The visual register is strong; the copy register is where the trend is weakest (section 10). |
| **Warm indie** | 009, 016 | First-person founder note, "rad as heck, I know!", domestic metaphors ("Make yourself at home.") | Warmth substitutes for third-party proof only when the human is named and findable. |

**OBS-006-CO-1** | footer, section "What makes us stand out" | observed | VERIFIED | The same GO Club page that wins on proof density also ships "Nothing loud. Nothing bloated. Just a calm companion." and "Soft colors that don't demand attention. Playful moments that make the app feel alive. Smooth transitions that make interactions feel natural." (REF-006 crop `REF-006_standout-copy_y3660-4100.jpg`): a negation fragment trio and a reflexive triple. White 22 px body on black, 3-5 long lines centred. Shipped pages tolerate the tells when proof and product carry the page; the copy walls repeat what visuals already show (record weakness).

## 9. Feature -> benefit transformation (corpus examples)

| Feature (what it is) | Shipped line | Technique | REF |
|---|---|---|---|
| Scheduled autonomous agents | "Works while you sleep." | Benefit phrased as a lived moment; the card title is the benefit, the mechanism follows | 011 |
| Approval step for agent actions | "Nothing big ships without you." | Control stated as a promise; the UI shows Approve/Decline instead of a security paragraph | 011 |
| Instant share link | "Stop recording. The link is already copied." | Two beats in the user's moment; the feature (link on stop) is the second beat | 004 |
| Voice control | "Hold fn + Control. Say what you want." | The how-to is the headline and the final CTA | 003 |
| Inbox scan | "You forgot you had them. Your inbox didn't." | Irony names the cause of the pain | 026 |
| Full platform included | "Every app comes with the whole platform." | Inclusion as the benefit (A1 REF-002 formula) | 002 |
| Calendar sync | "Plan Smarter" over "Sync with Your Calendar" | Tag + benefit | 014 |
| Free price | "free" at 316 px (OBS-018-024) | The offer as the image | 018 |
| Meeting lifecycle | Book / Prep / Capture / Follow up | Verbs as chapter navigation | 017 |

**Recipe.** (1) Write the feature in the product's nouns. (2) Name who feels it and when. (3) State the outcome in the user's words. (4) Put the mechanism in one sentence under the heading. (5) Add a proof object (mock UI with specific data) rather than an adjective. Anti-recipe: "powerful tools for seamless workflows" (restates a category, names nothing).

## 10. Objection handling (what each page answers and where)

| Objection | Device | REF |
|---|---|---|
| "Is it worth the money?" | Price at the hero (3 words + guarantee link) · plain pricing with competitor fee comparison (1% vs 20%) · "$0, forever, every feature, no trial timer" · "Every module on every plan" | 016 (OBS-016-006), 009 (OBS-009-029), 018, 011 |
| "Is it safe?" | Dark security band · SOC 2 / ISO / HIPAA seals · approval UI | 002, 004, 013, 011 |
| "Can I leave my old tool?" | "Import from Loom", "Import from TripIt/TripCase", alternative-to page | 004, 014 |
| "Is it for me / do I need skills?" | FAQ "Do I need to know how to code?" · "I have killed plants before. Is this for me?" | 003, BM-C |
| "Is it real?" | Honest disclosure of sample data · founder memo · "Made in India / DESIGNED BY HUMANS, NOT ALGORITHMS." | 018, 009, 006 |
| "Does it work on my platform?" | Platform in the CTA label · "Download for Linux" · compatibility row | 003, 004, 013 |
| "What if I need a human?" | "BOOK A FOUNDER CALL" button · "a human answers" | 003, 004 |
| "Is it working?" | "All systems operational" pill | 008 |

Placement logic: price and guarantee at the first button; compatibility next to the platform CTA; trust and security mid-page after features; process objections in FAQ directly before the final CTA (section 6). FAQ sizes: 4 (003), 5 (007), 6 (006, 008), 8 (018), 9 (016), 10 (004), 17 plus an AI input (011).

## 11. Pricing presentation (6 pages)

| Page | Structure | Highlight | Toggle | Headline |
|---|---|---|---|---|
| 003 | 2 cards, $30 / $100 | Inverted blue gradient plus "Most popular" | Monthly/Yearly, "SAVE UP TO 33%" | "Simple pricing." (7-day trial under) |
| 004 | 3 cards: free / $58 one-time / $12 per user per month | "Best value" chip plus blue button | Annual/Monthly | "Simple, honest pricing" |
| 007 | 2 cards, $19.99 / $39.99 | Blue gradient, 2 px border, "Best deal" | Annually "Save 33 %" | "Try Artec completely free." |
| 009 | One sentence ("as low as 1%") plus 20 % competitor blockquote | Scalloped badge | none | "Pricing? Glad you asked." |
| 011 | 3 cards by size: $48 / $150 / $450 | Solo and Scale grey, middle inverted | Monthly/Yearly, "2 months free" | "Every module on every plan. Pick the size that fits." |
| 018 | 3 cards: $0 / $20 / $50, pixel scene headers | none (weakness: identical white pills) | monthly/yearly, "2 months free" | "start free. add dusk cloud to keep it always available." |

Facts: toggle on 5 of 6; a discount chip on the toggle in 4 of 5; recommended tier marked in 4 of 6 by inversion, gradient or chip (never a new hue); pricing precedes FAQ in 5 of 5 pairs; three of six headlines lead with "free" or trial rather than price. Plan headlines promise ease ("Simple", "honest", "glad you asked") on 3 of 6, which is a claim the grid must then earn. Price numerals sit at 44-56 px (OBS-004-030, -022, OBS-018-025). In-hero pricing (016) and sentence pricing (009) are legitimate for one-time or fee-based products.

## 12. Final CTA and footer: the ownable sign-off

**Final CTA headline types (verbatim):**

| Type | Examples | REF |
|---|---|---|
| Promise echoed as instruction | "Hold fn + Control. Say what you want." · "Take the short way. Download and use Raycast for free." · "Make your next video with Artec." · "Make yourself at home." · "Let everyone build. Keep IT in control." | 003, 010, 007, 016, 002 |
| Reframe of the promise | "Meeting AI that helps during the call, not after. Try Cluely on your next meeting today." · "Grow your freelance business with Portal. Join beta now." | 008, 009 |
| Invitation or future | "Bring the whole fleet aboard." · "Ready When You Are" · "Your next trip starts here" · "meet your first bot." | 011, 013, 014, 018 |
| Bare action | "Let's talk" (100 px) | 001 |
| Generic readiness question | "Ready to upgrade how you communicate?" | 004 (mid-page banner is better: "Try it on your next recording") |
| Human sign-off | "Any thoughts?" | 005 |

Final headline size relative to H1: larger in 004 (80 vs 62 px, deliberate), 001 (100 px); same in 014, 009; smaller in 003, 008 (28 px vs 80; A2).

**Footer/sign-off elements (what makes the ending ownable):**

| Element | REF | OBS |
|---|---|---|
| Oversized brand mark cropped by the page bottom | 003 (pixel wordmark plus mascot, 1070 px wide), 006 (330 px wordmark over a runner illustration), 007 (1450 px "ARTEC"), 015 (full-width script wordmark replaces the CTA), 016 (octopus silhouette bleeding off the CTA band) | OBS-003-028, OBS-006-034, OBS-007-032, OBS-015-031, OBS-016-030 |
| Scene or illustration finale | 018 (pixel sea with about 20 bots and sailboats), 009 (painted mountain bookends hero sky), 005 (night with crescent moon), 013 (flat-lay of real objects around the phone) | OBS-018-032, OBS-009-033, OBS-005-037, OBS-013-029 |
| Hero-asset echo | 007 (iPhone overflowing the panel), 008 (keycaps), 010 (keyboard lit at C-V-B), 002 (same two pills), 009 (app icon + hero structure) | OBS-007-030, OBS-008-029, OBS-010-031, OBS-002-028, OBS-009-031 |
| Human maker line | 018 "made at dusk. the bots did most of it. the bots, chats and numbers shown on this page are samples." · 009 "With much love from Berlin, Germany" · 011 "Made with heart by @jurree" · 016 "Made by benja" · 006 "DESIGNED BY HUMANS, NOT ALGORITHMS." · 003 founder-call button | OBS-018-033, OBS-009-032, OBS-011-035, OBS-016-031 |
| Footer is a plain link grid (the CTA band above may still echo the hero) | 002, 008, 010 (65 links), 013, 014, 017 | counter-examples; REF-012's footer repeats the hero line and adds buttons (OBS-012-037) |

Findings: 13 of 18 pages end with at least one ownable element in the CTA band or footer (003, 005, 006, 007, 008, 009, 010, 011, 013, 015, 016, 018, 002); none in 001, 004 (faint watermark only), 012, 014, 017. The sign-off is strongest when it repeats the hero asset or palette (A1 principle 8, A5 principle 9), changes the ground (A2 principle 10: fade, band, dark mass), and carries one human line. Contrast failures ruin it (011 final CTA 2:1, 014 grey button on black, 006 weak badge-only CTA).

**OBS-009-CO-1** | section founder memo | observed | VERIFIED | REF-009 founder memo (crop `REF-009_founder-memo_y7360-8080.jpg`): four paragraphs of generic phrases ("passionate", "journey", "build something amazing together") but a named human (Roman Tesliuk, "Maker of Portal"), photo and handwritten signature on a tilted paper card. The form carries the trust; the words alone would fail a swap test.

**OBS-018-CO-1** | final CTA | observed | VERIFIED | REF-018 close (crop `REF-018_final-cta-footer_y10180-11487.jpg`): H2 "meet your first bot." with two lines under it ("it could be working in two minutes. / free on your own computer."), two buttons (black "download for free", white "get dusk cloud"), then the sea. The sub states time and cost in 17 words; the footer's final mono line discloses sample data.

## 13. AI-slop copy patterns found in the corpus and baselines (tells, with evidence)

Bans and caps already defined in `marketing-skills:copywriting` (`references/ai-tells.md`: structural patterns 1-13, openers table, marketing-phrases table, vocabulary list). This section adds what the corpus shows.

| # | Tell | Where seen | Why it fails |
|---|---|---|---|
| T1 | Hero template with slots: "Make Your [noun] [adj] and [adj], with [Brand]" | 019/020/030, 031 (same lineage); 033 "The [team]'s secret weapon, Meet [Brand]!" | Fits any brand; two designs share one headline (OBS-031-010). |
| T2 | "Reimagined / redefined" tails | 001, 016 (ai-tells "X, reimagined" is a Ban) | Says "new" without saying how. 016 survives only through its concrete sub ("Save and switch your macOS Dock layouts"); 001's sub is also vague. |
| T3 | Empty intensifier plus abstract noun | 032 "do meaningful work that truly matters"; 033 "supercharge productivity with ease", "effortless automation", "trusted platform", "next-gen productivity solutions"; 028 "without the boundaries" | Names no object. Cap/Ban vocabulary in ai-tells. |
| T4 | World/era opener | 032 "Focus in a Constantly Distracted World" | ai-tells "era opener". |
| T5 | Invented round numbers presented as proof | 019 "+10,000 users", 024 chips, 033 "10X", "42%", "More than 20,000 users already joined!" (**OBS-033-CO-1**: verified in the image under the widgets), 030 "+10k", 028 invented logo wordmarks | Unverifiable; BM-A labels sample data, 018 discloses samples. |
| T6 | Exclamation marks and Title Case brochure voice | 021 "Experience The Magic Of Flight!", 033 "Meet Monopol!", 031/032 Title Case | Reads as template residue. |
| T7 | Run-on or ungrammatical copy | 033 "Organize, prioritize and control track your tasks"; "Unlock effortless automation Your gateway to effortless automation connect your favourite apps"; 009 typos ("Recieve", "paid our to") | Unreviewed copy kills the "beautiful/precise" promise. |
| T8 | Negation or reflexive-triple structure | 006 "Nothing loud. Nothing bloated. Just a calm companion."; 026 "No bank login, no spreadsheets, no manual entry"; 009 "Forget emailing PDFs, late payments, or not hearing back"; BM-A "No dashboard to learn and no ticket to file."; BM-A "No black box." | ai-tells bans these (#2, #7). Legit when the absence is the product (026's "no bank login" is the privacy differentiator); then state it once, plainly, beside the CTA (024 "No bank account needed"). |
| T9 | Section labels in place of claims | 006 "Features", "What makes us stand out", "Frequently Asked Questions"; BM-A "Questions / Before you start."; BM-A "From the people who read it" | A label spends a heading on nothing; the claim-style H2s (011, 002, 004, 017) let the H2 chain carry the story. |
| T10 | One rhetorical device on every H2 | BM-A: 4 of 8 marketing H2s are short two-beat or aphorism lines ("Three things, done carefully." "Built to be checked." "Trusted because it shows its work."); BM-C: 5 of 6 H2s carry a wry second beat or pun ("Free to start. Plus when your jungle grows." "Good questions, asked by people who have lost a plant.") | Uniform rhythm (ai-tells #9). Strong voice, applied identically, becomes a tic; RED R3 and R4 show the structural twin (eyebrow, numbered 3-grid). |
| T11 | Grids of identical CTAs | 012 (13 labels, "Learn more" x6), 007 ("Try for free" x6-7 with no secondary) | Repetition without a job. |
| T12 | Aspirational filler in founder/about voice | 009 memo ("journey", "passionate"), 032 | Humanized only by a real name and signature (OBS-009-CO-1). |
| T13 | Proof chip with no source | 032 "10K+ already subscribed" | Cannot be checked; the ranking claim in 008 ("#1") has the same problem. |

**What the baselines tell us.** RED R12 is right: BM-A and BM-C copy is specific and voiced ("Net new MRR rose to $48.2k", "This time, it lives.", "I have killed three pothos."). They use only supplied facts and label sample data. Scoring both on dimension 13 would likely land at 4 on voice and clarity. Their failures are structural: the same section anatomy and rhetorical device repeated (T10), generic section labels (T9), logo row as plain words (R9). A skill that "improves copy" by flattening voice would regress them. The skill's contribution is hierarchy, proof placement, CTA architecture and variety, not a rewrite.

## 14. Why it works (taste notes)

- **Two-beat pairs** exploit display type: a 2-line, 30-55 % wide headline (A6 shared patterns) breaks naturally at the full stop; the second beat lands on a new line and the eye gets a payoff. This is also why such pairs collapse when the second beat is empty ("Reimagined.").
- **A literal sub under a figurative H1** is the oldest working split in the corpus (015, 016, 010): the reader gets the feeling and the fact in 3 seconds.
- **Proof within 30 px of the button** works because doubt peaks at the moment of commitment; 023 (29 px), 024 (15 px), 016 (about 20 px under the button) all place it inside one eye saccade.
- **Repeating one CTA label** (007, 008, 010, 016) reduces decision cost: the reader has learned the target and the verb. A single filled button per viewport makes the learned target unambiguous (A4 principle 13 on 017's crowd).
- **FAQ last** answers the final residual doubts at the moment before the ask; pricing first because price is the biggest doubt FAQ rows would otherwise re-ask.
- **Human line in the footer** works because it is the one place on the page where marketing voice can drop; a maker line (016, 018, 009) tells the reader a person is accountable. It reads as sign-off, not claim.
- **The concepts' weak copy** is a lesson in what "design-first" costs: when the headline is the template's placeholder, no amount of visual craft survives rubric dimension 13.

## 15. Runtime method (product -> user -> value -> conversion -> hierarchy -> copy)

This is the procedure the killer-landing skill should run before any HTML. Output is a `copy-brief` block saved with the direction doc, so the reviewer can check the page against it.

### Step 0. Product facts (inputs; nothing invented)

Record what was supplied: category noun, what it does in one verb phrase, who uses it and in what situation, mechanism, differentiator (what a competitor page cannot say), available proof (customer names, counts, ratings, awards, quotes, security attestations), price and offer, risk reversal, the primary action and its real destination. Anything missing is written `[NEED: x]` and handled by COPY-007 (no invented facts). BM-A did this ("Only supplied facts are used").

### Step 1. User and moment

One sentence: *[role] who [trigger situation] and currently [workaround]*. The trigger decides what the H1 must answer in 5 seconds. Pick the dominant objection (price, trust, switching cost, skill, platform) from section 10.

### Step 2. Value proposition (internal; never printed as is)

`For [user] who [trigger], [Product] is a [category noun] that [outcome] by [mechanism], unlike [alternative / status quo].` Test: remove the product name; if a competitor could sign it, add the differentiator or flag `[NEED: differentiator]` (copywriting SKILL.md L113).

### Step 3. Conversion design

Pick the single primary action and its entry mechanism from the product type: store badge or platform download (013), access gate (002, 009), task input in the hero (011), trial button (007, 012), email pill (031), vote (023), contact (001). Decide the secondary action's job (explore, sales-assist, community, risk reversal; section 4). Decide the micro-copy that removes the cost objection and where it sits (within ~30-60 px of the button). Decide where the primary repeats (nav, hero, after proof climax, final).

### Step 4. Message hierarchy (the page's reading order)

| Level | Job | Budget (observed ranges, not laws) |
|---|---|---|
| L0 | Category: the page says what kind of thing this is | in H1 or sub, within the first viewport |
| L1 H1 | The promise | 2-10 words, median 4; formula chosen from section 2 |
| L2 Sub | The mechanism, in the product's nouns | 5-32 words, median 17; one sentence by default |
| L3 Micro | Proof or risk reversal beside the button | one line, 12-15 px |
| L4 Section H2s | Read alone, they tell the story | claim sentences, not labels |
| L5 Detail | Mechanism and proof object per section | one proof object per feature |
| L6 Close | The ask restated, same label as hero | 2-8 word headline |

### Step 5. Voice that fits the art direction

Choose the register from the direction doc's archetype, then keep it:

| Archetype (record vocabulary) | Register | Corpus anchor |
|---|---|---|
| clean-light-saas | Plain declaratives with full stops; benefit first; named integrations | 002, 003, 004, 011, 017 |
| dark-technical | Terse imperative, white lead plus grey follow-up, one dry joke per section | 010 |
| editorial | Thesis sentences, lowercase chapter titles, first person, no hard sell | 005 |
| minimal-typographic | Short claim plus one concrete line; product's own nouns; honest disclaimers | 011, 015, 016, 018 |
| playful-3d / retro-nostalgic | Personified product or mascot; example commands; lowercase allowed; wry honesty | 003, 018 |
| apple-product-marketing | Short benefit pairs, tag-plus-benefit headings, proof early | 006, 014 |
| bold-color-block | Plain Title Case promise, practical features | 001, 012 |
| warm-paper-tactile | First-person maker voice, domestic metaphors | 009, 016 |
| atmospheric-sky / glass | Outcome-led; the highest risk of generic copy: demand a mechanism sub and verified numbers | 007, 008, 013, 017; concepts 019, 031-033 as cautions |
| cinematic-photographic | Calm and sparse; the image tells the story; the sub must still be specific | 032 (caution) |

One voice per page: one casing system, one punctuation system, one person (you / we / product name). If the art direction is loud, copy stays literal; if the art is quiet, copy carries personality (the corpus pairs a calm visual field with voiced text in 016, 018, 015).

### Step 6. Section plan

Choose the arc (section 7), then list sections with their *job-question* (what doubt does this section answer?). Follow the skeleton in section 6 unless the product type justifies a deviation (named in the plan). Choose a deliberate form for each section; never more than two adjacent sections with the same anatomy (RED R3). Place proof and objections per sections 5 and 10. Decide the closing element (section 12).

### Step 7. Write, then QA

Draft five H1 candidates, each from a different formula (F1-F6), pick one, then run the checklists below.

### Headline QA checklist (all items checkable from the text)

1. Category or outcome is nameable from the text alone: run the COPY-001 swap-test procedure below (a human 5-second read is an optional extra).
2. 2-10 words; 2 lines at 1440 px, 4 or fewer at 390 px.
3. Swap test: remove the brand name; the line does not work on a competitor's page.
4. No ban-list pattern (section 13, ai-tells.md): no em dash, no "not X, it's Y", no "reimagined/redefined", no "secret weapon", no world/era opener, no exclamation mark.
5. No unsupported superlative or rank ("#1", "best", "leading") unless supplied and visible with its source.
6. Casing and punctuation match the page's one system.
7. Sub: one sentence, 12-25 words unless it is a deliberate micro-tagline, with at least one concrete noun, number, platform or integration.
8. H1 line breaks chosen (`text-wrap: balance` or a manual break); no one-word orphan line.

### COPY-001 swap-test procedure (agent-runnable)

1. Extract H1 and sub with the recipe below. 2. Count H1 words (2-10). 3. Delete the brand tokens named in the copy-brief; the remainder must contain a category or job noun from Step 0 (string match) and must not hit `reimagin|redefin|the future of|all-in-one|powerful|seamless|next-gen|solution` without one. 4. Write the H1 with `[COMPETITOR]` for the brand and answer in the report: names category / names job / carries a differentiator (yes or no each); pass needs the first two yes. 5. Lines: in the page, `h.getBoundingClientRect().height / parseFloat(getComputedStyle(h).lineHeight)` at 1440 and 390 px: at most 2 and at most 4 (the 4 is a baseline: the corpus has no observed mobile line counts).

### CTA QA checklist

1. Label = verb + object, platform or outcome, 2-5 words. Never Submit, Learn More, Click Here; "Get Started" only if nothing more specific is true (see COPY-004).
2. One primary label used identically in nav, hero, after the proof climax and final band (allowed variants: platform name).
3. Exactly one filled/dominant button per viewport; secondary is visibly quieter and has a different job.
4. Cost or commitment microcopy within 60 px under the primary when anything is asked (price, card, time).
5. Primary reappears at least once per ~3 viewports of scroll (3240 px at 1080 high) (SECT-005).
6. Destinations are real: no `href="#"`, no dead form; a placeholder is declared in the notes, not hidden (BM-A NOTES does this).
7. Final headline restates the promise in 2-8 words and is not "Ready to get started?".
8. At 390 px the primary is inside the first 844 px viewport.

### Text extraction recipe (reviewer or builder; stdlib)

```python
import re, html, sys
s = open(sys.argv[1], encoding="utf-8").read()
s = re.sub(r"<(script|style|svg)[\s\S]*?</\1>", "", s)
s = re.sub(r"</?(h[1-6]|p|li|a|button|section|footer|header|div|span|summary|blockquote)\b[^>]*>", "\n", s)
t = [l.strip() for l in html.unescape(re.sub(r"<[^>]+>", "", s)).split("\n") if l.strip()]
open("text.txt", "w", encoding="utf-8").write("\n".join(t))
```

Label zones for COPY-003 (stdlib; tested on the fetched Cluely, Cap and WorkOS HTML, where it listed Cluely's "download on the app store" in nav, hero and final band; zones are positional heuristics, read the output):

```python
import re, sys, collections
from html.parser import HTMLParser
sys.stdout.reconfigure(encoding="utf-8")
src = re.sub(r"<(script|style|svg)[\s\S]*?</\1>", "", open(sys.argv[1], encoding="utf-8", errors="ignore").read())
class P(HTMLParser):
    def __init__(s): super().__init__(); s.stack=[]; s.items=[]; s.cur=None
    def handle_starttag(s, tag, a):
        s.stack.append(tag)
        if tag in ("a","button") and s.cur is None:
            s.cur={"tag":tag,"txt":[],"zone":"nav" if ("nav" in s.stack or "header" in s.stack) else "footer" if "footer" in s.stack else "body"}
    def handle_endtag(s, tag):
        if s.cur and tag==s.cur["tag"]:
            t=re.sub(r"\s+"," "," ".join(s.cur["txt"])).strip()
            if 1<=len(t)<=40: s.items.append((s.cur["zone"],t))
            s.cur=None
        while s.stack and s.stack.pop()!=tag: pass
    def handle_data(s, d):
        if s.cur is not None: s.cur["txt"].append(d)
p=P(); p.feed(src)
body=[t for z,t in p.items if z=="body"]; n=len(body)
zones=collections.defaultdict(set)
for z,t in p.items:
    if z=="nav": zones[t.lower()].add("nav")
for i,t in enumerate(body):
    zones[t.lower()].add("hero" if i<n*0.25 else "final" if i>=n*0.75 else "mid")
for k,z in sorted(zones.items(), key=lambda kv:-len(kv[1])):
    c=z&{"nav","hero","final"}
    if len(c)>=2: print(len(c), sorted(c), repr(k))
```

COPY-003 pass: exactly one label (platform variants count as one) is printed with all 3 zones.

SECT-006 ending checklist (run on the last 1200 px; pass needs one of A-D, named in the copy-brief): A brand-name text node with computed font-size at least 200 px or inside a clipping ancestor; B an `img`, `svg`, `canvas` or `video` at least 50 % of the container width outside a link column or logo row; C the hero asset (same `src` or class) re-used in the final band; D a text line matching `(made|built|written|designed|drawn) (by|in) [A-Z]` or a name-plus-place sign-off. Fail: only link columns, legal text and a normal-size logo.

Then `grep -n -i -E "—|reimagin|redefin|secret weapon|unlock|seamless|effortless|supercharge|game.?chang|next-gen|cutting-edge|journey|in today|learn more|get started|submit|click here" text.txt` and `grep -n -i -E "\bnot\b[^.]{0,40}[.,;] (it|but|this)|\bno\b [a-z ]+, no " text.txt` flag candidates for human review (patterns, not verdicts).

## 16. How a reviewer judges messaging (rubric dimension 13)

Current row (rubric.md): 1 "Unclear what it is, who it is for, or what to do" / 3 "Clear but generic copy ('powerful', 'seamless'), CTA present" / 5 "Specific, believable, brand-voiced copy; one primary action, repeated at the right moments; proof where doubt arises". It is a ★ dimension (cannot be 3 for APPROVED).

**Assessment.** The anchors are directionally right and match the corpus (specific, believable, proof at doubt, one action). Four problems make it hard to score reproducibly:

1. **Four judgments in one number.** Clarity, specificity, action architecture and proof integrity fail independently (REF-032 clear but generic; REF-006 proof-rich but overloaded; REF-005 voiced but no action by design; BM-A specific and voiced but repetitive). A single score hides which one failed.
2. **"One primary action" is not universal.** The corpus has 5 pages with two real hero buttons (explore plus commit), one editorial page with no action (005), one page that closes on a wordmark (015) and one pre-launch page with a form. Scoring should check that the *primary* is unambiguous, not that only one control exists.
3. **No claim-integrity test.** Invented numbers, logos and ratings (T5, T13) are the most common concept-page failure and the baselines' best discipline; the rubric does not say they cap the score.
4. **No voice-fit or variety test.** The baselines show voice is not the gap; uniformity is (T9, T10). "Brand-voiced" has no operational check.

**Proposed replacement (propose, not applied; rubric.md is not edited by this study):**

> **13 ★ Messaging and conversion clarity.** Score with the four checks below; the dimension score is the *lowest* of A-C and may be raised one point by D only when D is evidenced.
>
> - **A. Clarity (5-second test).** A reader who has not seen the brief can say what it is, who it is for and what the primary action does after 5 s on the 1440 and 390 fold captures. 1: cannot; 3: can say the category but not the job; 5: category, job and action all stated.
> - **B. Specificity (swap test + concrete-noun test).** Remove the brand name from H1 and sub; would they work on a competitor? Count concrete nouns/numbers in the sub. 1: template slots or ban-list headline; 3: generic benefit words ("powerful", "seamless", "all-in-one"); 5: H1 or sub names a mechanism, platform, number or integration only this product has.
> - **C. Action architecture.** One primary label, identical across nav, hero and close (platform variant allowed); one dominant button per viewport; primary repeats at least once per ~3 viewports; cost/risk microcopy within 60 px of the button when anything is asked; destinations real. Editorial or event pages may replace the button with an explicit next step; state it. 1: no CTA or competing CTAs; 3: CTA present, labels generic or inconsistent; 5: all of the above.
> - **D. Proof and claim integrity.** Proof sits where doubt arises (hero microcopy, after claims, before price); every number, logo, rating and quote is supplied or labelled sample; no unsupported superlative. **Cap at 2 if any unsupported factual claim (invented customer count, fake logo, rating or quote) is presented as real.**
> - **Voice and variety (taste note, not a gate):** one register matched to the direction doc; no rhetorical device repeated on more than 2 section headings (T10); H2 chain tells a story (H2s read alone).

Reviewer procedure: (1) extract text with the recipe above and read the H1, sub, CTA labels, H2 chain and final band; (2) run the greps; (3) check proof sources against the brief; (4) cross-check against the `copy-brief` from the runtime method; (5) record findings with the line quoted, the rule ID and a rewrite from the facts (never from synonyms: ai-tells "Rewrite Rules").

## 17. Anti-patterns specific to this domain

- Letting a template headline survive into the build (T1) or writing the H1 last with nothing left to say.
- Treating the FAQ as filler: 17 rows without the real objections (011 added an AI input to compensate).
- Packing proof before explanation (006): the reader cannot value a laurel for an unexplained product.
- Final CTA as a quiet badge or low-contrast button (006, 011, 014 weaknesses).
- No hero-body CTA (001, 005, 014): on 001 and 014 the only conversion path is a 32 px nav pill.
- Long gaps without a CTA (009: 7,400 px; 013: y1100-12355; 015: 17,000 px with none after the hero): flagged in the batch logs as structural gaps.
- Hiding a placeholder: BM-A and BM-C both document form/URL placeholders in NOTES.md; this honesty is the standard.

## 18. Open questions

| Question | Evidence that would settle it |
|---|---|
| Is H1 median 4 words a corpus fact or a survivorship pattern of premium pages? | A broader sample of mid-tier SaaS landing pages; or A/B data; not available here. |
| Do FAQ rows hold the real objections? | Expanded FAQ captures; most are collapsed (003, 004, 007, 008, 011, 016, 018). |
| Is REF-017's missing proof a capture void or a real absence? | Live capture of calendly.com with reveals fired (`tools/capture.py` full scroll). |
| Which sign-offs actually lift conversion (wordmark vs CTA band)? | Analytics; not in corpus. REF-015 (no CTA) vs REF-001 (CTA card) can only be compared on craft. |
| Does "Get Started" hurt? | Test data; corpus shows 1 of 16 hero primaries, copywriting skill bans it, building-landing-home uses it (survey L173). Keep as AVOID. |
| Mobile copy behaviour | None of the 18 captures is at 390 px; H1 line count and CTA placement at 390 px are UNKNOWN. Use `capture.py --viewports mobile` on the build. |

## 19. Specialist observation lines

- OBS-023-CO-1 | hero | measured | VERIFIED | REF-023 primary button y=465-520; first proof row (4,760 votes, 6 here now) starts at y=549: 29 px gap (PIL on `adasdasd.PNG`, 1847x977) | gap=29
- OBS-023-CO-2 | hero | observed | VERIFIED | Copy is the strongest of the live hero shots: H1 is a 6-word question about the audience's own choice, sub is 25 words that say what, for whom, and the ask ("Help us decide where to host it"), nav CTA "Vote" and hero CTA "Vote for your city" share the verb, and a countdown chip supplies urgency | words=6/25
- OBS-032-CO-1 | hero | observed | VERIFIED | REF-032 sub (27 words) names no feature, input, platform or number; "Learn how to reclaim your attention" implies a course, not a product; "10K+ already subscribed" chip has no source; the email pill with "Join Waitlist" is the only concrete element | words=27
- OBS-033-CO-1 | hero | observed | VERIFIED | REF-033 sub: "Organize, prioritize and control track your tasks more efficiently in our trusted platform" (ungrammatical); card copy "Unlock effortless automation Your gateway to effortless automation connect your favourite apps"; "More than 20,000 users already joined!" under the widgets; numerals "42%" and "10X" are the largest text (A6 OBS-033-008) | proof=invented
- OBS-006-CO-1, OBS-009-CO-1, OBS-018-CO-1: see sections 8 and 12.
- OBS-BM-CO-1 | global | measured | VERIFIED | BM-A `h2` elements in `benchmarks/runs/BM-A-baseline/site/index.html`: 9 (one is the demo's own briefing headline); of the 8 marketing H2s, 4 are two-beat or aphorism lines, 1 is a label ("Before you start."), 3 are plain claims; 6 FAQ questions; 3 quotes with first name + role; "Sample data" labels on mock numbers; both CTAs repeated in nav, hero and the final section | H2=8+1, FAQ=6
- OBS-BM-CO-2 | global | measured | VERIFIED | BM-C `h2` elements: 6, five with a wry second beat or pun; 6 FAQ questions, 3 quotes with city; primary CTA = store buttons repeated in hero, final and sticky mobile bar (NOTES.md); pricing 2 tiers ($0, $2.99 USD per month) | H2=7, tiers=2

---

## Corrections log (research-review-1)

| Finding | What changed |
|---|---|
| F14 | COPY-001: the human 5-second test is no longer the validation; replaced by an agent-runnable procedure (text extraction, word count, brand-removed noun match, competitor-paste yes/no, measured line count), given above in section 15. COPY-003: priority MUST to SHOULD (evidence is 8 of 16 closers in a curated sample; mechanism comes from the cro skill) and validation replaced by the label-zone script above (run on the fetched Cluely, Cap and WorkOS HTML). SECT-006: "cover the logo" demoted to advisory; gate is the A-D checklist above. |
| F16 | Specialist observation IDs renamed OBS-xxx-Sn to OBS-xxx-CO-n (006, 009, 018, 023, 032, 033, BM) in this study and in content-rules.md. Other studies' references to the old content IDs, if any, are outside these files. |
| F7 (own numbers) | SECT-002's "two adjacent sections" is labelled a baseline (no adjacent-form tally exists). COPY-001's 390 px line limit of 4 is labelled a baseline (no observed mobile line counts). Section range 8-12 verified against the 18 recorded counts: median 11, mean 11.06, 14 of 18 pages within 8-12 (014, 015, 004, 018 above). Cross-domain reconciliation left to the integrator. |
| Coverage gap | Section 0 and content-rules.md header now state that the corpus is a curated, survivorship-biased sample and that frequencies are not base rates. |
