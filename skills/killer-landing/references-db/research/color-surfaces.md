# Colour, surfaces and depth: domain study

Specialist: colour / surfaces / depth (rule prefixes COLOR, SURF, SHADOW). Companion file: `color-surfaces-rules.md`.
Method: PIL pass over all 33 originals (scripts in the scratchpad `color/` folder), crop inspection, pixel profiles around card edges, and a check of shipped CSS kept by the forensics pass (`scratchpad/h/css`, `scratchpad/h/*.html`: raw source of 14 live sites, fetched earlier; it is the CURRENT site, not the capture, so it is evidence of technique, not of what the screenshot shows). Recipes in section 8 were rendered in Edge through `tools/capture.py` and compared with the measured shadow profiles.

Evidence labels: VERIFIED = measured by me on the pixels or read in shipped CSS; STRONG/WEAK INFERENCE = fitted or reasoned from pixels; GENERAL = not from this corpus.

**Sample base (corrected after research-review-2, G7).** The corpus holds 33 images but 28 independent designs: REF-022 is the live WorkOS hero (same design as REF-002), REF-020 and REF-030 are re-crops of REF-019 (Gabrun), REF-025 is a crop of REF-024 (CentryAI), and REF-026 is a mid-page crop with no hero (excluded by the same rule as `hero.md`). "S28" below means those 28 designs (18 live full pages 001-018 plus the concepts 019, 021, 023, 024, 027, 028, 029, 031, 032, 033). Every corpus count of the form "x of 33" in the first edition was recounted over S28 from the records (`research/refs/*.yaml`); the counts that stayed the same are those that never involved a duplicate (all T1-T4 live-page figures, T5, T6). REF-026 sits outside S28: adding it as a 29th design would add one flat-depth design with no sky tag; no measurement was re-run with it.

**Survivorship caveat.** The corpus is a hand-collected gallery of 2024-2026 software launch pages and Dribbble/X concepts that someone judged strong. It contains no generic or failed pages and no controls except the two benchmark baselines (n=2). Every "observed" share therefore says what the collected pages do, not what makes a page strong, and a rule derived from a share ("14 of 18 stay at or under 25 % chroma") is a convention of this genre and era, not a law. Rules built on shares carry that scope; rules built on physics or WCAG arithmetic (contrast, light direction) do not depend on it.

**Contrast method (one, stated; G11).** All contrast figures use the method of `tools/capture.py`: text luminance = 98.5th percentile of the text box (CSS colour where known), background set = the 60 % of box pixels farthest in luminance from the text (drops antialiasing), reported as the median of that set and as its worst decile (10th percentile, nearest the text colour). Rules use the worst decile. Earlier figures in this study used the worst 5 % of a lower-55 % set; the two agree within 0.05 on every row below 6:1 and within 0.5 on the two high-contrast Raycast rows (T5), so no pass/fail moves, but only decile numbers are quoted as pass/fail now.

## 0. What the evidence says (short)

