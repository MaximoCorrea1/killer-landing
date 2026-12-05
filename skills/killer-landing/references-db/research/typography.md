# Typography: domain study

Specialist: typography. Corpus: 33 references (18 live full-page captures at 1920, REF-001…018; 2 live viewport captures REF-022/023; 13 design concepts REF-019…021, 024…033). Rules: `typography-rules.md` (prefix TYPO).

**Sample bias (stated plainly).** The corpus is a curated, survivorship-biased sample of premium software/app landing pages: it was assembled because the pages look good, so it holds no ordinary or failed pages, almost only English-language SaaS/app/consumer-tool sites, and no e-commerce, content or non-Latin sites. Every "n of 18" below describes that sample, not the web; a pattern missing from the sample is not evidence against it, and a pattern shared by the sample is not proof that it causes the premium look.

**Correction pass 1 (research-review-1).** Where live HTML/CSS exists (WorkOS, Cap, Cluely, Tripsy, Raycast, Dockset, Artec; scratchpad `motion\h\` and `h\`), size, weight, leading, tracking, max-width and responsive values are re-derived from source in section 1b and marked VERIFIED (file + selector). Every still-image number for the other 11 pages is WEAK.

Evidence labels follow `reference-record.md`. Everything from a still is a measurement or an inference; families are only named where `live-site-forensics.md` verifies them. Web facts (licences, font loading) carry URLs in section 8. Scratch scripts and tables: `scratchpad/typography/`.

## 0. Method and caveats

- Sizes: cap height / 0.70 (records) at 1920. Concept sizes normalised to a 1440 frame (WEAK). REF-022/023 are 1853/1847 px viewport captures, not full pages.
- Own measurement (PIL on the originals): per-line widths of the H1 (row-profile line splitting, edge-sampled background), hero sub-paragraph line counts, nav label height, numeral height, mono pitch, contrast ratios from sampled hexes. Scripts: `bands.py`, `track.py`, `sub.py`.
- **Tracking proxy (WEAK after the source check).** There is no way to read letter-spacing from a raster. I rendered each measured line in Arial (sans) or Times (serif) at the size that gives the same cap height and compared widths: `proxy = (measured width - Arial width) / (chars-1) / size`. It mixes true tracking with the width difference between the real face and Arial. Checked against CSS on 5 pages (section 1b) the proxy errs by up to 0.04 em in either direction (REF-004 proxy +0.012 vs CSS -0.03; REF-008 proxy -0.055 vs CSS -0.0125; REF-016 -0.023/-0.005 vs -0.045), so treat it as an ordering hint only, not a CSS value (the earlier claim of +/-0.03 em was too tight).
- Capture hazards: REF-003 below the hero (Vovy) shows a system-fallback face, so its glyph widths and tracking there are not design intent. REF-014 (Tripsy) is UNRESOLVED: the capture shows a system face, and the Framer H1 preset in the live source specifies a `system-ui` stack (section 1b), so the system face may be the design, not a load failure; its widths are still usable only as measured. REF-005/006 hero text is lowercase with no cap height: sizes are x-height/ascender estimates (+/-10 %). Stills over-read H1 size by 0-6 % (median 3 %) and weight by 0-200 on the 7 source-checked pages.
- Responsive evidence: the stills contain none. The only "observed" fluid-type claim of the first draft (WorkOS H1 scaling 0.967 with viewport width) is RETRACTED: the source shows the H1 is driven by viewport height through `--design-px` and is inert above 1333 px width (section 1b, OBS-022-TY-2). Section 6 now uses declared CSS values from 7 sites (VERIFIED as declared, not as rendered at 390).

## 1. Quantitative table: hero H1 across the 18 full-page live captures (1920)

| REF | Class (records) | Verified family (forensics) | Size px | LH | Lines | Longest line (chars) | Width px (% of 1920) | Weight est | Case / end |
|---|---|---|---|---|---|---|---|---|---|
| 001 | grotesque | not resolved | 103 | 0.86 | 3 | 13 | 526 (27) | 600-700 | sentence, "." |
| 002 | grotesque | Untitled Sans | 65 (V; est 69) | 1.0 (V; est 0.94) | 2 | 19 | 585 (30) | 500 (V; est 600-700 was wrong) | sentence, "." |
| 003 | heavy grotesque | Inter loaded (see section 2) | 100 | 1.0 | 2 | 12 | 610 (32) | 800 | sentence, "." |
| 004 | grotesque + serif italic line 2 | Instrument Sans + Source Serif 4 (V, `--font-ht-sans/serif`) | 60 (V; est 62) | 0.98 (V) | 2 | 31 | 904 (47) | 400 (V) | sentence, "." |
| 005 | geometric | not found | 190 | 0.83 | 2 | 12 | 1130 (59) | 800 | lowercase, none |
| 006 | rounded | not found | 100 | n/a | 1 | 13 | 592 (31) | 700-800 | lowercase, none |
| 007 | grotesque (rounded terminals, OBS-007-TY-1) | Nunito (V: every `--font-*` aliases Nunito), Allo | 72 (V, >=1100 px; est 75) | 1.2 in hero (V; measured 1.17) | 2 | 22 | 514 (27) | 500 (V >=1100; 600 below) | sentence, "." |
| 008 | serif H1 only | EB Garamond (V, `--font-eb-garamond`) | 80 (V) | 0.96 (V, `leading-[96%]`) | 2 | 15 | 481 (25) | 500 (V; est 400) | title-ish, none |
| 009 | condensed serif | Perfectly Nineties (by elimination) | 52 | 0.92 | 2 | 38 | 684 (36) | 400-500 | sentence, none |
| 010 | neo-grotesque | Inter | 64 (V) | 1.0 (V) | 2 | 16 | 472 (25) | 600 (V) | sentence, "." |
| 011 | grotesque | Google Sans (CSS var) | 96 | 0.96 | 2 | 14 | 578 (30) | 500-600 | sentence, "." |
| 012 | neo-grotesque | KMR Waldenburg Halbfett | 88 | 0.97 | 2 | 17 | 669 (35) | 700-800 | Title, "." |
| 013 | neo-grotesque | Gilroy Bold / Graphik (unresolved) | 80 | 1.0 | 2 | 14 | 588 (31) | 700 | Title, none |
| 014 | system face in capture; H1 preset = `system-ui` stack (V) | UNRESOLVED (section 2) | 54 (V) | 1.0 (V) | 2 | 22 | 620 (32) | 600 (V; est 700) | sentence/Title, "." |
| 015 | neo-grotesque | Die Grotesk / ABC Diatype | 131 | 1.0 | 1 | 25 | 1252 (65) | 400-500 | Title, none |
| 016 | transitional serif | Newsreader (V, `.editorial-heading`) | 80 (V; est 84) | 1.0 (V; est 0.96) | 2 | 11 | 435 (23) | 500 (V) | sentence, "." |
| 017 | neo-grotesque | Calendly Sans (or Geist) | 73 | 1.1 | 2 | 19 | 572 (30) | 600 | sentence, "." |
| 018 | grotesque | General Sans | 108 | 1.0 | 1 | 18 | 725 (38) | 500 | lowercase, none |
V = VERIFIED from live CSS (section 1b). Size is the desktop value at the site's own cap width (most sites reach it at 1100-1400 px, so "px at 1920" = "px at 1920 or less"). All size/LH/weight cells without V (001, 003, 005, 006, 009, 011, 012, 013, 015, 017, 018) are still-image estimates and WEAK; the 7 checked pages show stills over-reading size by 0-6 % and weight by 0-200.

Summary (n = 18):

| Metric | Min | Q1 | Median | Q3 | Max |
|---|---|---|---|---|---|
| H1 size px (desktop) | 52 (009) | 65 | **80** | 100 | 190 (005) |
| H1 in vw @1920 | 2.7 | 3.4 | **4.2** | 5.2 | 9.9 |
| H1 line-height | 0.83 | 0.96 | **1.0** | 1.0 | 1.2 (007 hero) |
| Longest H1 line, chars | 11 | 13 | **16.5** | 22 | 38 (009) |
| H1 block width px | 435 | - | **590** | - | 1252 |
| Words in H1 | 2 | - | 4 | - | 10 |

- 14 of 18 H1s are 2 lines, 3 are 1 line (006, 015, 018), 1 is 3 lines (001). 16 of 18 have a longest line of 25 characters or fewer; the two exceptions are 004 (31) and 009 (38), both regular/light pages with a serif voice.
- H1 block width is 22-38 % of the viewport in 15 of 18 pages (the exceptions are 004 at 47 %, 005 at 59 %, 015 at 65 %). Concepts agree: 30-55 % in the A6 heroes (OBS-022-005, OBS-023-004, OBS-029-003, OBS-033-003).
- Line-height is 1.0 or less in 15 of 17 measurable pages (two of them below 0.9: 001 at 0.86, 005 at 0.83); only 007 (1.2, source) and 017 (1.1, WEAK) sit above. Source H1 leading on the 7 checked pages is 0.96-1.0 except Artec's hero 1.2.
- 11 of 18 H1s end with a full stop (001, 002, 003, 004, 007, 010, 011, 012, 014, 016, 017). None ends with "!" in the live set (REF-033 concept does, "Meet Monopol!").
- Casing: sentence 11, lowercase 3 (005, 006, 018), Title/mixed 4 (008, 012, 013, 015).
- Weight, source-verified (n=7): 400 on 1 (Cap), 500 on 4 (WorkOS, Cluely, Dockset, Artec desktop), 600 on 2 (Raycast, Tripsy); none at 700 or above. Still-estimated (n=11, WEAK, and shown to over-read by up to 200): 7 at 600-800 (001, 003, 005, 006, 012, 013, 017), 2 at 500-600 (011, 018), 2 at 400-500 (009, 015). The earlier "10 of 18 heavy" tally is withdrawn.

### Tracking proxy (own measurement, vs Arial/Times at equal cap height)

| REF | Line | Proxy em | REF | Line | Proxy em |
|---|---|---|---|---|---|
| 001 | Software | -0.057 | 013 | Your Connected / Health Coach | -0.034 / -0.032 |
| 002 | Vibe-code anything. / Secure everything. | -0.034 / -0.047 | 015 | Engineered for Creativity | -0.051 |
| 003 | You talk. | -0.090 | 017 | All the work around / meetings, handled. | -0.070 / -0.061 |
| 004 | for everyone. (serif italic) / line 1 | +0.014 / +0.012 | 022 | Vibe-code anything. / Secure everything. | -0.038 / -0.051 |
| 010 | Your shortcut to | -0.035 | 012 | Interior Design, / All In One Place. | +0.004 / -0.004 |
| 011 | Your apps, / run by agents. | -0.068 / -0.081 | 016 (serif) | Your Dock. / Reimagined. | -0.023 / -0.005 |

n = 22 sans+serif lines: proxy median -0.049 em, range -0.09 to +0.014. **Superseded by source (section 1b):** CSS tracking on the 7 checked pages is -0.05 (WorkOS), -0.045 (Dockset serif), -0.04 (Artec desktop), -0.03 (Cap), -0.02 (Raycast), -0.0125 (Cluely serif), -0.004 (Tripsy): median -0.03, range -0.05 to -0.004. The proxy median is not a CSS value. Reading: display type is set tighter than neutral on 6 of 7 pages, by an amount that depends on face, size and weight, not one constant; one page (Tripsy, 54 px/600, system stack) is effectively neutral. OBS-TY lines in section 9.

## 1b. Source-derived type values (VERIFIED from live HTML/CSS, 7 sites)

Files: `scratchpad\motion\h\{workos,cap,cluely,raycast,dockset,artec}.html|css`; Tripsy `scratchpad\h\tripsy_app.html`. Values are the declared CSS (not rendered at 390 px). em values for px tracking are computed at the stated size.

| Site (REF) | Family (source) | H1 desktop / mobile (selector) | Weight | LH | Tracking | H1 max-width | Hero sub | H2 | H1:H2 |
|---|---|---|---|---|---|---|---|---|---|
| WorkOS Atlas (002/022) | Untitled Sans (`--font-sans:var(--font-untitled-sans)`) | `md:text-[length:max(36px,65.28*var(--design-px))]` = 65.28 px; <768: `clamp(28px,9.2vw,44px)` (35.9 px at 390) | 500 (`font-medium`) | 1 (`leading-none`) | -0.05em (`tracking-tighter`) | none; `<br/>` + `whitespace-nowrap` on "Vibe-code" | `max(18px,23*design-px)`, lh 1.304, -0.01em, `max-w-[25.3em]`; mobile 18 px/1.45 | 32 / 36 / 44 / 52 px (`--text-5.5xl:3.25rem` at lg), lh 1.08, 500, -0.05em | 1.26 |
| Cap (004) | Instrument Sans; serif sub Source Serif 4 weight 300 | `clamp(34px,4.4vw,60px)` (60 px from 1364 px; 34 px at 390) | 400 (`font-normal`) | 0.98 | -0.03em | `max-w-[15ch]` below 640 px (`sm:max-w-none`), `text-balance` | 16.5 px, 19 px at sm+, lh 1.5, -0.01em, `max-w-[660px]` | `clamp(34px,4.6vw,54px)`, lh 1.02, 400, -0.03em | 1.11 |
| Cluely (008) | EB Garamond (H1); Geist (rest) | 80 px at lg (>=1024); 56 px below | 500 | 0.96 (`leading-[96%]`) | -1px (-0.0125em at 80; -0.018em at 56) | 560 px (lg) / 360 px | h2 19 px at lg, lh 1.4, 500, -0.02em, `max-w-[560px]` | `text-3xl lg:text-5xl xl:text-[56px]` = 30/48/56 px, lh 1.25, 500, -1.28px (-0.023em), gradient fill | 1.43 |
| Raycast (010) | Inter (`ss08`,`ss02` on) | 36 px (<420), 48 px (>=420), 64 px (>=720): stepped | 600 | 1 | -0.02em | 440 px, 540 px at >=720 | 14 px, 18 px at >=720, 400, +0.2px | AI h2 32 px/500/-0.025em/lh 1.2; two-tone heading pair `--font-size` 24 px (lg) / 20 px (sm), 500 | 2.0 (2.7-3.2 vs two-tone pair) |
| Tripsy (014) | H1 preset font-family is a `system-ui` stack (not Inter) | preset `stylesPresetHeading1` 54 px; no breakpoint variant in the preset (per-node overrides NOT checked) | 600 | 1em | -0.2px (-0.004em) | none found | paragraph preset 20 px/500 | H2 preset 43 px/600/-0.8px (-0.019em)/lh 1em on 6 h2; 22 px on 4; section headings in H1 tags 28 px (>=1200) or 38 px (<=1199) | 1.26 |
| Dockset (016) | Newsreader (`.editorial-heading`); body Open Runde | motion mode `clamp(54px,6.3vw,80px)` (80 px from 1270 px); static `clamp(42px,4.2vw,58px)`; 40 px at <=759 wide AND <=740 tall | 500 (`.hero-copy .editorial-heading` beats `.hero-copy h1` 700) | 1 | -0.045em (motion), -0.035em (static) | `.hero-copy` width min(460px,100%); `<br />` break | 18 px/1.5, `max-width:460px` (400 px motion) | `--section-heading-size:clamp(24px,2.4vw,30px)` 600 -0.035em lh 1.2; home `#details` h2 `clamp(32px,4.5vw,46px)` lh 1.13 | 1.74 (vs 46 px h2) |
| Artec (007) | Nunito (all `--font-*` alias Nunito) | `clamp(38px,10.4vw,44px)` below 768 (40.6 px at 390); 60 px at >=768; 72 px at >=1100 | 600; 500 at >=1100 | 1.02; hero 1.2 (`._heroCopy ._display`) | -0.032em; -0.04em at >=1100 | 980 px (>=1100) | 16.5/24 px, `max-width:352px`; >=768: 19/28 px, 610 px | 33 / 44 / 52 px, 500, -0.04em, lh 1.08 | 1.38 |

What the 7 sites say, with n = 7 and a curated sample: weight 400-600 (median 500); H1 leading 0.96-1.0 (Artec hero 1.2); tracking -0.004 to -0.05 em, median -0.03, no monotonic link to size; H1 desktop 54-80 px (median 65); H1:H2 1.11-2.0 (median 1.38; WorkOS, Cap and Tripsy are below 1.3); hero sub 18-23 px, H1:sub 2.7-4.4 (median 3.6); mobile H1 at 390 of 34-56 px (median 40.6, i.e. 0.55-0.70 of desktop). Two responsive mechanisms coexist: fluid `clamp()` that tops out at 1100-1400 px (Cap, WorkOS, Dockset) and stepped sizes at 420/640/720/768/1024/1100 px (Raycast, Cluely, Artec). Buttons: WorkOS CTA 14 px/500 in a 44 px box, Cap 16 px/500 in 48 px.

WorkOS `--design-px` (`.atlas-hero{--design-px:min(1px, 100vw / 1333, max(100svh / 1024, .85px))}`) means the H1 is 65.28 px only when the viewport is at least 1333 px wide and 1024 px tall; it shrinks with the smaller of width/1333 and height/1024. The REF-022 capture (990 px tall, per research-review-1) gives 990/1024 = 0.967, which is exactly the measured 565/584 ratio. It is height-driven, not a proof of width-scaling at wide desktop.

## 2. Verified family to role to measured values (REF)

Only families in `live-site-forensics.md` appear as facts. Where several verified faces could fill a role, the assignment is marked.

| REF | Verified family (forensics) | Role on page | Measured (1920) | Assignment confidence |
|---|---|---|---|---|
| 002, 022 | Untitled Sans regular + medium; IBM Plex Mono (in CSS) | H1, sub, body (single sans) | H1 65 px (V) / 1.0 / 500 / -0.05em; hero sub 23 px (V), section sub 17 px / 1.5. Mono: no visible role found | STRONG (only sans). RESOLVED: H1 weight is 500 (`font-medium`) with the loaded medium file, so there is no faux bold; the stills estimate of 600-700 was over-read |
| 003 | Inter 400-700, JetBrains Mono, Courier Prime, Nunito (Google Fonts); CS-Mono | H1/sub: candidate Inter. Mono in product art | H1 100 px / 1.0 / proxy -0.09; sub 21 px | WEAK. Record weight 800 exceeds loaded max 700; rounded Nunito not visible in hero |
| 004 | Geist, Geist Mono, Source Serif, Instrument Sans, DM Mono | H1 line 1 sans 400; line 2 serif italic; sub and card copy serif; mono CLI/URL | H1 62 px / 1.02; sub 20 px / 28.5; testimonials 16 px serif; mono ~13 px | Serif = Source Serif STRONG (only serif). Sans = Geist or Instrument Sans, mono = Geist Mono or DM Mono: ambiguous |
| 007 | Nunito, Allo (self-hosted) | H1 75 px / 1.17 / 500-600; tag pills uppercase tracked | H1 cap 53; section H2 53; sub 20 / 1.5 | Nunito STRONG candidate from rounded terminals (OBS-007-TY-1); Allo role UNKNOWN |
| 008 | EB Garamond, Geist, forma | H1 serif only; all other headings grotesque with gradient fill; stats numerals | H1 80 px (V) / 0.96 (V) / 500 (V) / -1px (V); H2 56 (V, xl) / 1.25 / 500; numerals ~48 px light | EB Garamond for H1 STRONG (source `--font-eb-garamond` on the H1 style attribute); grotesque = Geist (`--font-geist`, V) |
| 009 | Inter, IBM Plex Mono, Fragment Mono, Perfectly Nineties, "Myfont" | H1/H2 condensed serif; sans for features/body | H1 52 px / 0.92; H2 37 px / 36 pitch; feature titles 18-20 bold sans; body 16 | Serif = Perfectly Nineties STRONG by elimination. Sans = Inter candidate |
| 010 | Inter, Instrument Serif, VT323, JetBrains Mono (var), Geist Mono (var) | H1/H2/body Inter; mono eyebrows/meta | H1 64 px (V) / 1.0 / 600 / -0.02em; AI H2 32 px/500 (V; est 33); two-tone pair 20-24 px/500 (V); leads 20; body 15-18; mono 12-14 | Inter STRONG (verified, CSS `font-family:Inter`). Instrument Serif and VT323 are in the CSS but NOT seen in the regions inspected |
| 011 | `--font: "Google Sans","Open Sans",sans-serif` | all text | H1 96 px / 0.96 / 500-600; H2 50-60 / 1.03; sub 20; body 17 | STRONG that the stack leads with Google Sans; whether it actually loads is NOT VERIFIED (falls back to Open Sans) |
| 012 | KMR Waldenburg Regular (124 uses) + Halbfett; Inter | H1/H2 Halbfett; body Regular; Inter likely UI | H1 88 px / 0.97 / proxy ~0; body 17 / 23 | STRONG |
| 013 | Graphik Regular+Medium, Gilroy Bold, Archivo, Numans, Inter | H1 700; supporting copy 24 px ~600 grey | H1 80 px / 1.0; support 24 / 1.3; H2 64 | UNRESOLVED: only bold face is Gilroy Bold (H1 candidate), Graphik Medium for supporting copy (candidate). Records say "Inter-like" |
| 014 | Inter (48 uses), Fragment Mono, system-ui | Inter 400 only loaded; H1 preset names a `system-ui` stack | H1 54 / 1.0 / 600 / -0.2px (V). The capture shows a system face, which matches the H1 preset. Source section headings: H2 43, small 22 | UNRESOLVED: whether Inter is intended for headings is not shown by the source (earlier "Inter live; capture shows fallback" is withdrawn); capture widths remain usable as measured |
| 015 | Die Grotesk, ABC Diatype | H1/H2 light neo-grotesque; mono eyebrows; body | H1 131 / 1.0; H2 73 / 0.93; eyebrow 13 px mono, pitch 8.9 px; body 16 / 1.35 #777 | Which of the two is display: ambiguous. Mono eyebrow face is NOT in the verified list |
| 016 | Open Runde Regular+Bold, Newsreader (Latin) | H1/H2 Newsreader; H3, body, UI Open Runde | H1 80 (V) / 1.0 / 500 / -0.045em; H2 30-46 (V); H3 ~20 semibold; body 16 / 24 | STRONG. Overrules records' "Inter-like neo-grotesque": verified body face is a rounded sans (OBS-016-TY-1) |
| 017 | Wulkan Text, Calendly Sans, Geist | H1/body sans; three feature H2s serif | H1 73 / 1.1 / 600; serif H2 ~52 / 1.0; footer slogan 63 light | Serif = Wulkan Text STRONG by elimination. Sans = Calendly Sans or Geist ambiguous |
| 018 | General Sans, Geist Variable, Geist Mono | H1 lowercase General Sans; body Geist; mono meta | H1 108 / 1.0 / 500; sub 20 (width 774 = 93 chars/line incl. chips); mono 12-14 | General Sans for H1 STRONG (wide round bowls, OBS-018-004); Geist Mono for labels STRONG |
| 001, 005, 006, 023 | not resolved / not found | classification only | see section 1 | any family named in records is a candidate (e.g. REF-005 "Sofia Pro/Gilroy-like") |

Cross-site facts from forensics that bear on type (VERIFIED, 15 pages with font data): median 3 loaded families per page (range 1-5; REF-011 is 1, REF-004/009/010/013 are 5). A serif file is loaded on 6 of 15 (004 Source Serif, 008 EB Garamond, 009 Perfectly Nineties, 010 Instrument Serif, 016 Newsreader, 017 Wulkan Text); a mono file on 7 of 15 (002, 003, 004, 009, 010, 014, 018). Files loaded are not proof of visible use: Instrument Serif/VT323 (010) and IBM Plex Mono (002) were not seen in the regions inspected.

## 3. Type system archetypes (taxonomy)

| Archetype | REFs (of 18 live) | Recipe | Works because |
|---|---|---|---|
| A. One-voice grotesque, tight | 001, 002, 003, 010, 011, 012, 013, 014, 017, 018 (10) | H1 54-80 px with weight 500-600 where verified (002, 010, 014), 600-800 only as WEAK still estimates, lh 0.96-1.0, period-terminated in most, grey secondary text | One voice, maximum clarity; hierarchy by size and tone only. Cheapest to execute, easiest to fake |
| B. Sans + serif voice | 004, 008, 009, 016, 017 H2, (006 'Watch') (5-6) | Serif carries the "human" or editorial claim; sans carries UI and detail | Serif adds temperature without more colour; must be carried through the page (OBS-008-037 shows the failure) |
| C. Sans + mono labels | 010, 015, 018 strong; 003, 004, 011 partial | Mono 12-14 px, +0.08..0.1 em tracking for eyebrows, counts, meta, code | Signals product-builder credibility, adds a third texture at almost no size cost |
| D. Friendly rounded | 005, 006, 007, 016 (body), 003 (candidate Nunito in CSS) | Rounded or geometric sans, lowercase or sentence, weight 700-800 | Consumer warmth; typographic personality replaces illustration |
| E. Type as image | 005 (190 px), 006 (330 px footer), 015 (131 px), 018 ('free' 316 px) | Lowercase/two-word statement at 130-330 px, lh 0.8-1.0 | The word is the visual; needs few words and a calm surround |

Concepts (REF-019…033) add: thin/light display (027, 029, 031: weight 300-400 on sky) and dark-ink medium weight (021, 022, 023, 024, 032: 12.9-18.9:1). The ink group is the transferable one.

## 4. Patterns, with evidence and "why it works"

### 4.1 Display scale and shape (universal principle plus strong default)
- Corpus median H1 is 80 px (4.2 vw at 1920), IQR 65-100 (18 pages, 7 of them source-verified at 54-80 px, median 65; the 11 larger or unchecked values are WEAK still estimates, and every source site stops growing at 1100-1400 px). Below ~60 px the H1 stops dominating hero sub + product visual (REF-009 52 px survives only because the serif is condensed and the sky is quiet; REF-014 54 px is called out as weak in OBS-014-034, but its source H1:H2 is 1.26, not 1.0). Above ~100 px the page is type-led (005, 006 footer, 015, 018) and no source-checked site is in that group.
- Leading 0.96-1.0 (source, 6 of 7; Artec's white-on-sky hero is 1.2) and tracking from -0.004 to -0.05 em (source median -0.03) depending on face, size and weight: at display size the default 1.2-1.5 leading and neutral tracking read as "template" (A6: LH 0.9-1.05 reads expensive, 1.25-1.4 in REF-019/031 reads template-like). Section H2s are looser: 1.02-1.25 (source). Heavy strokes need less air; descenders rarely collide because H1s are sentence case with few descender/ascender pairs.
- Narrow measure: 11-25 characters per line, block 22-38 % of the viewport. On 3 of 7 source sites a max-width does it (Raycast 540 px, Cluely 560 px, Dockset 460 px); on the others the authored break does (WorkOS and Dockset hard breaks, Cap a block span) and Artec allows 980 px. Short lines read as a slogan in one fixation and let the hero visual breathe.

### 4.2 Hierarchy and scale ratios (strong default)
- H1:H2 ratio median 1.5 in the stills (range 1.0-2.9; IQR 1.28-1.76); source-checked median 1.38 (n=7, range 1.11 Cap to 2.0 Raycast; WorkOS and Tripsy 1.26). Pages with ratio <=1.2 are the weakest hierarchies in the stills: REF-019 (1.18, OBS-019-014), REF-013 H2 64 vs H1 80 (1.25, repeated 64 px headings work only because every section is a consumer feature block). Cap at 1.11 (60 vs 54 px) is a source-verified counter-example that holds the hierarchy with weight, space and a serif sub instead of size; the earlier "REF-014 = 1.0" is NOT supported by source (54 vs 43).
- Heading vs hero sub: H1:sub median 3.7 in the stills (range 2.7-5.4; sub median 20 px, 18-28); source n=7 median 3.6 (2.7 Tripsy to 4.4 Dockset; sub 18-23 px). Body paragraphs below the hero: median 17 px (15-24), lh 1.4-1.5.
- Not a modular scale. Each page uses 6-13 distinct sizes (median 9.5; 8 at or above 16 px). Successive ratios between sizes >=16 px have median 1.24 (Q1 1.11, Q3 1.40), full of near-duplicates (82/88, 53/56, 50/52) that are measurement noise or sloppy tokens. What is consistent is the structure: one display size, one H2 size repeated (OBS-002-032, OBS-007-016, OBS-011-012/018), 20-24 px lead/card title, 15-17 px body, 12-14 px label.
- One H2 size per page is the dominant grammar (A1 pattern 2): REF-002 52 px at lg (source; est 54) on every H2; REF-011 two-tone 50-60 px; REF-018 56. Source sites usually step the H2 down with the viewport (WorkOS 32/36/44/52, Artec 33/44/52).

### 4.3 Two-tone and mixed-weight headlines (contextual, 11 of 18 pages)
- Tone split: REF-011 (#000 claim, quiet payoff re-measured at about #8f939a = 3.1:1 on white; the first draft's #7a838a / 3.86:1 was a mis-sample, the reviewer measured about #9396a2 = 2.95:1, so the line sits at or just under the 3:1 floor; OBS-011-TY-1), REF-010 (white lead + #6c6d6f follow-up, 3.85:1 on #08090b), REF-013 dark section (#8f8f94 on black = 6.52:1; it would be 3.22:1 on white), REF-015 credits (black name + grey credit), REF-007 ("Easy Mode." lighter), REF-014 (orange first line #eb601f, 3.37:1 on white), REF-001 (brand-blue accent phrase), REF-003 (blue gradient on "Vovy builds."), REF-008 (H2 gradient black to slate).
- Why it works: it separates claim from payoff without a second typeface or a bright colour, and it lets the secondary clause drop out of the first fixation. Failure mode: the grey clause on small text. REF-010's two-tone heading pair sets the follow-up at 20 px (source: `.byiPLG_titleContainer.byiPLG_sm{--font-size:20px}`, 24 px for `_lg`), weight 500, #6c6d6f on #08090b = 3.85:1: that is below 4.5:1 and, at 20 px/500, not "large text" under WCAG (24 px regular or 18.66 px bold), so it fails; the 17 px AI-section sub is a separate element in the same colour (OBS-010-TY-1). REF-011's 96 px quiet line clears the large-text size but sits on the 3:1 floor, not above it.

### 4.4 Serif and italic accents (archetype B; reference-specific techniques)
- Cap (REF-004): sans line 1, serif italic line 2, serif sub-copy and testimonials, per-section serif emphasis in the mode colour. The italic is the only italic on the page (OBS-004-008). Deliberate and carried (OBS-004-038).
- Dockset (REF-016): serif H1/H2 with sentence case and full stops, semibold sans H3, tiny sans eyebrows (OBS-016-035). The serif is the whole headline voice, not a garnish.
- Calendly (REF-017): serif only on three feature H2s plus one label word (OBS-017-031); a mixed sans/serif pill "Meeting / Summarized" (OBS-017-025).
- Portal (REF-009): serif for section statements, bold sans 18-20 for feature titles (OBS-009-021).
- Cluely (REF-008): serif on the H1 only; later headings are gradient grotesque (OBS-008-037). The editorial tone is not repeated: the page loses the move after the fold.
- Baseline contrast (RED R8): "it *lives*." italic accent with squiggle underline. The corpus italic (Cap) is a full second line in the same size, not a highlighted word with decoration.

### 4.5 Mono voice (archetype C)
- REF-015 eyebrows: "There's a block for that", mono, ~13 px, #757575 (4.38:1 on #f9f9f9), letter pitch 8.9 px per character. A 13 px mono face advances ~7.8 px, so the added tracking is about +1.1 px = +0.08 em (OBS-015-TY-1). Same pattern in 8 sections (OBS-015-033). Mono is also used in the footer column labels and inside product UI.
- REF-010: red "AI AGENT" eyebrow, 12 px mono, pitch ~8.5 px (+0.1 em), used in the one section that has an eyebrow (OBS-010-019); mono counts (37k members); 14 px mono developer copy as a second-audience language (OBS-010-029).
- REF-018: mono for meta, labels, footer headers, "pause the tape" (OBS-018-036).
- Pattern: mono never carries marketing sentences except where the product is for developers (REF-010 dev block). Uppercase vs lowercase is brand voice: 015 sentence-case, 010 uppercase red, 018 lowercase.

### 4.6 Numerals and stats (contextual)
- REF-008: "12+", "300ms", "95%" light weight, digit height 35 px (about 48 px font), unit "ms" set smaller; label titles 36 px regular; descriptions 18 px grey (OBS-008-TY-1). The numeral is only about 1.35x the label: calm, not shouting.
- REF-006: four stats ~80 px bold white on near-black (OBS-006-025). REF-025 (concept): "90+ / $47 / 18 / 0" ~90 px at 1440, light, prefix and suffix greyed so the digit leads (OBS-025-006). REF-026: ghost numerals 2 and 3 at ~290 px, hairline weight, very light grey (OBS-026-003). REF-004 pricing numerals ~44 px; REF-018 prices ~56 px.
- Counter-example: REF-033 numerals "42%" and "10X" have cap 47 against the headline's cap 41 (OBS-033-003 and the numerals note in A6): the stat outshouts the claim.
- Tabular figures: cannot be verified from stills (UNKNOWN). Recommend `font-variant-numeric: tabular-nums` for columns/pricing as GENERAL.

### 4.7 Nav and buttons
- Nav label size is about 13-15 px: own cap/ascender measures 10 px on REF-002 (about 14 px), 12 px band on REF-011, 14 px band incl. descender on REF-004 (OBS-TY-nav in section 9). Button heights 44-56 px on live pages (records: 44 REF-002, 49 REF-001, 48 REF-011/012/015/018, 50 REF-017, 52 REF-004, 56 REF-007/023); source: WorkOS CTA `text-sm` 14 px/500 in `h-11` (44 px), Cap CTA 16 px/500 in 48 px. Other label sizes about 15-17 px are inferred from height (NOT measured).
- Uppercase is the exception: REF-001 uppercase 15 px labels (LET'S TALK), REF-003 uppercase letter-spaced CTAs, REF-007 tracked-uppercase tag pills, 13 px uppercase tracked eyebrows (REF-017 "GET STARTED", REF-008 "COMPATIBLE WITH EVERY TOOL"). Everything else is sentence-case 500-600 weight.

### 4.7b Heading casing and punctuation
- Period-terminated H1/H2 is one recognisable voice: 11 of 18 pages (6 of 7 source sites; Cluely's "#1 Undetectable AI for Meetings" has none). It reads as calm and declarative; it is also a current trend of this curated sample, not a quality signal. Lowercase is a deliberate brand voice (005, 006, 018). Title Case appears on 4 pages and is not tied to weight: 012 and 013 (700+ est, WEAK), 015 (400-500 est, no stop) and 008 (serif, 500 source).

### 4.8 Paragraph widths
Hero sub (first paragraph under the H1), measured widths and counted lines:

| REF | Size px | Width px | Lines | Chars/line (est.) | Width in em |
|---|---|---|---|---|---|
| 002 | 24 | 524 | 2 | 51 | 21.8 |
| 003 | 21 | 645 | 2 | 67 | 30.7 |
| 004 | 20 | 480 | 3 | 57 | 24 |
| 008 | 20 | 546 | 2 | 64 | 27.3 |
| 011 | 20 | 604 | 3 | 71 | 30.2 |
| 013 | 25 | 585 | 2 | 49 | 23.4 |
| 014 | 20 | 590 | 4 | 60 | 29.5 |
| 016 | 20 | 440 | 2 | 50 | 22 |
| 017 | 20 | 550 | 2 | 65 | 27.5 |
| 018 | 20 | 774 | 2 | 93 (inline chips inflate) | 38.7 |
| 023 | 20 | 465 | 3 | 56 | 23.3 |

Median 57 characters/line, range 49-71 (excluding 018's 93); 2-3 lines in 9 of 11; width 440-645 px (22-31 em). Centred in every hero. Section copy beside visuals sits in 320-540 px columns (REF-017 540, REF-016 348, REF-009 600 text column on 1920).
Source max-widths of the hero sub: WorkOS 25.3 em (about 580 px at 23 px), Cap 660 px, Artec 610 px (352 px mobile), Cluely 560 px, Dockset 400-460 px, Raycast centred at 18 px under a 540 px H1. Source sub sizes 18-23 px (stills said 20-25).

### 4.9 Heading vs body contrast
Corpus pairs a 54-100 px, 400-600 weight (source; 700-800 only in WEAK still estimates), #000-#111 H1 with a 18-24 px, 400, #36353a-#6b6b6b sub (REF-002 #434446, REF-016 #4e4e50, REF-023 #6b6b6b 4.97:1, REF-022 #727272 4.25:1 on #f0f1f2, below 4.5). Two-step grey hierarchy (ink > mid grey > fine print #828483) is standard. Exceptions: REF-013 sets all supporting copy at 24 px weight ~600 grey (heavy support: consumer clarity), REF-006 uses full white 22 px on #0e0e0f (19.3:1). Concepts REF-027/029/031 pair thin white H1 with sky: 1.5-3.7:1 (A6): fails.

## 5. Heading line-break behaviour (what the corpus does)

- Breaks are authored for sense: REF-002 "Vibe-code anything. / Secure everything." (two sentences, one per line), REF-011 "Your apps, / run by agents." (claim then payoff, also the tone split), REF-016 "Your Dock. / Reimagined.", REF-010 "Your shortcut to / everything." (balanced, short second line), REF-013 "Your Connected / Health Coach".
- Balanced is the default: in 9 pairs I could measure per line (002 584/538, 008 480/476, 011 426/571, 012 638/670, 013 585/486, 016 389/433, 017 571/566, 022 566/521, 004 904/359) the shorter line is 75-99 % of the longer in 8; REF-004 is the unbalanced outlier (40 %, because line 2 is a deliberate italic tail). Where one line is a single sentence fragment (011), the break is semantic and the gap is allowed.
- 3 lines only in 001 (left aligned, 13-char lines, lh 0.86) and concept 029/021.
- 1-line H1 at 108-131 px (015, 018) with width 725-1252 px: type-led pages only.
- Authored breaks are the norm in the source: WorkOS (`<br/>`), Dockset (`<br />`), Artec (`<br>`) and Cap (two block spans) all hard-break the H1; only Raycast and Cluely rely on max-width. So "never use `<br>`" is not what these pages do; what they avoid is a break that survives to 390 px unchecked (WorkOS pins "Vibe-code" with `whitespace-nowrap`).

## 6. Responsive typography (VERIFIED as declared CSS for 7 sites; rendered 390 px result NOT CHECKED)

What is **declared** (section 1b): H1 at 390 px is 34 px (Cap), 35.9 (WorkOS), 36 (Raycast), 40.6 (Artec), 54 (Dockset motion mode; 42 static; 40 on short phones), 54 (Tripsy preset, per-node overrides unchecked) and 56 (Cluely, `max-w-[360px]`): median 40.6, range 34-56, 0.55-0.70 of the desktop size. H2 at 390: 30-34 px (Cap 34, WorkOS 32, Cluely 30, Artec 33). Hero sub: 14-18 px. Desktop caps are reached at 1100-1400 px (Cap 4.4vw -> 60 px at 1364 px; Dockset 6.3vw -> 80 px at 1270 px; WorkOS from 1333 px wide and 1024 px tall) or by steps (Raycast 420/720; Artec 768/1100; Cluely 1024).

**Retracted:** the first draft's claim that REF-022 vs REF-002 shows the H1 scaling with viewport width at wide desktop. The 0.967 ratio is 990/1024 (viewport height through `--design-px`); the H1 is inert above 1333 px width.

Recipe (derived from the declared values; the Cap line is verbatim, the others use the same formula `vw = max / (cap-width/100)` and are INFERENCE):

| Role | Mobile (source range) | Desktop (source range) | clamp() |
|---|---|---|---|
| H1, sans 54-72 | 34-41 | 60-72 | Cap verbatim `clamp(34px,4.4vw,60px)`; for 72 px `clamp(2.5rem, 5.3vw, 4.5rem)` |
| H1, serif 80 | 54-56 | 80 | `clamp(3.375rem, 5.9vw, 5rem)` (Dockset 54 px, 6.3vw, 80 px) |
| H1, type-led (131+) | UNKNOWN | no source site | WEAK: the old 40 % ratio is below the 55-70 % the source sites keep; rewrite the statement to 1-2 short words on mobile |
| H2 | 30-34 | 44-56 | Cap `clamp(34px,4.6vw,54px)`; Dockset `clamp(32px,4.5vw,46px)` |
| Hero sub | 14-18 | 18-23 | Cap 16.5 px then 19 px at 640 px; Raycast 14 then 18 px at 720 px |
| Stat numerals | no source | no source | WEAK: `clamp(2.5rem, 2.12rem + 1.57vw, 4rem)` (linear 390-1920 derivation) |

Check: 350 px content width at a 34-56 px H1 with the measured 0.45-0.5 em advance of tight display sans gives about 13-23 characters per line, so the desktop 11-25 character measure survives. Cap sets `max-w-[15ch]` below 640 px and Cluely `max-w-[360px]`, i.e. both cap the measure on mobile instead of trusting the viewport. Keep a rem bound in the clamp so user font-size preferences still scale the text (GENERAL).

## 7. Implementation recipes

### 7.1 Font stack from brief (not from habit)
1. Pick archetype A-E (section 3) from the brief, then a family from section 8. Write the pairing reason in one sentence in the plan.
2. Display + text: one family often does both (Inter, Geist, General Sans, Instrument Sans). A second family needs a job (serif accent, mono label).
3. Define CSS variables, `font-family: var(--font-sans), <metric-matched fallback>, system-ui, sans-serif`.

### 7.2 next/font (Next.js)
`next/font/google` self-hosts at build time (no browser requests to Google), takes `subsets`, `display` (default `swap`), `preload` (default true), `variable` (CSS variable), `adjustFontFallback` (default true for Google fonts) and for `next/font/local` a `src` array plus `declarations` for `ascent-override` etc. Verified at https://nextjs.org/docs/app/api-reference/components/font and https://nextjs.org/docs/app/getting-started/fonts.

```tsx
import { Geist, Newsreader } from 'next/font/google'
const sans = Geist({ subsets: ['latin'], variable: '--font-sans', display: 'swap' })
const serif = Newsreader({ subsets: ['latin'], style: ['normal','italic'], variable: '--font-serif', display: 'swap' })
// <html className={`${sans.variable} ${serif.variable}`}>
```

### 7.3 Self-hosted woff2 without Next
```css
@font-face {
  font-family: "Sans"; src: url("/fonts/sans-var.woff2") format("woff2");
  font-weight: 100 900; font-display: swap;
}
@font-face {            /* metric-matched fallback */
  font-family: "Sans Fallback"; src: local("Arial");
  size-adjust: 107.4%; ascent-override: 90.2%; descent-override: 22.5%; line-gap-override: 0%;
}
html { font-family: "Sans", "Sans Fallback", system-ui, sans-serif; }
```
```html
<link rel="preload" href="/fonts/sans-var.woff2" as="font" type="font/woff2" crossorigin>
```
Rules: `crossorigin` is required on font preloads, even same-origin (MDN, URL in section 8). `size-adjust` is Baseline widely available; `ascent-override` is labelled Limited availability on MDN (so treat as progressive enhancement). The Inter/Arial figures above are RECALLED, not fetched (research-review-1 F17), so they are an example, not copy-paste values; they are recalled from commonly generated metrics and cross-checked arithmetically (Inter ascent 0.96875 / 1.074 = 0.902; descent 0.2412 / 1.074 = 0.2246): NOT VERIFIED from a fetched source, so prefer `next/font` generated values or compute per font: `size-adjust = webAvgCharWidth / fallbackAvgCharWidth`, `ascent-override = ascent / (unitsPerEm * size-adjust)`, likewise descent and line-gap.

### 7.4 Fontsource (non-Next)
`npm i @fontsource-variable/<name>` packages fonts for self-hosting with variable support (Fontsource: https://fontsource.org/docs/getting-started/introduction). Import the CSS once in the app entry; preload the one critical woff2 manually.

### 7.5 Display typesetting snippet
```css
h1 { font-size: clamp(2.125rem, 4.4vw, 3.75rem); line-height: 1; letter-spacing: -0.03em;
     font-weight: 500; max-width: 15ch; margin-inline: auto; text-wrap: balance; text-align: center; }
```
(Cap's own declaration is 400 weight, 0.98 leading, -0.03 em; weight 500 and the tracking value are per-face starting points, TYPO-004/016. `text-wrap: balance` is a progressive enhancement; `max-width` in `ch` is the fallback that still keeps the measure. Browser support for `balance` NOT re-verified here.)

## 8. Free or open equivalents (licences verified; URLs)

Commercial status of Untitled Sans, Graphik, ABC Diatype, Die Grotesk, KMR Waldenburg, Perfectly Nineties, Gilroy, Calendly Sans, Wulkan Text is GENERAL KNOWLEDGE, not checked in this session: read each foundry licence before shipping any of them. Everything below the line is open or free.

| Seen on (verified) | Role | Free/open equivalent (character match = my judgement) | Licence (source) | Notes |
|---|---|---|---|---|
| Untitled Sans (002/022) | tight neo-grotesque, medium weight | **Inter** | OFL-1.1, variable wght 100-900 (https://fontsource.org/fonts/inter) | Default workhorse; Inter is what 010, 014 verifiably use |
| same | | **Geist** | OFL-1.1 (https://github.com/vercel/geist-font); Fontsource: variable 100-900 (https://fontsource.org/fonts/geist) | Used verifiably on 004, 008, 017, 018 |
| same / Graphik / Diatype / Die Grotesk | | **Instrument Sans** | OFL-1.1, variable wght 400-700 (https://fontsource.org/fonts/instrument-sans) | Verified on Cap (004) |
| Graphik, Gilroy, Calendly Sans | warmer grotesque / geometric | **Hanken Grotesk** (OFL-1.1, variable, https://fontsource.org/fonts/hanken-grotesk), **Plus Jakarta Sans** (OFL-1.1, variable, https://fontsource.org/fonts/plus-jakarta-sans) | | Character match is judgement |
| Open Runde (016), Nunito (007, 003) | rounded friendly | **Open Runde** itself: OFL-1.1, 400/500/600/700 (https://github.com/lauridskern/open-runde); **Nunito** OFL-1.1 variable (https://fontsource.org/fonts/nunito) | | Both verified present on live pages |
| Google Sans (011) | geometric humanist | **Google Sans**: OFL-1.1 on Fontsource (https://fontsource.org/fonts/google-sans); release reported Nov-Dec 2025 (https://www.androidauthority.com/google-sans-flex-free-3617034/, secondary) | | Appdeck's CSS var names it: loading NOT VERIFIED |
| General Sans (018) | lowercase-friendly geometric | **General Sans** via Fontshare, ITF Free Font License ("free for personal and commercial use", not open source, still an EULA: https://www.indiantypefoundry.com/news/introducing-fontshare). Secondary summary: no modification, **no redistribution** (https://licenseorg.com/guide/fonts/fontshare). Official licence text NOT retrievable (JS-rendered page) | | If the repo is public, do not commit the files; or choose Inter/Geist |
| EB Garamond (008) | light old-style serif | **EB Garamond** OFL-1.1, variable 400-800, italic (https://fontsource.org/fonts/eb-garamond) | | verified on Cluely |
| Perfectly Nineties, Wulkan Text, Newsreader | serif H1/H2 | **Newsreader** OFL-1.1, variable wght 200-800, italic (https://fontsource.org/fonts/newsreader; opsz axis NOT confirmed on that page); **Instrument Serif** OFL-1.1, single weight 400 + italic, static (https://fontsource.org/fonts/instrument-serif); **Source Serif 4** OFL-1.1, variable wght 200-900 (https://fontsource.org/fonts/source-serif-4) | | Newsreader verified on Dockset |
| Mono labels | | **Geist Mono** (variable, OFL, https://fontsource.org/fonts/geist-mono), **JetBrains Mono** (variable, OFL, https://fontsource.org/fonts/jetbrains-mono), **IBM Plex Mono** (static 7 weights, OFL, https://fontsource.org/fonts/ibm-plex-mono), **DM Mono** (static, OFL, https://fontsource.org/fonts/dm-mono), **Fragment Mono** (single weight, OFL, https://fontsource.org/fonts/fragment-mono) | | all appear in forensics |

Licence mechanics (verified): Google Fonts mostly use OFL-1.1, some Apache 2, Ubuntu fonts the UFL (https://github.com/google/fonts). The OFL permits commercial use and webfont self-hosting "as long as you make the full font package available" and treats a format change as modification where Reserved Font Names cannot be used, except pure WOFF/WOFF2 compression (https://openfontlicense.org/ofl-faq/ items 1.4, 1.8, 2.2.1). In practice: ship the OFL text next to the font files, do not rename fonts, keep woff2 conversions byte-faithful. Google's own FAQ page and the Fontshare licence page are JavaScript-rendered and could not be quoted: licence facts above for those come from GitHub README, ITF announcement and a secondary summary.

## 9. OBS-TY lines (specialist measurements, 1920 unless stated)

- OBS-002-TY-1 | hero | measured | STRONG | Line widths 584 / 538 for "Vibe-code anything." / "Secure everything." at cap 48; tracking proxy -0.034 / -0.047 em vs Arial Bold. Source: CSS tracking -0.05em, weight 500 (the stills' 600-700 and "faux bold" question is closed: medium file, `font-medium`), size 65.28 px not about 69.
- OBS-003-TY-1 | hero | measured | STRONG | "You talk." 346 px wide at cap 72: proxy -0.09 em, the tightest of the corpus; weight est 800 exceeds loaded Inter max 700 (verified file list).
- OBS-004-TY-1 | hero | measured | WEAK | H1 line 1 "The open source screen recorder" 904 px for 31 characters; proxy +0.012 em. Source: tracking is -0.03em (`tracking-[-0.03em]`), weight 400, so the proxy was wrong by 0.04 em; the "near-neutral tracking" reading of this page is withdrawn. Line 2 serif italic proxy +0.014 (unverified).
- OBS-007-TY-1 | hero | observed | STRONG | H1 terminals on C, e, t are rounded; consistent with verified Nunito. Record class "grotesque" is likely too neutral; weight 500-600.
- OBS-008-TY-1 | section-5 | measured | VERIFIED | Stat numerals "12+", "300ms", "95%": digit height 35 px (about 48 px font), light weight, unit "ms" smaller, label title 36 px regular, desc 18 px grey. Numeral:label about 1.35.
- OBS-008-TY-2 | hero | measured | STRONG | Serif H1 lines 480 / 476 px for 15 chars each at cap 56; proxy vs Times -0.055 (unreliable for Garamond).
- OBS-010-TY-1 | section-4 | measured | VERIFIED | Eyebrow "AI AGENT" 12 px mono, x 926-991, pitch about 8.5 px (+0.1 em); H2 "Meet your new virtual assistant" about 33 px white; sub 17 px #6c6d6f = 3.85:1 on #08090b (below 4.5:1).
- OBS-011-TY-1 | hero | measured | MEASURED (not VERIFIED) | Two-tone: #000 over a quiet line re-sampled at about #8f939a (3.1:1 on white; the reviewer measured about #9396a2, 2.95:1; the first draft's #7a838a / 3.86:1 was wrong). At 96 px it sits on the 3:1 large-text floor; at body size it would fail. Lines 426 / 571 px for "Your apps," / "run by agents." (not 540).
- OBS-011-TY-2 | hero | observed | WEAK | Letterforms (double-storey a, single-storey g, round bowls) are consistent with Google Sans named first in the CSS variable.
- OBS-013-TY-1 | hero | measured | STRONG | "Your Connected" 585 / "Health Coach" 486 px at cap 58; proxy -0.034 / -0.032 vs Arial Bold: the most uniform pair in the corpus.
- OBS-015-TY-1 | section-5 | measured | VERIFIED | Eyebrow mono 213 px for 24 characters = 8.9 px pitch (about +0.08 em at 13 px). H2 at ~73 px set left in 4 lines of 24-25 characters ("Browse curated blocks for / motion graphics, kinetic / type, 3D, shader effects, / and beyond.") lh 0.93, colour #111 on #f9f9f9.
- OBS-015-TY-2 | hero | measured | STRONG | H1 1251 px for 25 chars at cap 92 (131 px), proxy -0.051: even at 131 px the type is set tight.
- OBS-016-TY-1 | global | inferred | STRONG | Forensics verify Open Runde (rounded) + Newsreader; the record's "Inter-like neo-grotesque" body class is overruled. H1 proxies -0.023 / -0.005 (Newsreader close to Times).
- OBS-017-TY-1 | hero | measured | STRONG | "All the work around" 571 px (19 chars) at cap 51, proxy -0.07; "meetings, handled." 566 px, proxy -0.061: tightest of the neo-grotesque heroes after REF-003.
- OBS-022-TY-1 | hero | measured | STRONG | 1853 px capture: "Vibe-code anything." 566 vs 584 px in REF-002 (ratio 0.969). RETRACTED reading "scales with the viewport width": ratio equals 990/1024 (viewport height) via `--design-px`; see OBS-022-TY-2.
- OBS-001-TY-1 | hero | measured | STRONG | "Software" 383 px at cap 72, proxy -0.057; 3-line left H1 at lh 0.86, the tightest leading in the live set.
- OBS-TY-nav | nav | measured | STRONG | Nav label ascender-baseline 10 px on REF-002 (about 14 px font), band 12 px REF-011, 14 px incl. descender REF-004: nav text about 13-15 px.
- OBS-TY-sub | hero | measured | VERIFIED | Hero sub paragraphs: counts and widths in section 4.8 (11 pages); source sizes 18-23 px.
- OBS-TY-contrast | global | measured | VERIFIED except REF-011 | Contrast from sampled hexes: #8f939a/#fff 3.1 (REF-011 quiet line, re-sampled; was #7a838a 3.86); #6c6d6f/#08090b 3.85; #8f8f94/#000 6.52 (and 3.22 on white); #777/#f9f9f9 4.25; #757575/#f9f9f9 4.38; #6b6b6b/#f7f7f7 4.97; #727272/#f0f1f2 4.25; #eb601f/#fff 3.37; #2464d6/#fefdff 5.35.
- OBS-002-TY-2 | hero | read from source | VERIFIED | `workos.html` H1 classes `text-[clamp(28px,9.2vw,44px)] leading-none font-medium tracking-tighter md:text-[length:max(36px,65.28*var(--design-px))]`; `workos.css` `--tracking-tighter:-.05em`, `--font-weight-medium:500`, `.atlas-hero{--design-px:min(1px, 100vw / 1333, max(100svh / 1024, .85px))}`.
- OBS-004-TY-2 | hero | read from source | VERIFIED | `cap.html` H1 `font-normal leading-[0.98] tracking-[-0.03em] max-w-[15ch] text-[clamp(34px,4.4vw,60px)] sm:max-w-none`; sub `font-light` Source Serif 4 16.5 px / 19 px at sm, `max-w-[660px]`.
- OBS-007-TY-2 | hero | read from source | VERIFIED | `artec.css` `._display_hsugr_121`: `clamp(38px,10.4vw,44px)` / 600 / -.032em / 1.02, 60 px at >=768, 72 px / 500 / -.04em / 1 at >=1100; `._heroCopy ._display` line-height 1.2.
- OBS-008-TY-3 | hero | read from source | VERIFIED | `cluely.html` H1 `font-family:var(--font-eb-garamond)` `text-[56px] leading-[96%] font-medium tracking-[-1px] lg:text-[80px] lg:max-w-[560px]`.
- OBS-010-TY-2 | hero | read from source | VERIFIED | `raycast.css` `.H3BVAa_heroText>h1{letter-spacing:-.02em;max-width:440px;font-size:36px;font-weight:600;line-height:1}` then 48 px at 420, 64 px / 540 px at 720; `.byiPLG_titleContainer.byiPLG_sm{--font-size:20px}`.
- OBS-014-TY-3 | hero | read from source | VERIFIED | `tripsy_app.html` `.framer-styles-preset-o3e5h0` (Heading1): `--framer-font-family` is a `system-ui` stack, 54 px, weight 600, letter-spacing -.2px, line-height 1em; H2 preset `1148h12` 43 px/600/-.8px.
- OBS-016-TY-2 | hero | read from source | VERIFIED | `dockset.css` `.editorial-heading{letter-spacing:-.02em;font-family:Newsreader,Georgia,serif}`, `.hero-copy .editorial-heading{font-weight:500}`, `[data-motion=true] .hero-copy h1{letter-spacing:-.045em;font-size:clamp(54px,6.3vw,80px)}`.
- OBS-022-TY-2 | hero | derived | VERIFIED | WorkOS H1 = 65.28 x design-px px; REF-002 at design-px 1 = 65.28, REF-022 at 990 px viewport height = 63.1 px; ratio 0.967 = 990/1024.

### Concepts normalised to a 1440 frame (WEAK except where the frame is 1:1)

| REF | H1 px @1440 | LH | Weight | Note |
|---|---|---|---|---|
| 019 / 030 / 020 Gabrun | ~71 (019), 53 at 1200 (030) | 1.25-1.27 | 500-600 | flat hierarchy 1.18x, white on sky 1.5:1 (OBS-019-004) |
| 021 SkyWings | ~72 | 1.1 | 700 heavy geometric | ALL CAPS heavy promo second voice |
| 024 / 025 / 026 CentryAI | 67 (1:1) | 1.0 | 500-600 | 90 px light stat numerals, ghost 290 px numerals |
| 027 Windows XP | ~92 | 1.0 | 500-600 | cyan glow, 2.3:1 |
| 028 flowpay | ~93 | 1.05 | 500 | one blue phrase per H2 |
| 029 Capsule | ~96 | 0.93 | 300-400 | thin; tint steps down per line |
| 031 Paywize | ~60 | 1.3 | 300-400 | template look |
| 032 Railroad | ~66 | 1.05 | 400-500 | dark ink 14.8:1 |
| 033 Monopol | ~70 | 1.02 | 500 | "!" ending; numerals out-shout H1 |

Median concept H1 ~70 px at 1440 (4.9 vw), above the live median 4.3 vw: concepts are drawn larger relative to the frame.

## 10. Anti-patterns specific to typography

1. **The unguided baseline's signature** (RED R1-R3, R8, R9): Fraunces display + Inter body + JetBrains Mono (BM-A), Fraunces + Figtree (BM-C), identical for opposite briefs; every section an eyebrow in tracked small caps, then serif H2, body, block; italic accent word with squiggle; logo row as plain serif words. It is competent but is one taste applied to every brief. The corpus' serif pages use light, sentence-case, tight text serifs at 52-84 px with full stops (Newsreader, EB Garamond, Perfectly Nineties, Wulkan) and use them as the whole headline voice or one deliberate italic line, not as a decorative accent on every heading.
2. System-fallback face shown instead of the intended font (REF-003 below hero: capture hazard, cause not verified). REF-014 is NOT confirmed as an instance: its H1 preset specifies `system-ui` (OBS-014-TY-3), so the system bold may be intended. Cause category when real: web font not loaded or capture taken before swap. Fix: preload and verify (TYPO-020, TYPO-023).
3. Flat hierarchy: H1 about equal to H2 (REF-014 1.0; REF-019 1.18).
4. White thin headline on a sky: 1.5-3.7:1 in 5 of 8 sky concepts.
5. Grey follow-up lines below 4.5:1 at body size (REF-010 follow-up 3.85:1; REF-022 sub 4.25:1; REF-015 description 4.25:1).
6. Dim tone-on-tone titles at 1.4:1 (REF-005 unread words).
7. Serif used once and abandoned (REF-008).
8. Eyebrow on every section as default anatomy (baseline), versus eyebrow as a system with a distinct mono voice (REF-015) or used in one chapter only (REF-010).
9. Hero H1 of 5+ lines on mobile because desktop clamp ignored the character budget (inference).
10. Numerals larger than the headline (REF-033).

## 11. Open questions and what would settle them

| Question | Evidence needed |
|---|---|
| True letter-spacing values | ANSWERED for 7 sites (section 1b); still open for the other 11 |
| Weight loaded vs weight rendered on WorkOS | ANSWERED: H1 `font-weight:500` with the loaded medium file; no faux bold |
| Real mobile sizes | Declared CSS read for 7 sites (section 6); rendered capture at 390 px still needed (`tools/capture.py` on 002, 010, 011, 016) |
| Whether Appdeck's Google Sans is actually served | Network log; `document.fonts` |
| Which verified face is the H1 of 013 (Gilroy Bold vs Graphik) and 015 (Die Grotesk vs ABC Diatype) | computed `font-family` on the h1 |
| Tabular figures on stats | computed `font-variant-numeric` |
| Appdeck (REF-011) source | The fetched Appdeck HTML carries a different headline ("Sleep easy...") from the capture ("Your apps, run by agents."), so it cannot verify REF-011; re-fetch an archived copy or re-capture |
| Instrument Serif / VT323 usage on Raycast, mono eyebrow face on Butter | search CSS rules for those families |
| Fontshare official licence text (no redistribution?) | read the licence page in a browser; the page is JS-rendered |
| Which corpus rules hold at 390 px | Declared values only; no rendered 390 px image of any reference exists |

## 12. Not checked

Hover/focus type states; italic file availability; OpenType features (ss01, tnum; Raycast sets ss08/ss02 on its H1); real kerning; any text below ~11 px in product mocks; font loading performance of the reference sites (transfer weights); optical-size axes on Newsreader/Source Serif (not confirmed by the fetched pages); whether `text-wrap: balance` is used by any reference (Cap and Dockset use it on headings: VERIFIED in CSS); Tripsy per-node responsive overrides; rendered (not declared) sizes at 390 px.

## Corrections log (research-review-1)

- F2 (typography part): WorkOS "fluid H1 by viewport width" retracted; the H1 is `--design-px`/height-driven and inert above 1333 px (section 0, section 1b, section 6, OBS-022-TY-1 text, OBS-022-TY-2).
- F3: weight, leading, tracking, size, max-width re-derived from source for WorkOS, Cap, Cluely, Tripsy, Raycast, Dockset, Artec (new section 1b; section 1 table cells marked V; summary rows, weight tally, tracking reading rewritten); all other pages marked WEAK; tracking proxy downgraded to WEAK (error up to 0.04 em).
- F4: REF-011 quiet line re-measured (about #8f939a, 3.1:1; reviewer 2.95:1) in 4.3, OBS-011-TY-1, OBS-TY-contrast; reconciliation with TYPO-017 is in the rules file.
- F11: REF-014 "Inter live, capture shows fallback" withdrawn; marked UNRESOLVED (H1 preset is `system-ui`) in section 0, section 2, anti-pattern 2.
- F12 (typography part): survivorship statement added; mobile sizes taken from source (section 6).
- F15: #8f8f94 is on black (6.52:1; 3.22:1 on white); REF-010 follow-up 20 px (two-tone pair, source) vs 17 px (AI sub) separated; "Title Case always heavy" removed; REF-011 line 2 is 571 px (section 5 ratios updated to 75-99 %).
- F16: the specialist observation IDs now carry the TY- domain tag (OBS-<ref>-TY-<n>), including the three nav/sub/contrast lines.
- F17: authored `<br>` use documented (section 5); recalled font-metric values flagged in 7.3.
- Adaptability: archetype A recipe and 4.1 no longer say "heavy"; 4.7b casing options; see the rules file for TYPO-004/015/016.
- Extra (own numbers): H1:H2 median 1.38 (Cap 1.11) and REF-014 "flat scale" claim withdrawn; button label sizes from source (WorkOS 14 px, Cap 16 px).
