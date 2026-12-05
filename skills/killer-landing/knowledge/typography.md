# Typography
> **Read when:** choosing fonts, sizing the H1 and the scale, setting measures, loading web fonts, or checking that a page does not carry the default type signature. **Rules:** TYPO-001..016, 018..022, 024 (TYPO-020 has a system-font exception, section 11; TYPO-017 and 023 are retired: contrast is A11Y-002, rendered-font check is TYPO-020), A11Y-002, A11Y-009, ANTI-001. **Evidence:** references-db/research/typography.md (section 1b source-verified values first, then the corrections log); hero H1 context in references-db/research/hero.md section 1b.

Corpus caveat: curated, survivorship-biased premium software/app pages, English and Latin only, no e-commerce or publisher pages. "n of 18" describes that sample. Source-verified values cover 7 sites; every other size, weight and tracking number came from stills and is WEAK (stills over-read size by 0-6 % and weight by up to 200). Mobile numbers are declared CSS; no site's rendered 390 px result was checked.

## Core idea
Type carries hierarchy, voice and speed. One workhorse family does display, text and UI; at most one voice (serif, italic or mono) is added for a stated job and then carried through the page. Display type is large, short, tightly leaded and tracked by face, size and weight, never by one constant. The failure to avoid is one taste applied to every brief.

## Decisions

### 1. Type system (TYPO-001 pick and name the default you reject; TYPO-002 at most three visible roles)
| Pattern | Sample | Recipe | Use when |
|---|---|---|---|
| A one-voice grotesque, tight | 10 of 18 | one sans, H1 54-80 px, weight 400-600, leading 0.96-1.0, hierarchy by size and tone | product pages that need speed and clarity; cheapest to execute, easiest to fake |
| B sans + serif voice | 5-6 | serif carries the human or editorial claim; sans carries UI and detail | the serif is the whole headline voice (Dockset, Newsreader) or one italic line (Cap); never once and dropped (Cluely) |
| C sans + mono labels | 3 strong | mono 12-14 px for eyebrows, counts, meta | the product has code, shortcuts or counts |
| D friendly rounded | 4 | rounded or geometric sans; no source-verified H1 at 700+ exists | consumer warmth |
| E type as image | 4 partial | 1-3 words at 130-330 px, leading 0.8-1.0 (TYPO-019) | voice is the brand; calm surround |

Procedure: pick the pattern from the brief, one family per role from section 8, and write the pairing reason in one sentence citing a brief fact. One family often covers display and text. A second family needs a job; a wordmark face is a logo asset, not a voice. Corpus pages load a median of 3 families (range 1-5), a serif on 6 of 15, a mono on 7 of 15; a loaded file is not proof of visible use.

### 2. Source-verified values (7 sites, declared CSS; kind: observed)
| Site | Face | H1 desktop / 390 | Wt | Leading | Tracking | Sub | H2 | H1:H2 |
|---|---|---|---|---|---|---|---|---|
| WorkOS | Untitled Sans | 65.28 px (height-driven, inert above 1333 px wide) / `clamp(28px,9.2vw,44px)` = 35.9 | 500 | 1.0 | -0.05em | 23 px | 52 px | 1.26 |
| Cap | Instrument Sans, serif sub | `clamp(34px,4.4vw,60px)` (60 px from 1364 px) / 34 | 400 | 0.98 | -0.03em | 19 px, `max-w-[660px]` | `clamp(34px,4.6vw,54px)` | 1.11 |
| Cluely | EB Garamond | 80 px at lg, fixed / 56, `max-w-[360px]` | 500 | 0.96 | -1 px (-0.0125em at 80) | 19 px | 56 px | 1.43 |
| Raycast | Inter | 36 / 48 (420) / 64 (720), stepped | 600 | 1.0 | -0.02em | 18 px | 32 px | 2.0 |
| Tripsy | system-ui stack | 54 px preset, per-node overrides unchecked | 600 | 1.0 | -0.004em | 20 px | 43 px | 1.26 |
| Dockset | Newsreader | `clamp(54px,6.3vw,80px)` (80 px from 1270 px) / 52.7 (motion), 44 static | 500 | 1.0 | -0.045em | 18 px, 460 px max | 46 px | 1.74 |
| Artec | Nunito | 72 px at 1100+, 60 at 768+ / `clamp(38px,10.4vw,44px)` = 40.6 | 500-600 | 1.02 (hero 1.2) | -0.032 to -0.04em | 19 px | 52 px | 1.38 |