1. **"One dominant hue over neutrals, colour in bounded zones" is corroborated, with a sharp edge.** 14 of 18 live pages keep 25 % or less of their area chromatic (median 13 %); 15 of 18 have at most one accent hue sector above 1 % of area; the top two 1080-px slices hold 60 % or more of all chroma in 10 pages. The four exceptions (REF-005 cyan, REF-006 ultramarine on black, REF-007 sky hero, REF-017 gradient hero) are worlds built from ONE hue family used as the field, not rainbow pages. (Calibration basis: all pixels of the capture, product UI and photographs included; see section 1 for the masked sensitivity run.) REF-012 (4 block hues) and REF-004 (4 pastels) are the multi-hue exceptions, both with a rule (see 4.3).
2. **The sky cluster's hue claim holds and extends.** A6's "H201-221" is HSV; in OKLCH the same skies sit at H 241-265. 10 of 13 independent blue-field heroes (REF-019/020/030 are one design) have median HSV hue 203-221. The durable part is not the hue but the ramp: deep and saturated at the zenith, paler and less chromatic toward the horizon, hue drifting 10-20 degrees toward cyan as it lightens (6 of the 10 ramps in T4: 007, 008, 019, 029, 031, 033; 2 are flat, 005 and 028; 2 drift the other way, 009 to violet and 017 to pink). Calendly and Portal prove a hue sweep (blue to pink) also works.
3. **The readability failure is a value problem, not a colour problem.** White type on sky passes 4.5:1 only where the lightest decile of the sky behind it is darker than OKLCH L about 0.57 (3:1 below about 0.67; in luminance terms Y 0.183 and 0.30 for any hue). Calendly's blue-to-violet hero passes at 5.3-5.7:1 because the zone behind the type sits at L 0.42-0.57; the light skies (REF-019, 033, 008) sit at L 0.63-0.80 and score 1.4-3.1:1. Swapping to dark ink on light sky gives 7.9-9.5:1 with no scrim.
4. **Shadows in the corpus follow one physics.** All four edges I profiled are lit from above: x offset 0, top edge unshadowed, bottom edge darkest, negative spread (fitted blur 18-108 px, offset 0.4-0.7 x blur). Shipped CSS shows the layered version (WorkOS 5 layers, Raycast 4, Cluely 6) and, of the 7 sites with a readable drop-shadow colour, 6 tint it toward the ground hue (Artec only faintly); Tripsy is plain black.
5. **Three depth regimes, and the page must pick one.** Over the 28 independent designs: flat or near-flat 12, selective (nav, one hero object, one panel) 8, shadow as the system on every card 8. All 8 system-depth designs carry the atmospheric-sky tag, but the tag is held by 15 of 28 designs and 7 of those 15 are flat (5) or selective (2): in this corpus sky is common among system-depth pages, it is not a precondition and the data cannot show it is a cause (one era and genre cluster; there is no non-sky system page to test the converse). Mixing regimes (REF-013's hard black ellipse under one phone on an otherwise flat page) reads as an accident.
6. **Glass is mostly alpha, not blur.** Where I could measure, the fill is white at alpha 0.14-0.30 plus a 1 px rim (REF-019 about 0.25-0.30; REF-029 about 0.15; shipped CSS WorkOS 0.16, Vovy 0.22). Over a smooth gradient the blur has nothing to blur, so the fallback for no backdrop-filter or reduced transparency is nearly free: a more opaque white. Only 3 of 14 source-checked sites ship a `prefers-reduced-transparency` rule.
7. **The unguided baseline is not a hue-count problem, and warm paper is not the problem either.** BM-A has two hue families, BM-C has six; both choose the same warm tinted field (OKLCH C 0.008-0.023, H 78-91) for two opposite briefs (premium AI SaaS, playful consumer). The defect is one palette (field, type voice, accent) handed to briefs that should differ, observed on n=2 runs. For reference, 1 of 18 live pages has a warm-tinted page field (REF-017, C 0.005) and 12 of 18 have a neutral white field; that describes a gallery of software launch pages, not evidence that warm paper is wrong (craft, editorial and hospitality pages are barely represented).

## 1. Measurement protocol and limits

- Downsampled to 320 px wide (480 px for the accent-hue pass). Blank capture regions: a row counts as blank when every channel spans 8 levels or less across the row; runs of 600 px or more in full-page captures are excluded. Check against the analysts' void counts: REF-011 46.4 % (A1: 46 %), REF-005 37.8 % (A3: 38 %), REF-016 28.1 % (A3: 28 %), REF-001 24.3 % (A4: 2815/11742 = 24 %), REF-017 31.4 % (A4: 31 %), REF-015 13.2 %, REF-010 3.9 %. The rule reproduces the independent counts, so it is usable.
- Near-neutral = HSV saturation under 0.12 or value under 0.12 (so black counts as neutral). Strong chroma = S 0.35 or more and V 0.25 or more. Accent hue sectors = 12 sectors of 30 degrees, adjacent sectors merged, counted at 0.3 % and at 1 % of non-blank area. A continuous gradient sweep (Calendly) merges into one run, so the counter understates hue variety there.
- Slice value = mean WCAG relative luminance Y (0-1) of each 1080-px slice, not OKLCH L. The last slice is often a short footer.
- Photographic and product-screenshot colour is inside these counts; I did not segment it out. App icons and thumbnails raise chromatic area slightly on REF-002, 010, 012, 014. **Calibration of COLOR-001/002 therefore uses all pixels.** Sensitivity run (research-review-2, G10): the 18 live captures were re-measured with whole section bands masked where the record types them `product-showcase`, `interactive-demo`, `feature-bento`, `feature-sticky-scroll`, `gallery`, `feature-tabs` or `feature-alternating` (a proxy for screenshot regions: 10-41 % of rows on the 7 pages that have such a band, 002, 007, 009, 010, 011, 013, 018; the other 11 pages are unchanged). Chromatic share moved by -1.8 to +4.1 points (REF-011 3.3 to 1.5, REF-013 13.7 to 14.3, REF-009 12.8 to 16.9, REF-007 33.2 to 35.0); the 14-pass / 4-fail split at 25 % did not change; accent-sector counts changed on two pages (REF-010 1 to 2 and REF-011 2 to 1 at 0.3 %; none at 1 %). Heroes that embed a screenshot were not masked (no bounding boxes in the records), so this bounds the effect of the below-fold showcase bands only.
- Skies were sampled at 8 % and 92 % of the width (clear of text) at 4/25/50/75/96 % of the hero height, 24x24 px patches. Where a cloud or frame sits at the sample point the value is flagged in the tables.
- Not measurable here: film grain and dither (JPEG capture smooths it; residual noise tests were inconclusive), CSS blur values of images, exact shadow CSS of captured pages. Shadow numbers below are fitted to pixel profiles with a Gaussian model (alpha, sigma, offset, spread) and are STRONG INFERENCE, not CSS.

## 2. Quantitative tables

### T1. All 18 live full-page captures

Neutral % = near-neutral share. Chromatic % = rest. Field = modal 4-level colour (OKLCH L/C, hue only where C is above 0.004). Accent sectors = hue sectors at >=0.3 % / >=1 % of area. Y per slice = mean relative luminance per 1080-px slice, top to bottom.

| REF | Site | Blank excl. | Neutral % | Chromatic % | Strong % | Modal field | Accent sectors | Y per slice |
|---|---|---:|---:|---:|---:|---|---|---|
| 001 | dashline | 24 % | 87 | 13 | 10 | #eeeef6 (.95/.011, H286) 38 % | 1 / 1 | .8 .8 .9 .8 .8 .8 .9 .8 .9 .4 |
| 002 | WorkOS Atlas | 0 | 91 | 9 | 0 | #fefefe 25 % | 0 / 0 | .8 .9 .7 .01 .7 .9 .8 .9 |
| 003 | Vovy | 0 | 82 | 18 | 14 | #fefefe 67 % | 2 / 1 | .8 .9 .9 .9 .9 1.0 .4 .3 |
| 004 | Cap | 0 | 96 | 4 | 1 | #f2f6fa (.97/.007, H248) 56 % | 1 / 0 | .7 .7 .8 .8 .9 .9 .9 .9 .9 .9 .9 .9 .9 .9 .9 .8 |
| 005 | conversation design | 38 % | 11 | 89 | 78 | #32c2e2 (.75/.124, H217) 60 % | 1 / 1 | .5 .4 .4 .4 .5 .8 .9 .8 .5 .5 .4 .5 .1 .05 |
| 006 | GO Club | 0 | 60 | 40 | 32 | #0e0e0e (.16) 39 % | 2 / 1 | .09 .04 .02 .03 .06 .05 .01 .1 .07 |
| 007 | Artec | 0 | 67 | 33 | 23 | #eeeeee (.95) 44 % | 2 / 1 | .4 .8 .7 .8 .9 .8 .3 .01 |
| 008 | Cluely | 0 | 84 | 16 | 12 | #fefefe 56 % | 2 / 2 | .5 .7 .9 .9 1.0 .9 .7 |
| 009 | Portal | 0 | 87 | 13 | 11 | #f6f6f6 75 % | 1 / 1 | .3 .9 .9 .9 .9 .8 .9 .9 .8 |
| 010 | Raycast | 4 % | 96 | 4 | 1 | #0a0a0a (.145) 79 % | 1 / 0 | .01 across all 15 |
| 011 | Appdeck | 46 % | 97 | 3 | 2 | #fefefe 63 % | 2 / 0 | .9 .9 1.0 .9 .7 .9 1.0 .9 .8 .9 1.0 .9 .5 |
| 012 | Rayon | 0 | 76 | 24 | 13 | #fefefe 51 % | 2 / 2 | .7 .9 .8 .6 .8 .9 .8 .7 1.0 .5 .9 .5 |
| 013 | Bevel | 0 | 86 | 14 | 2 | #fefefe 40 % | 2 / 0 | .7 .8 .8 .8 .5 .4 .5 .5 .9 .6 .8 .8 .9 |
| 014 | Tripsy | 0 | 96 | 4 | 2 | #fefefe 60 % | 2 / 0 | .9 .9 .9 .9 .9 1.0 .9 .9 .9 .8 .9 .6 .00 |
| 015 | Butter | 13 % | 94 | 6 | 4 | #fafafa 48 % | 2 / 0 | .7 .9 .4 .7 .7 .7 .6 .5 .8 .8 .7 .7 .6 .6 .6 .8 |
| 016 | Dockset | 28 % | 99 | 1 | 0 | #fefefe 76 % | 0 / 0 | 1.0 1.0 .9 1.0 1.0 .8 |
| 017 | Calendly | 31 % | 62 | 38 | 18 | #fafaf6 (.98/.005, H106) 34 % | 1 / 1 | .4 .9 .9 .9 .9 .6 .7 .9 .4 .08 |
| 018 | dusk bot | 0 | 81 | 19 | 16 | #fefefe 63 % | 2 / 2 | .9 .9 .9 .9 .9 .9 .9 .9 .9 .7 .8 |

Reading T1.
- **Chromatic share:** median 13 % (range 1-89). Bands: 7 pages at 10 % or less (002, 004, 010, 011, 014, 015, 016: "neutral shell, colour only in assets"); 7 at 10-25 % (001, 003, 008, 009, 012, 013, 018: "one hue in bounded zones"); 4 above 25 % (005, 006, 007, 017: "hue is the field"). Among the 28 independent designs the median is 18.7 % (16 % over all 33 images, where the re-crops are counted again; the concepts are more saturated than the live pages, which is why adding them lifts the median from 13).
- **Accent sectors:** at 1 % of area, 8 of 18 pages have none, 7 have one, 3 have two (REF-008, 012, 018); none has three. At 0.3 %: 2 / 6 / 10 pages have 0 / 1 / 2. Over the 28 independent designs the maximum is 2 (at 1 % of area: 9 / 14 / 5 designs have 0 / 1 / 2).
- **Modal field:** 12 of 18 are neutral white or off-white (#fefefe to #eee, C under 0.004), 2 cool-tinted (001, 004), 1 faintly warm (017), 2 dark (006, 010), 1 saturated (005). REF-012's cream (#f6f5f0, L .97, C .007, H97) is a zone field (hero and toolbox only, OBS-012-039), not the page mode.
- **Light-mode pages:** 16 of 18; dark: 2 (006, 010). Of the 16 light pages, 9 contain at least one slice with Y below 0.45 after the hero (001, 002, 003, 005, 007, 013, 014, 015, 017: a dark band, saturated CTA or night chapter) and 7 end on a slice below 0.5 (001, 003, 005, 007, 012, 014, 017). Pages with no adjacent-slice jump of Y 0.35 or more: 004, 006, 008, 010, 011, 013, 016, 018 (of these 006 and 010 are dark throughout and 013 changes gradually).
- **Concentration of chroma:** share of all chromatic mass that sits in the two most chromatic slices: 008 89 %, 009 88 %, 003 79 %, 001 74 %, 002 71 %, 007 66 %, 004 65 %, 016 65 %, 011 63 %, 010 63 %; low (spread): 005 18 %, 013 36 %, 014 41 %, 015 44 %, 018 45 %, 017 46 %, 006 48 %, 012 48 %. Slices with 30 %+ chroma: 005 13 of 14, 006 5 of 9, 017 5 of 10, others 0-3.

### T2. First-viewport hue and saturation (sky and blue-field heroes)

Blue share = pixels with HSV hue 170-260, S 0.25+, V 0.35+ in the first viewport (first 1080 px, or the whole image for hero shots; REF-019's frame margin dilutes it, A6 measured 56 % inside the panel). Hue = p10 / median / p90, HSV degrees. Saturation = median S over the top / middle / bottom third of the blue pixels.

| REF | Blue share % | HSV hue p10/50/90 | S top/mid/bottom | Trend |
|---|---:|---|---|---|
| 007 Artec | 84 | 214/217/220 | .77/.62/.37 | falls |
| 008 Cluely | 44 | 197/203/211 | .67/.40/(.86 tiny) | falls, edges to white |
| 009 Portal | 67 | 227/230/241 | .66/.46/.40 | falls; hue drifts to violet |
| 017 Calendly | 51 | 217/221/249 | .73/.50/.38 | falls; hue sweeps to pink |
| 019 Gabrun | 19 (panel 56) | 207/209/218 | .48/.69/.61 | rises (light from above, blue floor) |
| 020 Gabrun mockup | 9 | 207/212/218 | .50/.55/.49 | flat |
| 021 SkyWings | 9 | 195/207/213 | .28/.58/.53 | grey-blue photo |
| 027 Windows XP | 81 | 219/220/221 | .60/.56/.53 | flat |
| 028 flowpay | 45 | 203/209/210 | .88/.49/.49 | falls then flat |
| 029 Capsule | 89 | 204/206/209 | .96/.74/.71 | falls |
| 030 Gabrun hero | 47 | 207/210/218 | .32/.60/.56 | rises |
| 031 Paywize | 81 | 202/207/212 | .99/.94/.77 | falls |
| 032 Railroad.ai | 19 | 202/205/207 | .40/.37/.32 | desaturated photo |
| 033 Monopol | 52 | 201/206/207 | .66/.44/.30 | falls |
| 005 conv. design | 87 | 191/191/192 | .79 flat | cyan field, no gradient |
| 006 GO Club | 78 | 224/229/235 | .90/.92/.74 | ultramarine on black |
| 004 Cap | 9 | 202/216/218 | .31/-/.37 | pale painted sky card |

Verdict on A6 (recounted over independent designs; 019, 020 and 030 are one Gabrun design measured on three crops): 13 designs have a first viewport that is 10 % blue or more (005, 006, 007, 008, 009, 017, 019, 027, 028, 029, 031, 032, 033); 10 of them have a median HSV hue of 203-221 (007, 008, 017, 019, 027, 028, 029, 031, 032, 033). The three outside it are 005 cyan (191), 006 ultramarine (229) and 009 periwinkle (230). The A6 group (019, 021, 027-033) medians run 205-220. Of the 9 designs with a usable gradient, saturation falls from the top third to the lower third in 7 (007, 009, 017, 028, 029, 031, 033), rises on Gabrun's hero crops (019, 030; flat on the 020 mockup crop of the same design) and is flat in 027 (008 is excluded: its lower third has too few blue pixels). "Saturation peaks in the hero" is true at page level for the live sites (T3), and "peaks at the top of the hero" is true for most skies.

### T3. Page-level chroma by 1080-px slice (percent of slice that is chromatic)

| REF | Slices | Reading |
|---|---|---|
| 007 Artec | 94, 17, 21, 6, 6, 12, 79, 29 | hero peak, release, closing CTA peak |
| 008 Cluely | 68, 25, 3, 4, 2, 2, 0 | hero peak then release |
| 009 Portal | 86, 4, 0, 3, 1, 5, 0, 1, 18 | hero peak then near-zero |
| 017 Calendly | 75, 10, 6, 0, 0, 45, 59, 2, 70, 92 | hero + interlude + CTA + navy footer |
| 003 Vovy | 15, 10, 2, 4, 9, 2, 76, 86 | inverse: quiet hero, blue fade at the end |
| 001 dashline | 7, 8, 0, 1, 18, 8, 3, 1, 2, 67 | quiet, blue CTA card at the end |
| 006 GO Club | 97, 44, 11, 10, 81, 11, 0, 56, 100 | emissive scenes recur |
| 005 | 90, 100, 99, 98, 89, 46, 0, 35, 96, 88, 99, 92, 89, 100 | hue is the field |

Pattern: 4 of 9 sky-leaning live pages (007, 008, 009, 017) open at 68-94 % chroma and fall below 25 % within two slices; 3 of those 4 (007, 017 and, inverted, 003) return to a saturated closing block. This is the "bookend" rhythm the analysts named, now with numbers.

### T4. Sky and gradient ramps (OKLCH L / C / H, sampled at x 8 %, top to bottom of the hero)

| REF | 4 % | 25 % | 50 % | 75 % | 96 % | Reading |
|---|---|---|---|---|---|---|
| 007 | .56/.22/263 | .59/.20/262 | .73/.13/258 | .81/.10/257 | .95/.01/303 | value up, chroma down, hue -6 then neutral lilac; cloud at base |
| 029 | .57/.18/254 | .63/.16/251 | .66/.15/248 | .69/.13/244 | .72/.12/241 | gentle: L +.15, hue -13 |
| 033 | .71/.14/246 | .74/.13/247 | .81/.10/242 | .90/.06/237 | .98/.01/248 | sky to white release |
| 019 | .89/.01/240 frame | .90/.04/241 | .79/.09/249 | .58/.18/258 | .49/.21/261 | inverse: pale top, saturated floor |
| 031 | (cloud) | .56/.19/255 | .62/.17/250 | .69/.15/244 | .87/.06/229 | hue -26 toward cyan at the horizon |
| 008 | .63/.13/254 | .75/.10/239 | .95/.02/219 | 1.0 | 1.0 | fades to white at the edges |
| 028 | .80/.11/248 | .81/.10/247 | .81/.10/247 | .81/.10/247 | .81/.10/247 | flat #82c2ff |
| 005 | .75/.12/219 flat | | | | | flat #31c0e3, no gradient (OBS-005-006) |
| 009 | .58/.22/269 | .63/.18/271 | .68/.13/285 | (photo) | | hue +16 toward violet; right edge reaches H333 pink |
| 017 | .42/.12/260 | .57/.12/269 | .74/.08/338 | .80/.08/10 (y 96 %) | | sweep 260 to 349 across the card, L .27 to .80 |

Gradient direction: vertical for 007, 029, 031, 033; radial or edge-fade to white for 008; diagonal mesh for 017 (navy top-left to pink bottom-right, OBS-017-003); flat for 005 and 028. Stops that recur: a deep zenith near L .56 / C .20 / H 262 (REF-007 #2967f0, REF-019 floor #0652d5, REF-029 #0476dc), a mid at L .72 / C .12 / H 252, a horizon at L .95+ / C 0.01-0.02.

### T5. Contrast of hero type over image or gradient (measured by me, one method)

Method (section 8, identical to `tools/capture.py`): text colour = 98.5th percentile luminance in the text bbox; background set = the 60 % of bbox pixels farthest in luminance from the text; CR at the median of that set and at its worst decile (10th percentile, nearest the text colour). **The worst-decile column is the pass/fail value.** Large text (24 px regular, 18.66 px bold) needs 3:1, other text 4.5:1 (WCAG 2.x SC 1.4.3). Boxes are the per-line bboxes of the hero scratch work; values recomputed in `scratchpad/fix-color-assets/cr2.py` for research-review-2 (G11), replacing the first edition's worst-5 % column.

| REF | Element | Text | Bg median | CR median | CR worst decile |
|---|---|---|---|---:|---:|
| 029 | H1 line 1 | #fcffff | #0379d0 | 4.54 | 4.29 |
| 029 | H1 line 2 | #d5fdff | #0981e2 | 3.63 | 3.41 |
| 029 | H1 line 3 (fading) | #fffdfd | #498dcc | 3.46 | 3.09 |
| 029 | sub, pale cyan | #c6fbff | #3696d2 | 2.84 | 2.42 |
| 033 | H1 line 1 | #fffffb | #5ba6e9 | 2.60 | 2.44 |
| 033 | H1 line 2 | #feffff | #66b6f5 | 2.16 | 1.70 |
| 033 | sub | #e0feff | #7fc2f6 | 1.79 | 1.43 |
| 019 | H1 line 1 (crop) | #ffffff | #94c6f0 | 1.72 | 1.58 |
| 019 | H1 line 2 (crop) | #feffff | #7abaf2 | 1.97 | 1.67 |
| 031 | H1 | white | #2f95eb | 3.86 | 3.66 |
| 027 | H1 | white | #7fa7fe | 2.92 | 2.45 |
| 007 | H1 line 1 | #fcffff | #316fe6 | 4.43 | 4.21 |
| 007 | "Easy Mode." pale | #e3f7ff | #3e7bf0 | 3.58 | 3.38 |
| 007 | sub | #ccf7ff | #4783f5 | 3.09 | 2.98 |
| 007 | micro 14 px | #dafcff | #5a88e0 | 3.21 (first-edition method) | 2.85 (worst 5 %; box not recomputed) |
| 008 | H1 line 1 (serif, white) | #f8ffff | #3c98d9 | 3.10 | 2.92 |
| 008 | H1 line 2 | #f8ffff | #47a6ea | 2.57 | 2.43 |
| 008 | sub | #e3ffff | #68b9e8 | 2.05 | 1.92 |
| 017 | H1 (two lines) | #fafffc | #3163ba | 5.55 | 5.39 |
| 017 | sub | #d3feff | #3f6bac | 4.94 | 4.75 |
| 017 | micro 13 px | #e1f7ff | #596ccb | 4.28 (first-edition method) | 3.99 (worst 5 %; box not recomputed) |
| 010 | H1 on red slashes | #ffffff | near-black with red peaks (#cd0623 / #9e4251 nearest) | n/a (mostly black) | 6.15 |
| 010 | sub on red slashes | #fafafa | worst #8e1824 | n/a | 8.50 |

Median vs worst decile, why both: the median is the typical pixel behind the glyphs, the decile is the stretch of sky closest to the text colour where a reader's eye actually loses the letter. They differ by up to 0.8 (REF-033 line 2: 2.16 vs 1.70; REF-029 sub 2.84 vs 2.42), and a figure quoted without its method is not comparable (the first edition's REF-027 "2.37" was a single-point sample, 2.92 is the median over the box, 2.45 the worst decile). The three single-point values in `assets.md` (REF-027, 029, 031) were a third method and are superseded by this table.

Reading at the worst decile (the rule): REF-029 lines 1-3 pass 3:1 as large text (4.29, 3.41, 3.09; line 3 by 0.09), REF-007 line 1 (4.21), "Easy Mode." (3.38) and REF-031 (3.66) pass; **REF-008 fails both lines (2.92, 2.43; line 1 reads 3.10 at the median, which is why a median-only audit passes it)**; REF-027 (2.45), REF-033 (2.44, 1.70) and REF-019 (1.58, 1.67) fail. Sub-lines at 16-20 px need 4.5: none of the four sky designs whose sub I measured (007 2.98, 008 1.92, 029 2.42, 033 1.43) reaches it, Calendly's does (4.75). The two live sites in the set, REF-007 Artec and REF-008 Cluely, ship sub-copy at 2.98 and 1.92. Dark-ink designs (REF-022, 023, 024) measure 12.9-18.9:1 (A6, median method; the margin makes the method moot).

Where the contrast comes from, in OKLCH (T4 plus conversions): REF-029 top #0379d0 L .568 (4.5:1), REF-007 top #316fe6 L .55-.59, REF-017 #3163ba L .52; REF-033 #5ba6e9 L .705, REF-008 #3c98d9-#68b9e8 L .63-.77, REF-019 #94c6f0 L .79. **Hue-independent form:** white text needs a background of relative luminance Y at or below 0.183 for 4.5:1 and 0.30 for 3:1 (1.05 / (Y + 0.05)). Computed for white text on a blue (H 250-260, C .15-.18) that is OKLCH **L .567-.573 for 4.5:1 and .668-.675 for 3:1**; bisected over hue 30-350 at chroma 0-.15 (`scratchpad/fix-color-assets`), the L at which Y crosses 0.183 stays within .53-.59 and the L at Y 0.30 within .64-.69, so the L numbers are a usable first screen for any hue (not only sky blue); confirm with Y. Dark ink #0b1b33 on the same blue needs L at or above .606 for 4.5:1 and .51 for 3:1.

### T6. Shadow profiles (my pixel measurements; darkness = background minus pixel, as a fraction of background luminance)

| REF | Object | Below edge at 2/6/12/24/40/60/90/130 px | Top | Sides | Tint | Fitted CSS (Gaussian model) |
|---|---|---|---|---|---|---|
| 015 | #111 editor panel (the page's only heavy shadow, OBS-015-011) | .24 .24 .23 .20 .15 .13 .08 .05 | 0 | .12 to 0 by 60 px | neutral (R=G=B) | about `0 76px 108px -24px rgba(0,0,0,.29)`; recipe `0 72px 110px -24px /.40` reproduces the profile within .03 |
| 004 | Cap panel, 1120 wide | .10 .09 .07 .04 .00 | 0 | .02 to 0 by 24 px | faint cool | about `0 28px 42px -20px /.17` |
| 007 | review card 375x135 | .14 .05 .04 .01 .00 | 0 | .015 to 0 by 12 px | neutral | two layers: contact (about 2-3 px) plus ambient about `0 12px 22px -12px /.24` |
| 019 | white shell of the card stack | R-36 G-28 B-23 levels at 3 px; still R-2 at 45 px | n/m | n/m | **blue-grey** | colour about oklch(.38 .09 255) at alpha .15-.25, `0 20px 40px` class (A6 estimate agrees) |
| 033 | nav pill (black glossy) on sky | about -18 L levels at 4 px, -12 at 20 px, still fading at 44 px | n/m | n/m | takes the sky | heavy soft drop; white cards below it: only -4 levels plus a 1 px pale-blue border |

All four fits have negative spread (-16 to -24 px), offset 0.65-0.70 x blur in the three fits (Vovy's shipped shadow is 0.38), x offset 0. Fit quality: rmse .003-.012 of background luminance; REF-007's contact layer is not captured by the single-layer fit. Model assumptions (Gaussian blur, single layer, 1D profile at mid-edge) mean the numbers are STRONG INFERENCE.

### T7. Shipped shadow, glass and ring CSS (VERIFIED in raw source, current site)

| Site | Declaration | What it shows |
|---|---|---|
| WorkOS | `.atlas-badge{backdrop-filter:blur(12px) saturate(1.8); background:#ffffff29; box-shadow: inset 0 0 0 .75px #ffffffb3, inset 0 1px 1px #ffffff80, 0 0 0 .5px #1f2d6314, 0 1px 2px #1018281a, 0 3px 8px #10182824}` plus `@media (prefers-reduced-transparency:reduce){.atlas-badge{backdrop-filter:none;background:#fff}}` | glass recipe: white alpha .16, rim .70, top light .50, outer hairline, tinted contact shadow, opaque fallback |
| WorkOS | `0 44px 66px #1107350d, 0 18px 30px #1107350a, 0 10px 16px #11073508, 0 5px 8px #11073508, 0 3px 4px #11073505, inset 0 1px #29384e0d` | five-layer ladder, indigo #110735 at alpha .02-.05, offsets 3/5/10/18/44 px |
| Vovy | `.glass-panel{background:#ffffff38; backdrop-filter:blur(22px) saturate(180%); border:1px solid rgba(255,255,255,.45); box-shadow:0 18px 48px -16px #02508c52}` | glass alpha .22, blue shadow (#02508c at .32), negative spread -16: same family as my fits |
| Vovy | `inset 0 0 0 1px #e2e8f0` (6 uses), `0 .2em .9em #0000000d` | hairline as inset ring; 5 % black ambient |
| Raycast extension-store cards (`.pFn2Lq_card`, 300 px scroll-snap carousel, 17 inline styles) | `background: radial-gradient(...)` in a brand hue (16 of 17; the 17th is a 138-degree linear gradient; core alpha .57-.70 on 16 and 1.00 on one solid green card, rim .03-.42) plus `inset 0 1px rgba(255,255,255,.10), 0 30px 50px rgba(0,0,0,.40), 0 4px 24px rgba(<brand hue>,.09), 0 0 0 1px rgba(255,255,255,.06) inset`. 11 of the 17 carry the black `0 30px 50px` drop (alpha .40 on 9, .50 on 2); the other 6 carry only tinted glows `0 0 20px 3px` / `0 0 40px 20px` at .05-.10 | gradient-faced cards: top light, inner ring, a glow in the card's own hue; the black drop is inert on #08090b (computed: 1.02:1 at its darkest). First edition wrongly read this as hero-object framing (research-review-2, G2) |
| Raycast launcher windows (`.PWOhDG_windowItemInner`) | `background:#000000b3; backdrop-filter:blur(10px); box-shadow:0 0 0 1px #ffffff1a, 0 0 0 1.5px #0000001a, 0 2.8px 2.2px #00000009, 0 6.7px 5.3px #0000000c, 0 12.5px 10px #0000000f, 0 22.3px 17.9px #00000012, 0 41.8px 33.4px #00000016, 0 100px 80px #0000001f` | the actual framed-object recipe: 6-layer black ladder at alpha .035-.12 (offsets 2.8-100 px) between a white .10 ring and a black .10 outer ring |
| Raycast app-icon tile, logo tile, modal | `0 15px 24px #000, 0 15px 55px #000` plus six inset lights (icon tile); `0 4px 40px 15px #08090be6, 0 0 100px 20px #ff493940` (logo tile: page-colour halo plus a red emission glow in its own hue); modal `0 6px 24px 6px #000` | opaque black on small objects; emission in the object's hue |
| Cluely | `-18px -9px 32.9px #ffffff80, -10px -4px 11.3px #eef1f766, 10px 4px 15.4px #8591ac33, 10px 20px 20px #798cb633, 15px 15px 39.3px #b2c2dd, inset 2px 2px 1.4px #ffffff8f` | six-layer soft-object stack, slate-blue shadows, light from upper left (keycaps) |
| Dockset | `inset 0 1px 1px #ffffffe6, inset 1px 0 1px #ffffff59, inset 0 -1px 1px #0000001f, 0 8px 24px #201a3033`; `0 10px 24px #0000000a`; `backdrop-filter:blur(8px) saturate(1.35)` | inner top light, inner bottom dark, plum-tinted drop; reduced-transparency rule present (5) |
| Tripsy | `0 6px 18px 0 rgba(0,0,0,.10)`; `inset 0 1px 8px .04, 0 1px 8px .06` | plain black soft shadow |
| Artec | `0 1px 2px #0b0d120d`; `backdrop-filter:blur(14px)` | 5 % blue-black contact; blur 14 |
| Portal | `inset 0 .5px 0 .5px rgba(255,255,255,.6), inset 0 0 30px rgba(255,255,255,.4), inset 0 0 12px rgba(255,255,255,.8)` | inner white glow edge on frosted cards |
| Cap | `0 0 8px 1px #d6e4ffb3, 0 0 28px 4px #bed2ff47`; `0 0 0 1px #ffffff0f` | two-layer pale-blue bloom; 6 % white ring |

Source-level counts: `backdrop-filter` values across 8 sites cluster at 8-14 px (Raycast 2/5/10, Artec 14, Cap 10/14, Calendly 8, Dockset 5/8, WorkOS 12, Vovy 10/22/24, Cluely 0.5/3). A saturate boost sits beside the blur in 3 of 8 (WorkOS 1.8, Vovy 180 %, Dockset 1.35); the same `blur(20px) saturate(180%)` appears in the apple-design skill (reference-skill-audit L59, L193). `prefers-reduced-transparency` appears in 3 of the 14 raw sources (Dockset, dusk bot, WorkOS). Cluely's CSS carries theme values such as `oklch(21% .034 264.665)` and `oklch(92.8% .006 264.531)`, which appear to be Tailwind v4's default grey scale (not checked against Tailwind's docs); if so, the cool H 255-265 tint of many corpus neutrals may be a framework default, which is a reason to treat "cool white" as a default to question, not a decision.

### T8. Radii (from `surfaces.radii_px`, recounted over the 28 independent designs)

- Values seen, count of designs: 4 (1), 8 (6), 10 (4), 12 (7), 14 (4), 16 (9), 18 (2), 20 (9), 22 (4), 24 (12), 28 (14), 30 (2), 32 (8), 34 (2), 36 (4), 40 (5), 46-48 (4), 56-60 (4), plus fully round on 19 designs. (First edition over 33 records also listed 15 and 26 px, which occur only on the dropped re-crops REF-020/025/030.)
- 25 of 28 designs have a card radius in 20-32 px; all 18 live pages do. Median largest radius 32 px (live pages 38 px). 12 designs have a 36 px or larger slab, hero card or footer-sheet radius (002, 005, 006, 007, 009, 010, 011, 012, 015, 017, 023, 032).
- Distinct non-pill radii per design: 1 (6 designs), 2 (3), 3 (3), 4 (7), 5 (4), 6 (3), 7 (2); median 4 (live pages 4.5). So the answer to "one radius or several" is a **ladder keyed to size** (control 8-12, chip 12-16, card 24-32, slab 36-60, pill 999) with the card tier held to one value (OBS-013-035 28 +-4; OBS-016-033; OBS-012-041; OBS-008-035 28-32). Shipped CSS agrees: Dockset 5/6/8/10/12, Raycast 4/6/8/10, WorkOS 4/6/12/pill, Artec `--r-card` plus 8/10/14/22.
- Concentric nesting (outer = inner + padding) is not measured in the corpus; it comes from the better-ui skill (surfaces.md) and is GENERAL.

### T9. Depth regime per design (28 independent designs; recounted)

| Regime | Count | REF |
|---|---:|---|
| Flat or near-flat (separation by value, hairline or gutter; shadows only on rare floaters) | 12 | 001, 002, 006, 010, 012, 013, 016, 018, 021, 027, 031, 032 |
| Selective (nav pill, one hero object or panel, floaters) | 8 | 003, 004, 011, 014, 015, 017, 023, 024 |
| Shadow as the system (every card or tile) | 8 | 005, 007, 008, 009, 019, 028, 029, 033 |

Dropped from the first edition's lists as re-crops: 020 and 030 (system, = 019), 025 (flat, = 024, which is selective), 022 (selective, = 002, which the first edition classed flat: the design keeps 002's class), 026 (no hero).

All 8 "system" designs carry the atmospheric-sky tag (15 of 28 designs do); 5 of the 12 flat designs and 2 of the 8 selective ones (004, 017) carry it too, so 7 of the 15 sky-tagged designs are not system-depth. The remaining flat designs are colour-field, paper, dark or type-led pages. Glass-like translucency of any kind is recorded for about 21 of 28 designs (text match on the `surfaces.glass` field); only 5 show a backdrop that actually carries content to blur (REF-005 folders, REF-007 ghost cards, REF-008 overlay, REF-009 frosted card over the painting, REF-010 launcher windows). Strict 1 px hairline borders: 17 of 28 designs (001, 002, 003, 004, 006, 007, 008, 010, 011, 014, 015, 016, 023, 024, 031, 032, 033; reclassified from the records' `borders` text because the first edition's list of 18 was not preserved; 23 if 2 px rules, dashed rules, double strokes and unspecified light borders are counted); 5 records state no card border (012, 013, 018, 021, 028).

## 3. Patterns and taxonomy

### 3.1 Palette strategies (28 independent designs)

| Strategy | REF | Chromatic area | What carries colour |
|---|---|---|---|
| A. Neutral shell, chroma only inside assets | 002, 004 (tabs/panels), 010, 011, 014, 015, 016 | 1-9 % | product UI, 3D renders, brand-tinted cards (OBS-010-036, OBS-015-032, OBS-016-034) |
| B. One brand hue in bounded zones (CTA, one block, accent word) | 001, 003, 008, 009, 012, 013, 018, 023, 024 | 10-24 % | button + panel + word in the same hue; echo the action colour in the hero visual (A3 P14: OBS-012-005/006, OBS-006-007) |
| C. Atmosphere hero, release below | 007, 008, 009, 013, 017, 019, 021, 027-029, 031-033 | hero 45-94 %, rest 0-25 % | sky or mesh in the hero and in the closing block |
| D. Hue is the world | 005 (cyan), 006 (ultramarine light on black), 029, 031 | 40-90 % | one hue as field; type and cards in white/black |
| E. Multi-hue by assignment | 004 (pastel per mode), 017 (chip per product), 012 (vermilion/lime/olive/maroon slabs), 014 (pastel discs) | 4-24 % | each hue = one meaning, equal weight |
| F. Dark mono, colour in imagery | 010 | 4 % | red slashes, brand cards, blue linework |

REF-020 and REF-030 (re-crops of 019), REF-022 (= 002) and REF-025 (= 024) are counted once, under their primary design. The "one dominant hue" claim is true of A-D (counts above); strategy E is the legitimate counter-example and is controlled by lightness and chroma, not by hue count (section 3.3).

### 3.2 Accent budget

Observed on the 18 live pages: at 1 % of area, 0 hues (8 pages), 1 hue (7), 2 hues (3). Hue sectors with at least 0.3 % area: median 2. Functional extras that do not count as accents in the analysts' records: green status chip, gold laurels (#b8892e, OBS-007-022, the only warm accent on that page), orange star ratings (REF-013, 014). Budget that fits the corpus: **1 brand hue, 1 functional hue (status or rating), black or white as the action colour when the brand hue is the field; product-screenshot colours do not count.** The baseline BM-C breaks it: coral, butter, lilac, peach, plum, leaf, sky = six hue families in one UI.

### 3.3 Multi-hue done right (REF-004, REF-017)

Cap's five mode panels share one weight: tints L .935-.956, C .019-.031 at hues 267 / 302 / 168 / 81 / 236 (#e4ebfb, #ede5fb, #e3f3ec, #fbefdb, #e2f0f9); the icon accents sit at L .54-.63. Calendly gives each product a chip colour (lilac #e5daf8 L .91 C .042; lime #d4ef8a L .91 C .13). The method that keeps this from turning into confetti is constant L and C across hues, with hue as the only variable.

### 3.4 Field-colour chapter changes

Analysts' P4 ("mark chapters by flipping the field") is supported: Raycast and GO Club are dark throughout (Y .00-.02 over 15 slices for Raycast, OBS-010-003); every light page that has chapter flips (adjacent slices differing by Y 0.35 or more) has 1-3 of them: 001 one, 002 two, 003 one, 005 one, 007 two, 009 one, 012 three, 014 one, 015 two, 017 two. Flip forms seen: black band for the trust story (REF-002 slice 4 at Y .01, OBS-002-018), saturated closing card (REF-001, 003), navy footer and photo CTA (REF-017), midnight sky finale (REF-005), dark stage panels on a light page (REF-015: #0a0a0a/#111 panels at Y .36 slice). Two or three flips per page is the observed ceiling.

### 3.5 Atmospheric-sky system: durable principle vs trend

Refines `A6-batch.md` section 4 with the numbers above.

Durable (carry these):
1. **Atmospheric perspective as a ramp.** Value rises and chroma falls from zenith to horizon, hue drifts toward cyan as it lightens (T4: 007, 029, 031, 033; chroma .22 to .01). This is why the sky reads as depth instead of a flat blue: it is a physical gradient. Where the ramp runs backwards (REF-019: pale top, saturated floor) it reads as a lit floor under a light beam; both are consistent light stories, an arbitrary gradient is not.
2. **Value zones decide where type goes.** White type belongs in the deep zone (lightest decile of the background at L .57 or below), dark ink and white cards in the pale zone. REF-007 does this and its H1 passes; REF-017 does it by keeping the whole headline zone at L .42-.57.
3. **Edge-loaded atmosphere, calm text lane** (A6 principle 4; REF-029 clouds at both edges, REF-008 mountains at the sides, REF-007 cloud banks below the product).
4. **Saturate the peak, release below** (T3).
5. **Occlusion and the image plane for depth** (cards overlapping line 3 of the Capsule headline, OBS-029-004/005; phone overlapping sky). Depth without a shadow budget.
6. **Sky as meaning only when it has one** (travel, bliss, focus). Where it wraps payments, productivity and an OS alike it is wallpaper.

Trend (treat as default to question): white type at L .70+ (fails); floating glass pill nav; double-stroke white cards with invented round numbers; faint grid/beam overlays under 10 % contrast with no job; mirror-symmetric generated cloud banks; thin white headline weights with a glow (OBS-027-005, OBS-029-003).

Amendments to A6: (a) the hue is an OKLCH 241-265 / HSV 201-221 band but the shipped live heroes are less uniform than the concepts: Portal drifts to violet (230), Calendly sweeps to pink, Cluely mixes a warm wallpaper into the hero; (b) the 4.5:1 bar applies to sub-copy; headlines need 3:1 and 4 of the 7 white-on-sky designs measured (008, 019, 027, 033) fail even that on at least one headline line at the worst decile (T5); (c) the fix is a value decision first (section 9).

### 3.6 Dark technical palette (REF-010; REF-006 and REF-002's band for contrast)

Measured Raycast ramp: page #08090b = oklch(.139 .005 263) at all 7 sample heights (OBS-010-003); nav #0d0d0f (L .160); card interior #0e0c0f-#101012 (L .16-.17); sidebar #18171c (about L .21); window edge #29272a (L about .26) as a 1 px stroke with a faint 6-px spill above it (#08090b to #0f0f11); Text tiers: white headings, #9a9a9c (7.09:1) for descriptions, #6c6d6f (3.85:1, so large text only; used for 20 px follow-up lines), footer links #9a9a9c. Chroma only inside imagery: red slashes (#ee0029 peak, #cd1536 mid; white type over them measures 6.15:1 or better at the worst decile of background pixels, probably because the slashes fade to near-black around the glyphs: inference), blue linework #4888ff, brand-tinted cards. Shipped CSS, re-read for research-review-2 (G2; the first edition attributed `0 30px 50px /.40` to hero-object framing, which is wrong). That drop sits inline on the 17 extension-store cards (`.pFn2Lq_card`): 11 carry a black drop (.40 on 9, .50 on 2), all 17 carry a brand-hue gradient face (16 radial, 1 linear; core alpha .57-.70 on 16 cards, 1.00 on a green one; rim .03-.42), the top light `inset 0 1px .10`, the ring `inset 0 0 0 1px .06` and a tinted glow in the card's own hue (`0 4px 24px` at .09, or `0 0 20px 3px` plus `0 0 40px 20px` at .05-.10 on the 6 cards without the drop). Computed on #08090b: a black .40 drop lowers luminance by only 1.02:1 at its darkest point (.50: 1.03:1), so on this field it is close to invisible; what separates the cards is the coloured face (1.2-1.6:1 against the page at the core, 1.01:1 at the faded rim), the ring and the top light. The framed launcher windows (`.PWOhDG_windowItemInner`) use another recipe: a 6-layer black ladder at alpha .035-.12 (offsets 2.8 to 100 px) between a white .10 ring and a black .10 outer ring, on a `#000000b3` blurred pane. Small objects use opaque black (`0 15px 24px #000` on the 77 px app-icon tile, `0 6px 24px 6px #000` on the modal) and the logo tile emits in its own hue (`0 0 100px 20px #ff493940`). So dark does not mean shadowless and it does not mean one recipe; the visible pieces are rings, top light, tinted glows and coloured faces, and black drops are mostly inert on near-black. A "hairline plus lighter fill" reading of REF-010 is right for plain surfaces (OBS-010-036, the records' "almost none") and incomplete for the gradient cards and framed windows. REF-006 is the emissive variant: navy #0c1640 corners rise to #2454ff behind the phone, a violet #3e3c77 bloom at the bottom, and a CTA whose own glow is the same hue as the field (OBS-006-007, OBS-006-009); REF-002's dark card sits only ~6 luminance points above its band with a hairline and no glow (OBS-002-019).

### 3.7 Colour next to product screenshots

| Pattern | REF | Why it works |
|---|---|---|
| Neutral chrome around colourful UI | 010, 011, 014, 016 | the screenshot's own colours are the only saturation, so it cannot be out-shouted |
| Hue-matched stage | 012 (vermilion button, vermilion panel), 006 (same-hue CTA glow), 001 (blue slab) | button reads as part of the scene (A3 P14) |
| Picture plane behind UI | 003, 004, 008, 009 (wallpaper or painting) | UI gains depth by occlusion and the plane carries the colour |
| Dark stage on a light page | 015 (#0a0a0a/#111 panels, one deep shadow), 017 (navy footer), 001 (navy pills) | the product gets weight without a rainbow |
| Per-mode tinted panel | 004 | tint is 6 % chroma, so the UI inside stays legible |

Checkable condition for all five: the screenshot's edge needs separation of at least a hairline or a lightness step (white UI on sky separated by shadow or a 1 px rim; REF-033 cards use a 1 px #bcddee border plus a glow shadow that is only -4 levels).

## 4. Surfaces

- **Separation on light pages is a lightness step.** Cards #efefef on #fefefe (REF-016: OKLCH L .952 vs .997, delta .045), #f1f3f7 outlined with #dde0e5 (REF-001), white on #f6f6f6 (REF-025: 1-2 L points plus a near-invisible shadow, OBS-025-013), #f2f2f0 grey cards (A1 shared pattern 5). Useful delta: .02-.05 in OKLCH L.
- **Hairlines:** 1 px on 17 of 28 designs (T9); light value #dde0e5 / #e5e7eb / #e2e8f0 (Vovy inset ring), dark value rgba(255,255,255,.06-.13) or #29272a on #0e0c0f. Several sites draw the hairline as an inset box-shadow (Vovy `inset 0 0 0 1px #e2e8f0` x6, Dockset, WorkOS `0 0 0 .5px`), which does not change layout size.
- **Inner highlights:** top 1 px light on dark objects (Raycast `inset 0 1px rgba(255,255,255,.10)` x13 and `.05`), on buttons (Cap `inset 0 1.5px #ffffff1a`), on glass (WorkOS `inset 0 1px 1px #ffffff80`), on light controls (Bevel `inset 0 1px #fff`).
- **Glass:** section 2 T7 plus 3.3. Glass that blurs real content exists in 5 of 28; elsewhere it is an alpha fill (REF-019 pill #8dc3f2 to #bbddf9 = about .25-.30 white with a #c7efff 1 px edge, +12 L; REF-029 nav (4,112,213) to (44,132,219) = about .15 with a #52a0f2 top edge).
- **Textures:** grain on gradients (REF-017 hero "with grain", OBS-017-003; REF-016 CTA "grain-textured gradient", OBS-016-030; REF-007 "speck texture", OBS-007-030) is described by the analysts but I could not measure it: in the JPEG captures the high-frequency residual of those patches is 0.16-0.42 against 0.19 on a smooth navy control, i.e. below what the compression leaves. Grid paper is a deliberate metaphor on REF-012 (two zones only, OBS-012-039); blueprint grid on REF-010's developer section (OBS-010-028); dotted grid in Cap's storage panel (OBS-004-024); faint grids under 10 % contrast on the sky concepts are the trend (A6). Dither and pixel edges are signature moves of REF-010 and REF-018, not a system.
- **Page-as-sheet:** REF-011 and REF-015 end the page with a rounded curtain over a flat field (radius 48 px, heavy shadow, OBS-011-032, OBS-015-029). Colour consequence: the footer field is a second flat colour (#bcc2ce, #e8e8e8), not a gradient.

## 5. Depth and light

Findings (VERIFIED unless noted):
1. **One light direction, from above.** All four profiled shadows have x offset 0, top edge 0, bottom darkest. In the shipped CSS the exception is Cluely's keycap stack, which is lit from the upper left (white highlights at -18/-9 px, dark layers at +10/+15 px): still a single direction inside that object.
2. **Layering beats single shadows.** WorkOS 5 layers (offsets 3/5/10/18/44, blur 4/8/16/30/66, alpha .02-.05); Cluely 6; Raycast 4 on cards and 8 on launcher windows; Dockset 3 plus inner light. A single large blur on a small card is the amateur signature (BM-A's `.doc` uses `0 24px 48px -24px` plus a 2 px contact layer and is fine; its second card has one layer).
3. **Offset about 0.65 x blur, negative spread -0.2 to -0.5 x blur** (fits; Vovy ships offset 18 / blur 48 / spread -16 = 0.38 / 0.33 ratio). Negative spread keeps the shadow under the card and off its sides, which is why side shadows measure 2-12 % of the bottom shadow.
4. **Tinted, not black.** Shadow colour tracks the ground: indigo #110735 (WorkOS), blue #02508c (Vovy), slate #798cb6 / #8591ac (Cluely), plum #201a30 (Dockset), navy/violet ambient (Raycast), blue-grey about oklch(.38 .09 255) measured under REF-019. Pure-black layers exist (Tripsy .10, Vovy .05, Dockset .04, Raycast .035-.12 in the window ladder and .40-.50 on gradient cards, where it is inert on the near-black page) mostly on neutral grounds or as the deepest layer.
5. **Elevation scale by blur**, not by darker colour: contact (1-3 px) / ambient card (20-24 px) / panel (42 px) / hero object (110 px), alpha .05 to .40 in the last tier.
6. **Light that is a thing, not a shadow:** glows come from a visible source and keep the object's hue. Vovy `ht-bloom` (VERIFIED: scale .78 to 1.06, opacity 0 to .86 behind the product); REF-006 phone light; REF-008 halo (blue left, orange right, two glows from the wallpaper behind, OBS-008-010); REF-003 app-cloud radial glow behind the blue icon (OBS-003-013); Cap two-layer pale-blue bloom `0 0 8px 1px / 0 0 28px 4px`; Raycast vignette-lit keyboard (OBS-010-031). Text glows exist (REF-011 final CTA glow on white text at ~2:1; REF-027, REF-029 thin glowing headlines); in my reading all three compensate for low contrast, which a glow does not fix.
7. **Occlusion first** (A6): when UI overlaps type or an image plane, depth needs no shadow budget; REF-029, 028, 019.

Physically convincing, as a test: (a) every shadow in a screenshot falls the same way; (b) bigger or higher objects get longer, softer, lighter shadows; (c) a shadow over colour is a darker version of that colour; (d) a glow sits behind something that could emit it; (e) a ground shadow under an object that stands on nothing (REF-013's black ellipse) is only right if the object is meant to stand.

## 6. Why it works

- Value (not hue) carries hierarchy and legibility; hue carries identity. Pages that vary value in two or three chapters and hold hue constant read as designed; pages that vary hue per section read as assembled.
- The eye reads chroma against surround: 87 % neutral makes 13 % chroma unmissable. A 40-90 % chromatic world (REF-005, 006, 029) works only when the hue is single and the type is white or black.
- A top-lit shadow is the cheapest cue that a card is above the page: the brain assumes overhead light (GENERAL). Tinted shadows keep the surface from going dirty because the transmitted light is coloured.
- Glass over a smooth gradient is a contrast device in disguise: the white fill lifts the pill to the highest value on the page and the rim defines it, so the action reads even at 15 % alpha.

## 7. Implementation recipes

### 7.1 Neutral ramp (OKLCH with hex fallbacks, hue follows the brand family; computed, then rendered in Edge)

```css
:root{
  /* light ramp, H 255, chroma <= .012 */
  --n-0:#fcfdff;   --n-0:oklch(.995 .002 255);
  --n-50:#f5f7f9;  --n-50:oklch(.975 .004 255);   /* page field */
  --n-100:#edf0f4; --n-100:oklch(.955 .006 255);  /* card on field, delta .02 */
  --n-200:#e3e7ec; --n-200:oklch(.925 .008 255);  /* hairline light */
  --n-300:#d5dae0; --n-300:oklch(.885 .010 255);
  --ink-1:#2e3238; --ink-1:oklch(.317 .012 255);  /* 12:1 on --n-50 */
  --ink-2:#50555b; --ink-2:oklch(.448 .012 255);  /* 7:1 */
  --ink-3:#6d7279; --ink-3:oklch(.551 .012 255);  /* 4.5:1: smallest body-text grey */
  --ink-4:#8a9097; --ink-4:oklch(.650 .012 255);  /* 3:1: large text, icons only */
}
```
Dark ramp (Raycast-matched: oklch(.14 .005 262) renders #08090b exactly):
`--d-0:oklch(.14 .005 262)` #08090b page; `--d-1:oklch(.17 .005 262)` #0e0f12 raised; `--d-2:oklch(.20 .006 262)` #151619; `--d-3:oklch(.24 .006 262)` #1e1f22; `--d-line:oklch(.27 .006 262)` #252629; text `#fff`, `--d-text-2:oklch(.687 .003 286)` (#9a9a9c, 7.1:1), `--d-text-3:oklch(.573 .005 262)` (#77787b, 4.5:1). Step between dark tiers is delta L .03-.04.

### 7.2 Sky ramp with value zones

```css
:root{
  --sky-top:#2c6be7; --sky-top:oklch(.56 .20 262);   /* white text 4.8:1 */
  --sky-mid:#6aa9ed; --sky-mid:oklch(.72 .12 252);   /* ink text 7.0:1  */
  --sky-low:#bddcf7; --sky-low:oklch(.88 .05 245);   /* ink 12.2:1      */
  --sky-hz:#ecf3fa;  --sky-hz:oklch(.96 .012 250);
  --ink-sky:#0d1a32; --ink-sky:oklch(.22 .05 262);
}
.hero{background:linear-gradient(180deg,var(--sky-top) 0,var(--sky-mid) 45%,var(--sky-low) 80%,var(--sky-hz));}
.hero h1{color:#fff}                 /* sits in the --sky-top band only */
.hero .below-fold-card{color:var(--ink-sky)}
```
Rule of use: white type only where the lightest decile of the computed local background is at or below L .567 (4.5:1) or .668 (3:1, 24 px and up; Y 0.183 / 0.30); beyond that switch the text to `--ink-sky`.

### 7.3 Shadow stacks (rendered in Edge on `--n-50`, compared with the measured darkness profile)

```css
:root{
  --sh-c: 0.2 0.02 255;                                   /* shadow colour L C H: ground hue, dark */
  --sh-1: 0 1px 2px oklch(var(--sh-c) / .12);                                            /* control */
  --sh-2: 0 1px 3px oklch(var(--sh-c) / .22), 0 12px 22px -12px oklch(var(--sh-c) / .24); /* card, REF-007 */
  --sh-3: 0 28px 42px -20px oklch(var(--sh-c) / .17), 0 2px 6px oklch(var(--sh-c) / .06); /* panel, REF-004 */
  --sh-4: 0 72px 110px -24px oklch(0 0 0 / .40);                                          /* hero object, REF-015 */
  --sh-tint: 0 18px 48px -16px oklch(.38 .09 255 / .32);                                  /* coloured ground, Vovy/REF-019 */
}
```
Rendered check (darkness fraction at 2/6/12/24/40/60/90/130 px below the edge): `--sh-2` .125 .072 .036 .004 vs measured REF-007 .14 .052 .04 .01; `--sh-3` .113 .084 .064 .032 vs REF-004 .103 .09 .068 .043; `--sh-4` .235 .235 .231 .219 .19 .15 .081 .024 vs REF-015 .24 .24 .233 .197 .153 .128 .08 .052. Top edge 0.00-0.01 for all. The 5-layer WorkOS ladder is the high-polish variant: offsets 3/5/10/18/44 px, blur 4/8/16/30/66 px, alpha .02-.05, one tinted colour.

Dark variants (Raycast, VERIFIED in source, rewritten in OKLCH; two recipes, not one):
`--sh-d-win: 0 0 0 1px oklch(1 0 0 / .10), 0 0 0 1.5px oklch(0 0 0 / .10), 0 2.8px 2.2px oklch(0 0 0 / .035), 0 6.7px 5.3px oklch(0 0 0 / .047), 0 12.5px 10px oklch(0 0 0 / .059), 0 22.3px 17.9px oklch(0 0 0 / .07), 0 41.8px 33.4px oklch(0 0 0 / .086), 0 100px 80px oklch(0 0 0 / .12)` (framed window or screenshot);
`--sh-d-card: inset 0 1px oklch(1 0 0 / .10), inset 0 0 0 1px oklch(1 0 0 / .06), 0 4px 24px oklch(.29 .18 265 / .09)` on a face of `radial-gradient(85% 70% at 50% 38%, oklch(<brand L .4 C .12> / .70), oklch(<ground> / .06))` (brand-faced card; the shipped cards add `0 30px 50px oklch(0 0 0 / .40)`, which is inert on a #08090b page and only shows over lighter art). These were not rendered in Edge here; they are source values.

### 7.4 Glass with fallbacks

```css
.glass{                                   /* base = the fallback: readable with no blur */
  background:oklch(1 0 0 / .72);
  border:1px solid oklch(1 0 0 / .6);
  box-shadow:inset 0 1px 1px oklch(1 0 0 / .5), 0 8px 24px -8px oklch(.38 .09 255 / .25);
}
@supports ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){
  .glass{background:oklch(1 0 0 / .22);
         -webkit-backdrop-filter:blur(14px) saturate(160%);backdrop-filter:blur(14px) saturate(160%)}
}
@media (prefers-reduced-transparency:reduce){
  .glass{background:oklch(1 0 0 / .94);-webkit-backdrop-filter:none;backdrop-filter:none}
}
@media (forced-colors:active){.glass{background:Canvas;border-color:CanvasText}}
```
Corpus numbers: alpha .14-.30, blur 8-14 px (up to 22-24 with saturate 160-180 %), rim .45-.70, top light .50. Text on glass must be checked against the lightest backdrop it can sit over (section 9). `prefers-reduced-transparency` browser support was not checked; the pattern works with or without it because the base style is already the fallback.

### 7.5 Radius ladder

```css
:root{--r-ctl:10px; --r-chip:14px; --r-card:28px; --r-slab:40px; --r-pill:999px;
      --pad-card:12px; --r-inner:calc(var(--r-card) - var(--pad-card));}   /* concentric: 16px */
```

## 8. Accessibility method: text over images and gradients

Per text block in the hero capture (desktop and 390 px), not per colour token:
1. Screenshot at DPR 1 with `tools/capture.py` (fold image). Its `contrast` section already does steps 2-3 for sampled text elements (mode `solid` exact; mode `sample` for text over imagery); the script below reproduces it for a bbox cropped by hand from a still.
2. Crop each text bbox (from DevTools or the DOM), take the text colour, and compute WCAG 2.x contrast at the **median** and at the **worst decile** of the rendered background behind the text (background set = the 60 % of pixels farthest in luminance from the text, so antialiasing is dropped; worst decile = its 10th percentile, the part of the field closest to the text colour). Report both; pass or fail on the worst decile. A gradient moves under the type, so a median can pass while one stretch of the line fails (REF-008 line 1: 3.10 median, 2.92 worst decile).
3. Threshold by role (WCAG 2.x SC 1.4.3): large text (24 px regular, 18.66 px bold or heavier) 3:1; all other text and UI labels 4.5:1; decorative text exempt. This single pair of values is what the rules use.
4. If it fails, fix in this order: (a) change the text colour to the ink of the zone (dark ink on L .6+, white on L .57 or lower; first-edition medians: REF-033 line 2 goes from 2.19:1 to 7.86:1, REF-019 line 1 from 1.81 to 9.51); (b) move the text into the deeper zone of the ramp; (c) darken the zone behind the type with a local scrim, not the whole sky (white on #66b6f5 needs a 20 % navy `#132b5a` layer for 3:1 and 43 % for 4.5:1: heavy, which is why (a) is cheaper); (d) text-shadow and glow do not count toward contrast.

```python
from PIL import Image
def lin(c): c/=255; return c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
def Y(p): return .2126*lin(p[0])+.7152*lin(p[1])+.0722*lin(p[2])
def CR(a,b): a,b=max(a,b),min(a,b); return (a+.05)/(b+.05)
def zone(path,box,light_text=True):
    Ys=sorted(Y(p) for p in Image.open(path).convert('RGB').crop(box).getdata()); n=len(Ys)
    yt=Ys[int(n*.985)] if light_text else Ys[int(n*.015)]              # text luminance
    bg=sorted(sorted(Ys,key=lambda v:-abs(v-yt))[:int(n*.6)],key=lambda v:abs(v-yt))
    return CR(yt,bg[len(bg)//2]),CR(yt,bg[int(len(bg)*.10)])            # (median, worst decile): pass/fail on the second
```
(Pillow's `getdata` is deprecated in 14; use `get_flattened_data` there. `tools/capture.py` uses the 0.03928 sRGB knee, this script 0.04045: the difference is below 0.01 in ratio.) APCA was not evaluated here; the thresholds above are WCAG 2.x ratios, which is what review tooling reports. Replacing the first edition's script (text at the 98.5th percentile, background = lower 55 %, worst at 95 % of that set) changed no row of T5 by more than 0.05 below 6:1.

## 9. Contrast with the unguided baseline (benchmarks/runs, RED observations R2, R7, R10)

| | BM-A premium AI SaaS | BM-C playful consumer | Corpus (18 live pages) |
|---|---|---|---|
| Page field | #F6F4EE oklch(.967 .008 91) | #FFF5E6 oklch(.974 .023 78) | 12 neutral white, 2 cool tint, 1 faint warm (C .005), 2 dark, 1 saturated |
| Hue families in UI | 2 (rust #A4451C H41, green #1F3D33 H170) | 6 (coral H34, butter 90, lilac 295, peach 49, leaf 159/136, sky 240; plum 314 as ink) | 0-2 at 1 % area; median 1 |
| Chromatic area | not measured (flat paper plus one dark band) | not measured | median 13 % |
| Depth | 2 shadow declarations; border 1px #DDD9CC plus shadow `0 24px 48px -24px /.22, 0 2px 6px /.05` | hard offset `0 5px 0 ink` plus 2 px ink borders (neo-brutal), `0 40px 60px -20px /.45` on one object | regimes (28 designs): flat 12 / selective 8 / system 8 |
| Contrast | ink on field 15.2:1; rust on field 5.5:1 | coral CTA uses ink text 5.9:1 (white on coral would be 2.75); coral on cream 2.55:1 if used as text | n/a |
| Image plane, gradient, glow, texture | none | pastel circles with no meaning (R7) | atmospheric-sky tag on 15 of 28 independent designs; photographic or painted plane in the hero of most live sites |

Reading: the baseline's colour discipline is fine (BM-A is restrained; BM-C breaks the hue budget); what it lacks is a decision. Two opposite briefs received the same warm-tinted field, and then no atmosphere, no chapter flip beyond one dark band, no tinted shadow, no value-zoned type. The finding is sameness across unlike briefs (n=2 runs, so a hypothesis about the baseline, not a measured rate), not that warm paper is wrong: the corpus is a software-launch gallery where white fields dominate, and craft, editorial or hospitality briefs may rightly want paper. The corpus-derived practices that would have changed the output: record the field and its reason per brief (T1 modal fields are a menu, not a mandate), tint shadows toward the ground, plan one chroma peak and one bookend, and verify contrast per text block.

## 10. Domain anti-patterns

- White H1 or sub on a pale sky (L above .67) with a glow standing in for contrast (REF-019, 027, 033, 008, 029 line 3).
- The same field, type voice and accent handed to every brief by default (BM-A and BM-C chose one warm paper field for two opposite briefs; n=2). A warm paper field chosen for a brief and recorded is fine.
- Mixing depth regimes: flat cards plus one black ellipse (REF-013 OBS-013-025), or system shadows on some cards and none on siblings.
- Single-layer large blur on a small card; shadow colour pure black on a coloured ground; shadow offset in x.
- Light-on-light stacked translucent surfaces (apple-design L184), and blur over a flat gradient that has nothing to blur.
- Glass nav, double-stroke white cards and invented round numbers as a house style (A6 trend list).
- Colour per section instead of per meaning; hue sweeps used as decoration on a page that also has a brand hue.
- Faint grid/beam overlays (under 10 % contrast) with no function; texture inside the copy lane.
- Placeholder or unloaded media shown with dim 1.4-2:1 text (REF-005 OBS-005-008, REF-011 OBS-011-034): design the idle state in the same palette.
- Cool greys adopted without a decision (Cluely theme values H 257-265 C .006-.034, apparently the Tailwind default); not wrong, but confirm the tint is chosen.

## 11. Open questions and what would settle them

1. True CSS of the captured screenshots (the raw source is the current site). Settle by diffing capture date vs source or re-capturing with `tools/capture.py` and reading computed styles.
2. Grain: measure in a lossless capture or from source (`feTurbulence`, noise PNG). Not done.
3. Whether the sky H 241-265 cluster is a trend or a physical default: needs a non-sky blue-field comparison (e.g. 10 more live pages) and an age ordering.
4. Browser support of `prefers-reduced-transparency` in the 2026 evergreen set: NOT CHECKED (no web research in this domain brief).
5. Colour-blind safety of the status pair (green chip vs red chip) in the concepts: not measured.
6. Mobile (390 px) behaviour of every ramp and shadow: no responsive evidence for the concepts; live sites not re-captured at 390 px here.
7. Whether tinted-shadow hue should follow the brand hue or the ground hue when they differ: evidence conflicts (Vovy blue on white ground vs Dockset plum on a light grey). Settle with a controlled render.
8. Dark scheme rendered: the Dockset and Cap dark rules were read in source only; no capture was taken with `prefers-color-scheme: dark` emulated (`tools/capture.py` sets only reduced-motion). Settle by emulating the media feature and measuring T5-style contrast per tier.
9. Forced-colors: 3 of 6 sites with CSS ship rules (section 14), none was rendered under forced-colors emulation; `tools/capture.py` has no forced-colors switch. The statement that `box-shadow` and background images are overridden in forced-colors mode is GENERAL (CSS Color Adjust, not fetched here).
10. Whether the wider Dockset dark tier steps (delta L .07-.11 from #111) or Raycast's (.03-.04 from #08090b) read better is untested; the difference may follow from the base lightness (L .178 vs .139).

## 12. Specialist observations (OBS-nnn-CS-n)

- OBS-007-CS-1: review card shadow: darkness .14 / .05 / .04 / .01 at 2/6/12/24 px, 0 at 40 px; top 0; sides .015 to 0 by 12 px; R=G=B (neutral); two layers.
- OBS-015-CS-1: #111 editor panel shadow: .24 at 2 px, .15 at 40, .08 at 90, .05 at 130; top 0; sides .12 to 0 by 60 px; neutral; fit about `0 76px 108px -24px /.29`.
- OBS-004-CS-1: Cap panel shadow: .10 / .09 / .07 / .04 at 2/6/12/24 px, 0 by 40 px; fit about `0 28px 42px -20px /.17`; faint cool cast.
- OBS-019-CS-1: under the REF-019 card shell the pixel is (206,218,228) vs ground (242,246,251): blue-grey shadow, still -2 levels at 45 px.
- OBS-019-CS-2: email pill glass: fill #8dc3f2 to #bbddf9 (white alpha about .25-.30), 1 px edge #c7efff / #d6f7ff.
- OBS-029-CS-1: Capsule nav glass: (4,112,213) to (44,132,219), alpha about .15; top edge #52a0f2; dark line above (#0b66c1).
- OBS-029-CS-2: H1 contrast over lines 1-3 4.54 / 3.63 / 3.46 (median), worst decile 4.29 / 3.41 / 3.09; sub 2.84 median, 2.42 worst decile (capture.py method).
- OBS-033-CS-1: H1 contrast 2.60 / 2.16 median, worst decile 2.44 / 1.70; sub 1.79 / 1.43; dark ink would give 7.86:1 on line 2 (first-edition median).
- OBS-019-CS-3: H1 line 1 at 1.72 median / 1.58 worst decile, line 2 at 1.97 / 1.67; ink would give 9.51 on line 1 (first-edition median).
- OBS-007-CS-2: Artec H1 4.43 median / 4.21 worst decile, "Easy Mode." 3.58 / 3.38, sub 3.09 / 2.98, 14 px micro 3.21 / 2.85 (first-edition method, not recomputed); hero Y per third of blue share 99 / 95 / 59 %.
- OBS-008-CS-1: Cluely H1 3.10 / 2.57 median, worst decile 2.92 / 2.43 (both lines fail 3:1); sub 2.05 / 1.92: the sub-copy on a live site fails 4.5 by more than half.
- OBS-017-CS-1: Calendly hero H1 5.55 median / 5.39 worst decile, sub 4.94 / 4.75, 13 px micro 4.28 / 3.99 (first-edition method, not recomputed): bg L .42-.57.
- OBS-017-CS-2: hue sweep across the hero card at x 8 %: OKLCH H 260 to 269 to 338 to 10, L .42 to .80; at x 92 % H 255 to 276 to 300 to 321 to 349.
- OBS-007-CS-3: ramp at x 8 %: #2967f0 (.56/.22/263), #3273f1, #70a7fa, #99c3ff, #efecf4 (.95/.01/303).
- OBS-010-CS-1: Raycast window edge #29272a (L about .26) on #08090b and #0e0c0f interior; 6 px spill above the top edge; card interior (16,16,18), sidebar (24,23,28).
- OBS-010-CS-2: #6c6d6f on #08090b is 3.85:1, #9a9a9c is 7.09:1; white on #cd1536 is 5.59:1, on #ee0029 is 4.50:1.
- OBS-004-CS-2: Cap mode tints L .935-.956, C .019-.031 over five hues; icon accents L .54-.63.
- OBS-010-CS-3: Raycast `.pFn2Lq_card` (extension-store cards): 17 inline `box-shadow` styles, 11 with `0 30px 50px rgba(0,0,0,.40|.50)` (.40 x 9, .50 x 2); every card has a brand gradient face (16 radial, 1 linear) and a tinted glow; black .40 over #08090b lowers Y by 1.02:1 (computed). Source: `scratchpad/motion/h/raycast.html`.
- OBS-010-CS-4: Raycast `.PWOhDG_windowItemInner` window ladder `0 0 0 1px #ffffff1a, 0 0 0 1.5px #0000001a, 0 2.8px 2.2px #00000009 ... 0 100px 80px #0000001f` (6 black layers alpha .035-.12) on `#000000b3` with `blur(10px)`.
- OBS-016-CS-1: Dockset `:root` dark tokens: page #111 (L .178), raised #282828, surface #2b2b2b, panel #202020, hairline #474747 (2.03:1), ink #f5f5f5 (17.3:1), muted #c2c2c2 (10.6:1), faint #a7a7a7 (7.85:1), focus ring #8bbcff (9.65:1); light counterparts #fff / #fff / #f2f2f3 / #f5f5f6 / #dfdfe2 (1.33:1) / #202026 (16.2:1) / #6f6f77 (4.98:1) / #74747c (4.63:1) / #3974d5 (4.53:1). Accent icons lifted from #2877e4 / #9364d9 / #269d85 to #8bbcff / #b79bef / #6fc7ae.
- OBS-004-CS-3: Cap ships 4 `prefers-color-scheme: dark` blocks, none of which is a page-level dark theme: create-next-app `:root` boilerplate vars, `body,html{color:#000}` (text pinned black), Tailwind `dark:` utilities for red/blue banners and `code`, all in `cap.css`.
- OBS-CSS-CS-1: shipped source (14 sites) shows 6 of 7 readable drop-shadow colours tinted, `prefers-reduced-transparency` on 3 of 14, backdrop blur 8-14 px typical.
- OBS-BM-CS-1: BM-A tokens #F6F4EE / #14201B / #A4451C / #1F3D33; BM-C tokens #FFF5E6 / #2A1A2E / #FF6F4F plus butter, lilac, peach, leaf, sky; BM-C `.btn-coral` uses ink text.
- OBS-RENDER-CS-1: tokens of 7.3 and glass of 7.4 rendered through `tools/capture.py` (desktop), 0 console errors, `oklch()` parsed; the sky ramp rendered #3473e7-class values at the top; the glass base style stays readable.

## 13. Dark scheme as shipped: Dockset and Cap (research-review-2 coverage gap)

Source: `scratchpad/motion/h/dockset.css`, `dockset.html`, `cap.css` (current sites, not the captures; read in source, not rendered in dark mode here; NOT CHECKED visually). Contrast ratios and OKLCH L computed from the hex values by me.

**Dockset** declares `color-scheme: light dark` on `:root`, one `prefers-color-scheme: dark` token block of 10 custom properties, seven more dark blocks for components, and a per-scheme `<meta name="theme-color">` (#ffffff light, #111111 dark). 8 dark blocks in all, as the review counted (plus one `light` block).

| Token | Light | CR vs page | L | Dark | CR vs page | L |
|---|---|---:|---:|---|---:|---:|
| page | #ffffff | n/a | 1.000 | #111111 | n/a | .178 |
| raised | #ffffff | 1.00 | 1.000 | #282828 | 1.28 | .277 |
| surface | #f2f2f3 | 1.12 | .961 | #2b2b2b | 1.33 | .289 |
| panel | #f5f5f6 | 1.09 | .970 | #202020 | 1.16 | .244 |
| hairline | #dfdfe2 | 1.33 | .905 | #474747 | 2.03 | .398 |
| ink | #202026 | 16.20 | .246 | #f5f5f5 | 17.32 | .970 |
| muted | #6f6f77 | 4.98 | .544 | #c2c2c2 | 10.60 | .814 |
| faint | #74747c | 4.63 | .562 | #a7a7a7 | 7.85 | .728 |
| focus ring | #3974d5 | 4.53 | .571 | #8bbcff | 9.65 | .787 |

What the source shows: (1) the dark scheme is a token swap, not a filter or inversion; components read `var(--page)` etc. (2) Dark neutrals are untinted (C 0) while the light neutrals carry C .001-.012 at H 286. (3) Surfaces are raised by lightness in steps of delta L .07-.11 above the page (Raycast uses .03-.04 above a darker L .139 page); the hairline is lifted from 1.33:1 to 2.03:1. (4) Text is off-white (#f5f5f5), not #fff, and the lower tiers are brighter than their light counterparts (muted 4.98:1 to 10.60:1; faint 4.63:1 to 7.85:1): every dark tier clears 4.5:1 by a wide margin. (5) Accent colours are re-picked, not reused: icon blue, purple and green go from #2877e4 / #9364d9 / #269d85 (4.33 / 4.15 / 3.36:1 on white) to #8bbcff / #b79bef / #6fc7ae (9.65 / 8.05 / 9.40:1 on #111, L .75-.79). (6) Components that carry their own surface are overridden separately: the download band becomes `#22211f` (warm near-black, L .248) with a faint plum radial, text #f5f2eb (14.4:1) and #c4bfc9 (8.9:1), and an inverted button #f5f2eb on #29282b (13.1:1); glass previews swap to a translucent dark fill with the same inset highlights plus `0 8px 24px #0000004d`; keycaps become `#3a3a3a` with a `#707070` rim; cyan and blue fills of a widget are re-alphaed. (6b) One shipped near-miss: the dark feature label is #22a0fa on #213742 at 12 px, 4.42:1 (the light label is #0869b0 on #def2fb at 4.98:1), below 4.5:1 for small text.

**Cap** ships 4 dark blocks but no page-level dark theme: (1) the create-next-app `:root` variables (`--foreground-rgb`, `--background-start-rgb`), (2) `body,html{color:#000}` inside the dark query (text pinned black on the unconditional `#f2f2f2` background, so the marketing page opts out of dark), (3) a block of Tailwind `dark:` utilities for banners and app components (`bg-red-950`, `text-red-300/400`, `bg-[#4785ff]/[0.16]`, Radix-style `--blue-4`, `--gray-2` steps), and (4) a `code` background. The count "Cap has 4 dark rules" therefore overstates support: it is boilerplate, a light pin and status-colour utilities.

Reading for the rules (COLOR-012): when a brief ships dark, the working example is Dockset's token swap with re-picked accents and per-component overrides; the contrast of every tier must be re-measured in the dark palette, not carried over. One real source of a complete dark scheme and one partial; n is small and both are software sites.

## 14. Forced colours as shipped

Of the six sites with CSS in the source set (Artec, Cap, Cluely, Dockset, Raycast, WorkOS; Bevel is HTML only) three contain `forced-colors` rules and none contains more than three. Artec: `@media (forced-colors:active){._displayBlue_hsugr_138{-webkit-text-fill-color:currentColor;background:0 0}}` (gradient text falls back to the system text colour) and `forced-color-adjust:none` on a custom switch. Cluely: Tailwind-generated `outline-hidden` utilities that leave a `2px solid #0000` outline (a transparent outline shows as a visible one in forced colors, so the focus indicator survives); not hand-written rules. Dockset: `appearance:auto` and a hidden custom arrow so native radios and selects return. Cap, Raycast and WorkOS: none. None of the six has a forced-colors fallback for shadow-only separation, gradient surfaces or backdrop-filter glass (absence of a rule is not proof of a failure: not rendered here). GENERAL (not fetched in this session): in forced-colors mode the UA overrides colours with system colours and drops box-shadow and most background images, so a boundary drawn only by a shadow or a one-step lightness difference disappears; the glass recipe in 7.4 already carries a `forced-colors` branch.

## Corrections log (research-review-2)

| ID | Status | What changed |
|---|---|---|
| G2 | fixed | Raycast `0 30px 50px /.40` reattributed: it is inline on 17 extension-store cards with brand gradient faces and tinted glows (11 carry the black drop, .40 x 9 and .50 x 2); the framed launcher windows use an 8-layer ladder at alpha .035-.12 plus rings. T7 rows, 3.6, 7.3 dark variants, OBS-010-CS-3/4 rewritten; SURF-006 and COLOR-008 re-derived (black drop is inert on #08090b: 1.02:1 computed; the old "no card drop above .10" validation contradicted the shipped page and was removed). |
| G7 | fixed | Corpus counts recounted over the 28 independent designs (S28): depth regimes 12 / 8 / 8 (was 14 / 9 / 10), sky tag 15 of 28 (was 17 of 33), blue-field hue 10 of 13 (was 11 of 14), saturation falls 7 of 9, hairlines 17 of 28, radii 25 of 28 with median 4 distinct radii (was 28 of 33, median 3), median chroma 18.7 % over designs. "All system-depth pages are sky" kept as a fact (8 of 8) with its counterpart (7 of 15 sky pages are not system). |
| G10 | partial | COLOR-001/002 calibration is stated as all-pixels. A section-band masked sensitivity run on the 18 live pages (7 pages affected) moved chromatic share by -1.8 to +4.1 points and changed no pass/fail; hero-embedded screenshots could not be masked (no bounding boxes). Validation text fixed to the all-pixels basis. |
| G11 | fixed | T5 recomputed with the `tools/capture.py` method; both median and worst decile reported; rules use the worst decile; section 8 script replaced; REF-008 now fails both lines. |
| G12 | fixed (colour side n/a) | See `assets.md` corrections log. |
| G14 | fixed | SHADOW-002 validation scoped to drop shadows. |
| Adaptability | fixed | COLOR-003 no longer penalizes warm paper (the defect is one palette for unlike briefs, n=2); COLOR-007 generalized beyond sky (Y thresholds); SHADOW-001 no longer ties system depth to sky. |
| G4 | fixed | COLOR-006 uses WCAG 4.5:1 normal and 3:1 large (>= 24 px or >= 18.66 px bold) at the worst decile; an integrator reconciles other domains. |
| Coverage | added | Sections 13 (dark scheme), 14 (forced colours); COLOR-012, COLOR-013. |
| Naming | done | OBS-xxx-Sn renamed OBS-xxx-CS-n; OBS-S-CSS, OBS-BM-S1, OBS-S-RENDER became OBS-CSS-CS-1, OBS-BM-CS-1, OBS-RENDER-CS-1. A grep of the other specialist files found no citation of the old colour IDs (`motion.md` records its own rename to `-MO-`). |
| Survivorship | added | Caveat in the header and in the rules file. |