Reading (n=7): weight 400-600, median 500, none at 700+; leading 0.96-1.0 (Artec hero 1.2); tracking -0.004 to -0.05em, median -0.03, no monotonic link to size; desktop H1 54-80 px (median 65); mobile H1 34-56 px (median 40.6, 0.55-0.70 of desktop); H1:sub 2.7-4.4 (median 3.6). Image-derived sizes for the other 11 pages (median 80) are WEAK and run high.

### 3. Weight, leading, tracking (TYPO-004 SHOULD, TYPO-016 CONSIDER)
| Quantity | Starting value | Range and exceptions |
|---|---|---|
| H1 weight | 500 for a neo-grotesque; 600 on a dense or dark page (Raycast); 400 for a text serif, very large size or a page with a second voice (Cap) | 700+ only with a cited reference; text 40 px and below stays at 400 or more |
| H1 leading | 1.0 | 0.96-1.05; up to 1.2 with a reason (Artec). Lowercase 3-line stacks and tall faces loosen to 1.05-1.1 |
| H2 leading | 1.08-1.2 | 1.0-1.25 (source 1.02-1.25) |
| H1 tracking | -0.02em for a sans at 500-600, tighten by eye to -0.03 or -0.04 | never past -0.05em; outside [-0.05, 0] the direction names the face reason (wide-tracked caps display is legitimate). Serifs: -0.0125 (Cluely) to -0.045 (Dockset): 3x apart |
| H2 tracking | -0.02 to -0.05em (WorkOS -0.05, Artec -0.04, Cap -0.03, Raycast -0.025, Cluely -0.023) | |
| Text below ~28 px | 0 to -0.01em, leading 1.4-1.5 | never display tracking |
| Mono labels, tracked uppercase | mono +0.06 to +0.1em at 12-14 px (inferred from pitch at an assumed 13 px); uppercase +0.04 to +0.08em at 13 px and up | |

Judge by word spaces and counters, not the number. Weight and tracking move together: re-tune tracking after changing weight. The stills-based "600-800 premium weight" and "proxy tracking median -0.049" are withdrawn (proxy error up to 0.04em).

### 4. H1 size: one clamp family (TYPO-003 band, TYPO-018 pattern)
`font-size: clamp(FLOOR, SLOPE, CEIL)` with rem bounds. FLOOR is the 390 px size. CEIL by archetype. SLOPE = CEIL px / (cap viewport / 100) vw, cap reached at 1100-1400 px.

| Archetype | CEIL desktop | FLOOR at 390 | Kind |
|---|---|---|---|
| Visual or product beside or under the headline (A, B, C, D, F) | 54-80 px | 34-48 px; up to 56 for a 2-line short headline | observed, n=7 |
| Quiet or editorial serif, condensed face | 48-64 px | 34-44 px | WEAK (stills 009, 014) |
| Type-led (E, TYPO-019) | 100-190 px up to ~8 words; 130-330 px for 1-3 words | 48-72 px (about 0.4-0.55 of desktop) | WEAK, no source site |

```css
h1{font-size:clamp(2.125rem,4.4vw,3.75rem)}   /* Cap verbatim: 34 px floor, 60 px at 1364 px */
h1{font-size:clamp(2.5rem,5.3vw,4.5rem)}      /* 72 px ceiling: INFERENCE, same formula */
h1{font-size:clamp(3.375rem,6.3vw,5rem)}      /* Dockset serif: 54 px floor, 80 px at 1270 px */
```
- The floor binds on phones (Cap's slope only exceeds 34 px above ~773 px), so the 390 size is the floor. Choose it so the longest word fits one line in the 350 px content width and the longest line is 12-20 characters.
- Keep rem in the bounds so user font-size preferences scale; never `font-size` in bare `vw`. Stepped sizes are equivalent (Raycast 420/720, Artec 768/1100, Cluely 1024).
- Bound the measure on mobile: Cap `max-w-[15ch]` below 640 px, Cluely `max-w-[360px]`.
- Height coupling suits heroes that must fit short viewports: WorkOS `--design-px:min(1px,100vw/1333,max(100svh/1024,.85px))`. It is height-driven; the claim that type scaled with viewport width is retracted.
- The H1 is the largest text above the fold, at least 2.7x the hero sub (sub 16-18 px at 390 per A11Y-009; source 14 px subs are not copied). H2 30-34 px at 390. Hero sizing points here; there is no second H1 clamp.

### 5. Line ownership (TYPO-005 is the only owner; kinds are baseline unless noted)
| Quantity | Value |
|---|---|
| H1 lines, centred, desktop 1440 | at most 2 (21 of 28 curated heroes) |
| H1 lines, left-aligned or split, desktop | at most 3 |
| H1 lines at 390, any alignment | 3 target, 4 hard limit (not observed in any rendered mobile hero) |
| Longest line | 11-25 characters desktop (observed), 12-20 at 390 |
| Shorter line / longer line | at least 0.6 (observed: 8 of 9 pairs at 0.75-0.99; Cap's italic tail 0.4 is deliberate) |

Break where the meaning breaks (claim / payoff), with `text-wrap: balance` and a `ch` max-width as the fallback (balance support not re-verified). One authored break is normal (WorkOS `<br/>`, Dockset, Artec, Cap block spans); neutralise or test it at 390 (WorkOS pins "Vibe-code" with `whitespace-nowrap`). Never stack several. Method: `Math.round(h.getBoundingClientRect().height / parseFloat(getComputedStyle(h).lineHeight))`.

### 6. Scale, sub-copy, body (TYPO-006/007/008)
- Scale: one display size, one H2 size repeated, one card title 20-24 px, one body. H1:H2 1.2-2.0 (source median 1.38, range 1.11-2.0); near 1.1 (Cap) needs another device (weight, space, a serif sub). The corpus has no modular scale; do not generate one with close steps. A larger final-CTA headline is allowed.
- Hero sub: 18-24 px (source 18-23), colour 4.5:1, 2-3 lines, 45-70 characters per line, width 440-645 px (22-31 em), one line allowed for short copy; centred in every corpus hero. Sub-lines stay at or below 640 px.
- Body: 16-18 px baseline, 15 only for secondary desktop text, never below 16 at 390 (A11Y-009); leading 1.4-1.5; prose at most 760 px or 75 ch; media may be wider than text; centre only 3 lines or fewer; secondary grey 4.5:1. Consumer pages with near-no copy may run 24 px/600 supporting text (REF-013) at 30-45 ch.

### 7. Voice devices
- Tone split (TYPO-009, CONSIDER): claim in ink, payoff in a quieter tone, same unit in 3 or more headings; the quiet line meets A11Y-002 (3:1 at 24 px and up, else 4.5:1) and is exempt from COLOR-007's 4.5 target. REF-011's quiet line (about #8f939a, 3.1:1; reviewer 2.95) sits at the floor: a warning, not a model. REF-010's 20 px follow-up at 3.85:1 fails. One tone device per page.
- Serif or italic (TYPO-010): either the whole headline voice (H1 and all H2, sentence case, tight) or one italic second line plus section emphasis in the same face; present in 3 or more distinct elements or absent. The corpus italic is a full line, not a highlighted word with a squiggle (baseline R8).
- Mono (TYPO-011): labels, counts, file names, footer labels only; no marketing sentences. Case is voice (015 sentence, 010 uppercase, 018 lowercase): decide once. Label contrast 4.5:1 (REF-015's #757575 on #f9f9f9 is 4.38, raise to #6b6b6b).
- Numerals (TYPO-013): 48-90 px, light or regular, unit or affix smaller or greyer, `font-variant-numeric: tabular-nums` in columns (GENERAL, not observable in stills), never larger than the H1 (REF-033 outshouts its claim). Ghost numerals at 250-300 px are decoration.
- Inline object in the H1 (TYPO-024): 0.8-1.0 em tall, baseline-aligned, word kept via `aria-label` or hidden text, brand-owned, not with a tone split.
- Casing (TYPO-015): one convention for H1, H2 and CTA microcopy: (a) sentence case with full stops (11 of 18, 6 of 7 source sites), (b) no terminal stop, (c) lowercase. A trend of this sample, not a quality signal; test the headline without its period.
- Nav and buttons (TYPO-014): nav 13-15 px at 400-500; button labels 14-16 px at 500-600 in sentence case (WorkOS 14/500 in 44 px, Cap 16/500 in 48 px); heights per A11Y-007 and HERO-019.

### 8. Free and open equivalents (verify at ship: TYPO-022 MUST)
| Seen on | Role | Use | Licence and source |
|---|---|---|---|
| Untitled Sans, Graphik, Diatype, Die Grotesk | tight neo-grotesque | Inter (variable 100-900), Geist (variable 100-900), Instrument Sans (variable 400-700) | OFL-1.1; fontsource.org/fonts/inter, /geist, /instrument-sans; github.com/vercel/geist-font |
| Graphik, Gilroy, Calendly Sans | warmer grotesque or geometric | Hanken Grotesk, Plus Jakarta Sans | OFL-1.1, variable; fontsource.org/fonts/hanken-grotesk, /plus-jakarta-sans (character match is judgement) |
| Open Runde, Nunito | rounded, friendly | Open Runde (400-700), Nunito (variable) | OFL-1.1; github.com/lauridskern/open-runde; fontsource.org/fonts/nunito |
| EB Garamond (Cluely) | light old-style serif | EB Garamond (variable 400-800, italic) | OFL-1.1; fontsource.org/fonts/eb-garamond |
| Newsreader, Perfectly Nineties, Wulkan | serif H1/H2 | Newsreader (200-800, italic; `opsz` axis unconfirmed), Instrument Serif (400 plus italic), Source Serif 4 (200-900) | OFL-1.1; fontsource.org/fonts/newsreader, /instrument-serif, /source-serif-4 |
| Mono labels | | Geist Mono, JetBrains Mono, IBM Plex Mono, DM Mono, Fragment Mono | OFL; fontsource.org/fonts/geist-mono etc. |
| General Sans (018) | lowercase-friendly geometric | General Sans via Fontshare | ITF Free Font License, not open source. UNRESOLVED: official text was JS-rendered; a secondary summary says no redistribution. Read it in a browser; if the repo is public do not commit the files, or choose Inter or Geist |
| Google Sans (011) | geometric humanist | Google Sans | OFL on Fontsource per the study; release date rests on a secondary source. UNRESOLVED until the licence file is read |

This table is the SaaS-safe shortlist (the faces the corpus uses). It is not a default: a direction-led choice starts from section 12. No web fonts allowed: section 11.

Commercial status of Untitled Sans, Graphik, ABC Diatype, Die Grotesk, KMR Waldenburg, Perfectly Nineties, Gilroy, Calendly Sans and Wulkan Text is general knowledge, not checked. OFL (openfontlicense.org/ofl-faq 1.4, 1.8, 2.2.1): commercial use and self-hosting allowed with the licence text shipped; do not rename; keep woff2 conversion byte-faithful. The study gathered these licence URLs; the review did not re-verify them.

### 9. Font loading (TYPO-020 MUST, TYPO-021 SHOULD)
Applies to web-font builds. If the brief or environment forbids web fonts (offline, single file, no network, privacy or legal), use section 11 and the TYPO-020 exception.
- Self-host woff2. Preload only the one or two files used above the fold. `font-display: swap` (`optional` for non-critical accents). Preload links need `crossorigin`, even same-origin (MDN).
- One variable file per family, Latin subset, at most 4 files in total; font transfer at most about 150 KB (GENERAL budget, not corpus-derived).
- Prefer `next/font` (self-hosts at build, `adjustFontFallback` defaults on for Google fonts; nextjs.org/docs/app/api-reference/components/font). Elsewhere `@fontsource-variable/<name>`.
```css
@font-face{font-family:"Sans";src:url("/fonts/sans-var.woff2") format("woff2");font-weight:100 900;font-display:swap}
@font-face{font-family:"Sans Fallback";src:local("Arial");
  size-adjust:<COMPUTE>%;ascent-override:<COMPUTE>%;descent-override:<COMPUTE>%;line-gap-override:0%}
html{font-family:"Sans","Sans Fallback",system-ui,sans-serif}
```
Compute the overrides per font: `size-adjust = web avg char width / fallback avg char width`; `ascent-override = ascent / (unitsPerEm x size-adjust)`; same for descent and line-gap. The study's example numbers (107.4 %, 90.2 %, 22.5 % for Inter over Arial) were RECALLED, not fetched: do not copy them. `size-adjust` is widely available; `ascent-override` was labelled Limited availability on MDN when the study ran: re-check and treat as progressive enhancement.

### 10. The default-signature trap (ANTI-001 MUST, TYPO-001, TYPO-012 AVOID)
Unguided baselines (RED R1-R3, R8, R9): Fraunces display + Inter + JetBrains Mono for a premium AI SaaS; Fraunces + Figtree for a playful consumer app; warm paper field; every section an eyebrow in tracked small caps, then serif H2, body, block; an italic accent word with a squiggle; a logo row in plain serif words. Competent, but one taste for opposite briefs.
- Fraunces is not banned: it fits a warm, literary or craft-led brief with the reason recorded. What fails is arriving at it without a brief fact (ANTI-001).
- Corpus serif pages use light, sentence-case, tight text serifs at 52-84 px with full stops (Newsreader, EB Garamond, Perfectly Nineties, Wulkan) as the whole headline voice or one italic line, not a garnish on every heading.
- Eyebrows carry information (category, step, state), form a mono system (015) or sit in one chapter (010). Over 70 % of sections with the same unit and a non-mono eyebrow fails TYPO-012. Vary the heading unit: centred statement, left split, two-tone, stat.

### 11. System-font typography (TYPO-020 exception: offline, single self-contained file, no network, privacy or legal bar)
Use only when the brief or environment forbids web fonts; write that fact in the direction. Everything below on what a platform ships is general knowledge of OS font sets, NOT CHECKED on devices: confirm on the test machine and say which OS rendered.

Stacks by voice (always end in a generic family; never rely on one name):
| Voice | Stack | What renders (general knowledge) |
|---|---|---|
| Transitional serif | `Charter, "Bitstream Charter", "Sitka Text", Cambria, Georgia, serif` | Apple: Charter. Windows: Sitka Text if present, else Cambria, Georgia. Android: no named face, generic serif |
| Old-style serif | `"Iowan Old Style", "Palatino Linotype", Palatino, "Book Antiqua", Georgia, serif` | Apple: Iowan Old Style or Palatino. Windows: Palatino Linotype, Book Antiqua. Android: generic serif |
| Humanist sans | `Seravek, "Gill Sans", Calibri, "Segoe UI", sans-serif` | Apple: Seravek or Gill Sans. Windows: Calibri, else Segoe UI. Android: generic sans (Roboto) |
| Grotesque / neo-grotesque | `system-ui, -apple-system, "Segoe UI Variable", Roboto, "Helvetica Neue", Arial, sans-serif` | SF (Apple), Segoe UI or Variable (Windows), Roboto (Android). For a Helvetica voice start `"Helvetica Neue", Arial` instead: Helvetica Neue on Apple, Arial on Windows, generic sans on Android |
| Slab | `Rockwell, "Roboto Slab", Georgia, serif` | "Roboto Slab" only if installed (it is not a system face): never rely on it. Where Rockwell is absent the slab voice becomes Georgia: use slab for display only and accept the loss, or pick another voice |
| Mono | `ui-monospace, "SF Mono", "Cascadia Mono", Consolas, Menlo, monospace` | SF Mono (Apple), Cascadia Mono (newer Windows), Consolas, Menlo, generic monospace |
| CSS generics | `ui-serif` (New York on Apple), `ui-sans-serif`, `ui-rounded` (SF Rounded, Apple only), `ui-monospace` | Engine and OS dependent: an unsupported generic is skipped. Follow each with a named stack. `ui-rounded` has no Windows or Android equivalent: a playful voice there must come from case, colour and shape, not the face |

Per-stack tuning (starting values, judgement; kind: general recommendation):
| Stack | Display | Text | Weights that exist |
|---|---|---|---|
| Transitional | 44-64 px, leading 1.05-1.15, tracking -0.01 to -0.02em | 17-19 px, leading 1.5, tracking 0 | 400 and 700 plus italics; Georgia shows old-style figures and has no feature to switch them |
| Old-style | 44-72 px, leading 1.1, tracking 0 to -0.015em | 17-19 px, leading 1.5 | 400, 700 and italics; small caps are synthesized: use tracked uppercase instead |
| Humanist | 40-60 px, leading 1.05, tracking -0.01 to -0.025em | 17-18 px; Calibri sets small, Segoe UI larger: equalise (recipe) | 400, 700 everywhere; 600 only where a Semibold exists (Segoe UI) |
| Grotesque | 44-72 px, weight 600, leading 1.0, tracking -0.01 to -0.025em (SF switches to display cuts by itself, so do not tighten to -0.04) | 16-18 px, leading 1.5 | SF variable, Segoe UI 300/400/600/700, Roboto 400/500/700: 400, 600, 700 are the cross-platform tokens, 500 may snap to 400 |
| Slab | display only, 40-64 px, weight 400 or 700, leading 1.05 | use a serif or sans | 400, 700 |
| Mono | 13-14 px labels, tracking 0 to +0.04em; as display 36-72 px uppercase | 14-15 px (Consolas sets small) | 400, 700; italic not guaranteed |

Rules for all stacks: declare weight tokens only at 400 and 700 (plus 600 for the grotesque stack); `font-synthesis: none` so a missing weight or italic is visible in review, not faked; numerals in stat rows go in the mono or grotesque stack (Georgia's figures are old-style); test with the OS fonts the stack resolves to, not an assumed one.

Equalise sizes across platforms by giving each candidate its own `@font-face` over `local()`, so each gets its own `size-adjust` (compute per font as in section 9; never copy numbers):
```css
@font-face{font-family:"T-Charter";src:local("Charter"),local("Charter-Roman");size-adjust:<COMPUTE>%}
@font-face{font-family:"T-Sitka";src:local("Sitka Text");size-adjust:<COMPUTE>%}
@font-face{font-family:"T-Georgia";src:local("Georgia");size-adjust:<COMPUTE>%}
html{font-family:"T-Charter","T-Sitka","T-Georgia",Georgia,serif}
```
A `local()` face whose font is missing is skipped, so the next family applies. `local()` takes full or PostScript names and browsers differ: test each. Some privacy modes restrict system fonts, so the generic at the end must still look acceptable.

Make a distinctive page from system faces (pick levers from the direction, not all):
| Lever | Move |
|---|---|
| Scale contrast | one extreme jump: display 8-10x the body (96-160 px against 16-17 px) with no ladder between |
| Case | tracked uppercase labels (+0.08 to +0.14em) over lowercase or sentence-case headings, decided once (TYPO-015) |
| Figures | a numeral as the hero object in the mono or grotesque stack; `font-variant-numeric: tabular-nums` where the face supports it |
| Rules | 1 px ink rules, double rules, ruled tables, hanging punctuation, indented paragraphs: structure from lines, not cards |
| Measure | 34-44 ch text column in wide margins, ragged right, `text-wrap: pretty` |
| One display gesture | one oversize word, numeral or italic line (Georgia or Charter italic at 120 px and up reads strongly); never two |
| Ink | spend colour on ink and paper plus one accent; the face already carries the voice |

Failure modes: `font-family: system-ui` alone presented as a decision (name the voice and the stack); a Windows-only first family; weights 300 or 500 declared on faces that snap; three stacks (TYPO-002 still counts voices); judged on one OS and described as universal.

### 12. Candidate pairings by archetype (judgement; NO pairing is a default; choose from the direction, then record the reason per TYPO-001)
Starting points that avoid the SaaS shortlist in section 8. Licences: every Google Fonts family below sits under `ofl/` in https://github.com/google/fonts (OFL-1.1, checked per family by directory; path `ofl/<family-lowercase>/`, e.g. https://github.com/google/fonts/tree/main/ofl/fraunces), except Special Elite (`apache/specialelite`, Apache 2.0). The League of Moveable Type: "free & open source ... subject to the Open Font License" (https://www.theleagueofmoveabletype.com/, checked; per-font pages not opened). Collletttivo: "All Collletttivo fonts are distributed for free under Open Source OFL license" (https://www.collletttivo.it/licensing, checked; the face styles were not inspected, preview first). Velvetyne: OFL-1.1 verified only for Sporting Grotesque (https://github.com/Velvetyne/Sporting-Grotesque/blob/main/LICENSE.txt) and Bluu Next (OFL file in https://github.com/Velvetyne/BluuNext); other Velvetyne faces are mixed (some repos carry GPL, MIT or other terms), read each. Departure Mono: SIL OFL (https://github.com/rektdeckard/departure-mono). Fontshare/ITF: terms NOT verified (page JS-rendered, see section 8); no pairing below depends on it. Variable or static status NOT CHECKED: confirm before applying TYPO-021.

| Archetype | Display | Text | Character or label | Source |
|---|---|---|---|---|
| Quiet Product Stage | Schibsted Grotesque 500 | Hanken Grotesk | Instrument Serif italic one line; Geist Mono labels | Google Fonts |
| Sky and Glass Atmosphere | Albert Sans or Manrope 600, dark ink | same family | Instrument Serif for one line | Google Fonts |
| Scene as Place | Young Serif (400 only) or Newsreader | Figtree or DM Sans | Fraunces only with a warm, literary or craft brief fact | Google Fonts |
| Night Stage | Space Grotesk 600 | Geist or Space Grotesk | Martian Mono or Departure Mono labels; Unbounded for one wide word | Google Fonts; Departure Mono (OFL, GitHub) |
| Flat Slab and Paper | Bricolage Grotesque (opsz, wdth axes) | Familjen Grotesk or Work Sans | Bevan or Alfa Slab One for one heavy word | Google Fonts |
| Object Stage on Neutral | Archivo (wdth axis; condensed at display size) | Archivo | Instrument Serif italic, one line | Google Fonts |
| Playful World | Fredoka | Nunito or Quicksand | Grandstander or Bagel Fat One for one character word | Google Fonts |
| Editorial Luxury | Cormorant Garamond, Bodoni Moda or Gloock | Newsreader or Source Serif 4 | League: Linden Hill, Sorts Mill Goudy, Fanwood for text-size classics | Google Fonts; The League of Moveable Type |
| Swiss / Typographic Grid | Inter Tight or Archivo, grid-led | Work Sans or IBM Plex Sans | Sporting Grotesque (Velvetyne) or Collletttivo Apfel Grotezk, Ronzino for character; IBM Plex Mono | Google Fonts; Velvetyne; Collletttivo |
| Playful Maximalist | Bagel Fat One, Dela Gothic One, Rubik Mono One, Shrikhand or Bowlby One | Figtree or DM Sans | Velvetyne Bluu Next; Collletttivo Coconat | Google Fonts; Velvetyne; Collletttivo |
| Documentary Photographic | League Gothic (condensed headings) or Libre Franklin | Public Sans or Source Serif 4 | Source Serif 4 italic for captions | The League of Moveable Type; Google Fonts |
| Technical Blueprint | Chakra Petch or Barlow Condensed | IBM Plex Sans | IBM Plex Mono, Space Mono or League Mono labels | Google Fonts; The League of Moveable Type |
| Typeset / Printed Ephemera | Old Standard TT, Abril Fatface or IM Fell Double Pica | Libre Caslon Text or Libre Baskerville | Courier Prime or Special Elite (Apache 2.0) for typewriter; League: Goudy Bookletter 1911, Chunk | Google Fonts; The League of Moveable Type |

Rules of use: one display, one text and at most one character face per page (TYPO-002); the table lists alternatives within a row, not a stack to load. Pick from the row only after the direction names the voice; if the row's faces match the page's draft by habit, that is ANTI-001, not a pairing.

## How it changes by archetype
Judgement mappings, not corpus rules; the direction overrides them. Candidate faces per archetype: section 12; system-font only: section 11.
| Archetype (knowledge/archetypes.md) | Type direction |
|---|---|
| Quiet Product Stage | pattern A, weight 500, tracking -0.03 to -0.05, ink plus one grey step |
| Sky and Glass Atmosphere | A or B; weight 500-600; dark ink or a graded lane (A11Y-002); thin white display fails |
| Scene as Place | serif or friendly sans, one italic line |
| Night Stage | weight 600 (Raycast), mono labels; grey follow-ups fail at 3.85:1 |
| Flat Slab and Paper, Object Stage on Neutral | A or E; light weight at large size; larger H1 with a reason |
| Playful World | pattern D, rounded sans, lowercase allowed (005, 006, 018) |
| Playful Maximalist | GENERAL RECOMMENDATION, no corpus: one heavy rounded or soft display face (weight 700-900) at mixed sizes, rotation 2-6 degrees on a few words only; body in the plain workhorse at 17 px or more on a calm reading lane; contrast per field (A11Y-002) |
| Typeset / Printed Ephemera | GENERAL RECOMMENDATION, no corpus: the printed format sets the type. One face with character plus one workhorse (TYPO-002); body 17-20 px, 55-70 characters, leading 1.5-1.6 (1.1-1.3 on tabular lines); `tabular-nums` on prices and totals; rules and leaders drawn in CSS; not warm cream + Fraunces by habit (ANTI-001, TYPO-012) |
| Editorial Luxury, Swiss, Documentary, Blueprint | no corpus evidence (GENERAL): serif B, grid-led A, mono-led C; keep sections 4-6 sizes and measures |

## Recipes
Display block (Cap's declaration, weight 500 as a starting point):
```css
h1{font-size:clamp(2.125rem,4.4vw,3.75rem);line-height:1;letter-spacing:-.03em;font-weight:500;
   max-width:15ch;margin-inline:auto;text-wrap:balance;text-align:center}
```
Weight and tracking are per-face starting points (TYPO-004/016); `ch` max-width is the fallback when `balance` is unsupported. H2: Cap `clamp(34px,4.6vw,54px)` or Dockset `clamp(32px,4.5vw,46px)`. Stat numerals `clamp(2.5rem,2.12rem + 1.57vw,4rem)` is a linear 390-1920 derivation (WEAK).

## Failure modes
| Failure | Fix |
|---|---|
| H1 lines 5 or more at 390 (desktop clamp ignored the character budget) | floor and `ch` cap per section 4 |
| Thin white headline on sky (1.5-3.7:1 in 5 of 8 sky concepts) | ink, graded lane, weight 500+ (A11Y-002) |
| Grey follow-up below 4.5:1 at body size (REF-010 3.85, REF-015 4.25, REF-022 4.25) | darken to 4.5:1 |
| Flat hierarchy (REF-019 1.18), serif used once (Cluely), stat larger than the H1 (REF-033) | ratio 1.2+; TYPO-010 3 elements or none; numeral below H1 size |
| System fallback shown instead of the web font (not a failure in a declared system-font build, section 11) | TYPO-020 checks; REF-003 is a capture hazard; REF-014 is UNRESOLVED (its H1 preset names `system-ui`, so the fallback may be intended) |
| Font swap shifts layout | metric-matched fallback, preload the above-fold file |
| Authored `<br>` survives to 390 badly | test at 390, `whitespace-nowrap` on the pinned word |

## Checks
- Default check for every number below: it matches the band the direction declares for its archetype. The bands here (H1 54-80 px, leading 0.9-1.1, tracking -0.05em to 0, weight below 700, at most 2 lines centred) are the corpus SaaS bands (7 source sites, curated premium software pages): they describe pages with a product visual beside the headline and are the default only for those. Type-led (TYPO-019: 100-330 px, leading 0.8-1.0), playful or maximal display (weight 700+, wider or tighter tracking), Swiss extreme-contrast (one very large and one very small size), wide-tracked caps display (tracking above 0), editorial serif (48-64 px, 3 lines left-aligned) and system-font pages (section 11 values) fall outside them legitimately: the direction records the band and the reason, and the check passes when the page matches that declared band. A page outside the band with no declared band is the finding, not the number.
- DOM at 1440 and 390: H1 size in the declared band, else the section 4 band for its archetype (`contrast[]` entry `size`); H1 / hero-sub at least 2.7 or the direction names the other hierarchy device; leading/size in [0.9, 1.1] for H1 (1.2 with a reason), [1.0, 1.25] for H2; `letter-spacing` in [-0.05em, 0] or a recorded reason (TYPO-003/004).
- Lines and longest line per section 5 (TYPO-005; the 2-line centred limit is the SaaS band, a type-led or left-aligned direction states its own); H1:H2 in [1.2, 2.0] or the declared device, at most 3 distinct heading sizes (TYPO-006); `horizontalOverflow` false at 390; no `font-size` in bare `vw` (TYPO-018).
- At most 3 distinct computed `font-family` values, no mono in marketing paragraphs, serif in 3 or more elements or none (TYPO-002/010/011).
- System-font build (TYPO-020 exception, section 11): the direction names the forbidding fact; `fontsLoaded` and `by_type_kb.Font` are empty; the first available family of each declared stack is the one that renders, read with DevTools `CSS.getPlatformFontsForNode` or a width probe on the H1 and body, with the OS recorded (`computedFamilies` only echoes the declared list); other OSes are NOT CHECKED unless captured.
- Web-font build `report.json`: `fontsFailed` empty; `computedFamilies.h1` and `.body` start with the web family; `vitals_lab_unthrottled.cls` at most 0.1; every CSS weight has a `fontsLoaded` entry; preload grep has `crossorigin`; `transfer_initial_load.by_type_kb.Font` at most 150 and at most 4 files (TYPO-020/021). Wait for `document.fonts.ready` before capture.
- Every family appears in a licence table with id and source (TYPO-022).
- ANTI-001 default-signature check and the pairing sentence are in the direction file; H1-H3 strings follow one case and punctuation rule, over 90 % (TYPO-015).
- NOT CHECKED in the source studies: hover and focus type states, OpenType features (Raycast sets `ss08`, `ss02`), italic file availability, real kerning, optical-size axes, tabular figures, non-Latin and long-word languages, text resize and 200 % zoom, rendered 390 px results, Tripsy per-node responsive overrides.
