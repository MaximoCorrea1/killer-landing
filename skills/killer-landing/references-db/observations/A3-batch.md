# A3 batch - Visual forensic analysis

Analyst A3. References: REF-005, REF-012, REF-006, REF-016 (full-page captures, 1920 px wide, PIL measurements on the originals; px = CSS px at a 1920 viewport, STRONG). OBS line format: `OBS-<ref#>-<nnn> | region | kind | confidence | statement | numbers`. Fonts are never named as fact; motion is never VERIFIED from a still. Crops live in research/crops/REF-XXX/ (10 per reference). YAML records: research/refs/REF-005.yaml, REF-006.yaml, REF-012.yaml, REF-016.yaml.

Inventory notes (inventory not edited): REF-005 identity stays UNKNOWN (a solo-designer essay microsite on conversation design; no wordmark or URL visible). REF-006 is the product GO Club (steps & water) by Arkade Club Private Limited, not only the tagline. REF-012 Rayon and REF-016 Dockset confirmed by visible wordmarks.

## REF-005 - "conversation design" (identity UNKNOWN)

Capture: 1920x17036, 17 tiles. No wordmark, nav or URL appears; the closing text calls it a personal 2-month project, so it is recorded as a solo-designer editorial microsite (YAML identity.site = UNKNOWN, site_confidence UNKNOWN). Inventory row says "unknown", so no correction. About 6490 px of the capture are blank (pinned or scroll-triggered scenes).

### Observation log

OBS-005-001 | nav | observed | VERIFIED | No navigation: no bar, logo, links or CTA in any of the 17 tiles; the page opens straight on the headline | tiles t01-t17
OBS-005-002 | hero | observed | VERIFIED | Top edge is a white cloud bank (y 0-130) whose scalloped lower border runs across the full 1920 width and sets the cloud motif before any text | cloud rows y 0-140
OBS-005-003 | hero | measured | VERIFIED | Headline "conversation design" in 2 lines, black, lowercase, heavy geometric sans, left-aligned at x 393; "d" ascender 137 px (y 722-859) => about 190 px type; baseline pitch about 157 px (0.83); line 1 spans x 393-1530 | width about 1130, font about 190
OBS-005-004 | hero | observed | VERIFIED | Headline sits in the lower-middle of the first screen (y 559-899), leaving about 430 px of empty cyan above it under the cloud edge; content is not vertically centred | empty band y 140-560
OBS-005-005 | hero | observed | VERIFIED | Two glossy gel clouds (about 245 and 280 px wide) overlap the first and last letters of "conversation", and a tilted white speech bubble (x 880-1139, y 680-839) with the definition covers part of "design"; letters are hidden by design; this is deliberate collage but it cuts legibility of the first thing read, and there is no CTA, logo or subheadline beyond the bubble | clouds at x 210-455 and 1340-1630
OBS-005-006 | hero | measured | VERIFIED | Sky colour is flat #31c0e3 (sampled at y 300, 5500, same value) with a faint dotted noise at y 0-60; no gradient anywhere in the sky | #31c0e3
OBS-005-007 | transition-1-2 | observed | VERIFIED | A 1-px dashed horizontal rule (#2cbcdf) runs the full width at y 1200 as a chapter mark; about 120 px of air above it, 70 px below before the first text | rule y 1200
OBS-005-008 | section-2 | measured | VERIFIED | Paragraph "Dada Babies begin with a single sound..." in a 766 px column (x 576-1342), 36-37 px bold, line pitch 48 px; "Dada" is a white pill (113x58, radius 999); words are dim teal #13a1c5 (contrast 1.41:1 with the sky) | y 1270-1660
OBS-005-009 | section-2 | inferred | STRONG | All paragraphs show only the first word in black and the rest dim: a scroll-linked word-by-word reveal caught at its start state, so the capture cannot show the readable state | 5 paragraphs
OBS-005-010 | section-3 | measured | VERIFIED | Statement "We spend our lives layering systems on top of our natural speech." in 3 centred lines, about 88 px bold (line pitch 92), spans x 466-1455; "We" black, rest dim | y 1917-2188
OBS-005-011 | section-3 | observed | VERIFIED | Caption "moving further away from the raw simplicity of our first words" at about 22 px, 2 centred lines, 55 px under the statement; "moving" black | y 2230-2280
OBS-005-012 | section-4 | observed | VERIFIED | "But now, we're at a turning point..." paragraph (x 576-1337, 36 px, pitch 52) includes inline UI chips: "Buttons" with arrow (outlined pill) and "Sliders" with a toggle knob, sized to the text; the last word "invisible" is ghosted | chips y 2700-2800
OBS-005-013 | section-4 | inferred | STRONG | The chips make the copy self-illustrating (the sentence about buttons and sliders contains a button and a slider), a small native device in place of imagery | -
OBS-005-014 | section-5 | observed | VERIFIED | Chat-bubble device: rounded-square photo avatar (80 px, glass rim) at x 915-1005 and a white speech bubble (243x90) "To understand this shift, we need to look back at how we connect" | y 3190-3280
OBS-005-015 | section-5 | measured | VERIFIED | Chapter title "fixed context" in black, heavy, about 100 px (2 lines, y 3454-3616, x 1076-1411), placed right of centre; a 4-line note at x 1493-1757 (14 px, dim teal) sits beside it | asymmetric layout
OBS-005-016 | section-5 | inferred | STRONG | The right-weighted placement after a run of centred columns is the main change of alignment on the page; it signals a new chapter without a divider | -
OBS-005-017 | section-6 | observed | VERIFIED | Timeline strip: rounded-square tiles (about 244 px, 30 px radius, 3-px translucent rim) with postage-stamp art (pink engraving "oral tradition", cuneiform tablet "written language", printing type "printing pres..."), dashed vertical rules between, captions in dim teal 14 px; first tile at x 1090, third cropped by the viewport edge | tiles y 4156-4430, x 1090-1920
OBS-005-018 | section-6 | inferred | STRONG | Tiles are blurred in the capture (entrance animation mid-state) and the strip is clearly a horizontal-scroll or pinned scene; remaining tiles are not rendered | -
OBS-005-019 | transition-6-7 | measured | VERIFIED | From y 4450 to y 7456 the page is empty sky: about 3006 px, one fifth of the page, with nothing but the background colour | blank 3006 px
OBS-005-020 | transition-7-8 | measured | VERIFIED | Cloud-bank wipe at y 7456-7540: white clouds rise from below the sky with glossy shading, sky to white in about 80 px | y 7480-7560
OBS-005-021 | section-8 | measured | VERIFIED | White field with centred 3-line statement "The new era is about teaching machines to speak 'human." in black, about 64 px (line pitch 105-108), x 513-1405; no dim state, the text is fully black | y 7871-8169
OBS-005-022 | section-8 | inferred | STRONG | The field inversion (cyan to white) is the visual cue for the thesis ("new era"); the only statement on the page that is fully readable in the capture | -
OBS-005-023 | transition-8-9 | measured | VERIFIED | White section ends at y 8480 with a hard-edge cloud rim and sky returns; from 8480 to 9840 nothing but sky (1360 px) | y 8480-9840
OBS-005-024 | transition-9-10 | measured | VERIFIED | Second cloud bank at y 9840 leads into a white zone that is empty for about 1020 px (y 9840-10860); no text rendered | blank 1020 px
OBS-005-025 | section-10 | measured | VERIFIED | Back in sky at y 10860: "As we move into this third wave..." (y 11025-11200) and "When two humans talk..." (y 11340-11640), both left-aligned at x 576, 36 px, dim except the first word | column 576-1342
OBS-005-026 | section-11 | measured | VERIFIED | "emerging trends" title in tone-on-tone teal (about #1aa3c7 on #31c0e3, 1.38:1), about 150 px heavy lowercase (2 lines, y 11993-12237, x 630-1286), visually a watermark | contrast 1.38
OBS-005-027 | section-11 | measured | VERIFIED | Four pinned note cards at x 367-1552: 260 px wide, 308 px pitch, heights 273 / 215 / 270 / 229 px at staggered tops (12267, 12310, 12315, 12265), fill #f2f5f3 with paper grain, radius about 20, a blue glossy pin dot centred on each top edge; 14 px body with bold keywords (swarms, Adaptive UIs, machines) | cards y 12265-12585
OBS-005-028 | section-11 | inferred | STRONG | The cards are the only dense, readable, high-contrast content outside the black statements; their 14 px body in a 1920 canvas is small | -
OBS-005-029 | section-12 | measured | VERIFIED | "We are no longer just 'Conversation Designers' writing chat bubbles; we have evolved into AI Product Designers..." 6 lines at 36 px (x 576-1322, y 12896-13200); a large glossy cloud (about 280 px) sits at the right margin, cut by the viewport | cloud x 1640-1920
OBS-005-030 | transition-12-13 | observed | VERIFIED | Second dashed rule at y 13280 closes the argument; the avatar (about 80 px) reappears at y 13370 above the next title | rule y 13280
OBS-005-031 | section-13 | measured | VERIFIED | "resources and events" title tone-on-tone, 2 lines, about 150 px (y 13491-13702, x 579-1341), then four glass folders (each about 360-400 px wide, tilted 5-12 degrees) with blurred previews and pill labels "articles and blogs", "books", "events and conferences", "people and community" | folders y 13720-14754
OBS-005-032 | section-13 | observed | VERIFIED | Folder materials: frosted translucent cyan with white rims, blurred colour previews (purple, green, blue, yellow) bleeding through; they are the most colourful objects in the middle of the page | glass folders
OBS-005-033 | transition-13-14 | measured | VERIFIED | Cloud bank at y 14780-14850 leads into about 1030 px of white with no content (to y 15840) | blank 1100
OBS-005-034 | transition-14-15 | measured | VERIFIED | White to night: scalloped cloud edge (y 15840-15880) with a cyan glow and then #0f3647 to #0b1f2a; the final field is midnight navy | edge y 15860-15900
OBS-005-035 | section-15 | measured | VERIFIED | "Any thoughts?" 2 lines, bold, about 130 px, colour #167a9a on #0b1f2a (3.45:1), left at x 603-1315 (y 16163-16429); a thin diagonal slash below | night headline
OBS-005-036 | section-15 | measured | VERIFIED | Two 14 px credit paragraphs (#5d9fc1, 5.79:1) at x 600-800 and 890-1095: "This project is very personal to me. I spent 2 months on this..." and "Huge thanks to Diana and Stu for all the resources and articles!..."; LinkedIn, X and globe icons at y 16620 | y 16520-16620
OBS-005-037 | section-15 | observed | VERIFIED | A pearly iridescent crescent moon (x 853-1229, about 375 px wide) overlaps the second paragraph and hides part of the text; glossy pink stars (30-130 px) and dark cloud masses frame the bottom edge | moon y 16490-16860
OBS-005-038 | section-15 | inferred | STRONG | The page has no button or form: the final ask is a headline and three small icons, so conversion is not the aim; the closing is atmospheric and personal | -
OBS-005-039 | global | measured | VERIFIED | Colour is nearly one hue: sky #31c0e3 across about 65 % of the page, white for cloud banks, navy for the finale; black is the only strong contrast; pink/lilac exists only in small 3D props | -
OBS-005-040 | global | measured | VERIFIED | Container: the text column is 760-766 px wide (576-1342) and left-aligned in a 1920 field (the left margin is 576, the right 578): a narrow reading width of about 40 percent of the viewport | 576-1342
OBS-005-041 | global | observed | VERIFIED | Floating gel cloud icons (about 75 px) are scattered at the margins in 7 places along the page (e.g. x 107, 920, 1085, 315) as quiet markers of progress | -
OBS-005-042 | global | measured | VERIFIED | Blank content tally: y 4450-7456 (3006), 8480-9840 (1360), 9840-10860 (1020), 14780-15880 (1100) = about 6490 px of 17036 (38 %) | 38 %
OBS-005-043 | global | inferred | STRONG | Rhythm: sky text chapters and white cloud banks alternate, with one statement per chapter; the sequence ends in night. Without the scroll states the page reads as long, empty stretches | -
OBS-005-044 | global | measured | VERIFIED | Type scale: 190 (hero), 150 (tone-on-tone titles), 130 (night headline), 100 (fixed context), 88 (statement), 64 (white statement), 36 (body), 22 (caption), 14 (card text and credits) | scale 190/150/130/100/88/64/36/22/14
OBS-005-045 | global | inferred | STRONG | Surfaces: gel clouds with inner highlight, glass folders with white rims, paper cards with pin dots, speech bubbles; radii 16-30 px, soft diffuse shadows; no borders except dashed rules | -

### Critical read

REF-005 is the page where the background is the design. A flat cyan (#31c0e3, no gradient) fills about 65 % of the length and is divided by glossy 3D cloud banks that wipe into a white field and, at the end, into a midnight sky with a pearly moon (OBS-005-020, -034, -037). The language is consistent: heavy lowercase geometric type, gel clouds, frosted glass folders, paper notes with pins, and speech bubbles with an avatar for annotation. The thesis ("the interface is becoming invisible") is acted out by the layout: Buttons and Sliders are embedded in the sentence (OBS-005-012) and the paragraph itself lights up word by word (OBS-005-009).

Its weaknesses are serious. Unread text is 1.41:1 against the sky and the tone-on-tone titles 1.38:1 (OBS-005-008, -026), so in a still, with reduced motion or with a slow reader, most copy is simply not there. The hero headline is partly covered by clouds and a bubble, there is no nav, no logo and no CTA, and across 17,000 px there is no progress or chapter index. The finale moon hides credit text (OBS-005-037). 38 % of the capture is empty (OBS-005-042), which is probably scroll-pinned content, but it means the timeline, two white chapter scenes and the last interlude are NOT CHECKED.

Removable: the cloud overlaps on the headline, the small floating cloud icons and the dashed rules. Essential: cyan sky, 3D clouds as dividers, the heavy lowercase type and the field inversions. Lesson: a single world with one recurring physical motif can structure a very long page, but readability states for the animated text must be designed, not left to the scroll position.

## REF-012 - Rayon ("Interior Design, All In One Place.")

Capture: 1920x12804, 13 tiles. Identity confirmed (Rayon wordmark in desktop collage, footer, copyright "2026 Rayon"). Content ends at y=12523; y 12523-12804 is blank white.

### Observation log

OBS-012-001 | nav | measured | VERIFIED | Floating pill nav 912x58 (x 504-1416, y 15-73), fill #efeee9 on page #f6f5f0 (contrast 1.06:1, almost invisible), radius about 16; left: black "R" mark (no wordmark), Product/Resources/Company with chevrons, Pricing; right: Download, Login, black "Try Rayon" pill 99x41 | pill 912x58
OBS-012-002 | nav | observed | VERIFIED | One black element in the nav (CTA) and the logo; everything else dark grey text 16 px; the nav yields to the hero rather than competing | -
OBS-012-003 | hero | measured | VERIFIED | Headline "Interior Design, All In One Place." 2 lines centred, Title Case, heavy tightly tracked neo-grotesque; cap height 62 px (y 160-222 and 245-307) => about 88 px; line pitch 85 px (0.97); widths 637 and 669 px | x 624-1293
OBS-012-004 | hero | measured | VERIFIED | Subline "Do it all, much faster, with AI" 24 px grey (#6b6b6b est.), 307 px wide, 47 px under the headline | y 350-369
OBS-012-005 | hero | measured | VERIFIED | Two buttons side by side with an 8 px gap: "Try Rayon for free" vermilion #fc3b0a 176x48 and "Book a demo" pale grey #edeee9 154x48; both about 10 px radius; centred as a pair (798-1122) | y 414-462
OBS-012-006 | hero | measured | VERIFIED | Vermilion #fc3e0c inset panel 1128 px wide (x 396-1524), y 526-1160 (634 tall), radius about 36; it is the largest block in the first screen and matches the primary button hue | panel 1128x634
OBS-012-007 | hero | observed | VERIFIED | Panel contents: flat vermilion, a tiny white tilted square at (991, 843) and a dark maroon pill tab switcher (Draw active in white, Visualize, Present, Specify) at the foot, 328x54 at y 964-1018 | switcher x 796-1124
OBS-012-008 | hero | inferred | STRONG | The panel is an unloaded video/animation: only a loader glyph remains. The above-the-fold payoff in this capture is colour and type alone | tile t01
OBS-012-009 | hero | observed | VERIFIED | Background is cream #f6f5f0 with 1-px graph-paper lines at 25 px pitch about 3 % darker; grid is visible only around the hero, ends at y 1422 where it hard-cuts to white | edge y 1422-1424
OBS-012-010 | transition-1-2 | measured | VERIFIED | Panel ends 1160, cream band ends 1424 (264 px of grid below the panel), then white and the trusted band begins only 30 px later (1454) | gaps 264, 30
OBS-012-011 | section-2 | measured | VERIFIED | Trusted band: rounded grey card (#edeee9, x 272-1648, y 1454-1714, 260 tall, radius about 28), left "Trusted by teams who design real spaces." in 36 px bold (2 lines), right three monochrome logos (The Engine, morning., Virgin) at 100-120 px wide | 1376x260
OBS-012-012 | section-2 | inferred | STRONG | Only three logos; the statement is larger than the logos, so proof is modest but the card is tonally quiet and fits the container | -
OBS-012-013 | section-3 | measured | VERIFIED | "Made by interior designers with Rayon." 2-line H2 about 48 px bold (x 708-1212), grey 20 px subline (2 lines), black pill "Explore all projects" 188x48 | H2 y 1873-1959, button y 2101-2149
OBS-012-014 | section-3 | observed | VERIFIED | Gallery strip y 2221-2504 (283 tall): five 396-400 px wide tiles with 12 px gaps (22 Mercer building photo, floor plan sheet, contents page, interior photo, furniture set), edge-to-edge and cut at both sides; real presentation pages rather than app UI | tiles y 2221-2504
OBS-012-015 | transition-3-4 | measured | VERIFIED | 443 px from the gallery foot (2504) to the toolbox H2 (2947) with the grid paper returning at y 2722; the biggest airy gap before the main features | gap 443
OBS-012-016 | section-4 | measured | VERIFIED | "A new and complete design toolbox" 2-line H2 about 46 px (x 721-1188); a row of 15 chips (48x48, #efeee9, radius about 12, line icons) spanning 440-1459 and fading to transparent at both ends; grey 24 px subline "Drawing, AI, 3D, documentation, and collaboration in one workflow." | chips y 3090-3139
OBS-012-017 | section-5 | measured | VERIFIED | Olive slab #4c5119, x 272-1648, y 3409-4049 (640 tall); left 820-px rounded 3D office plan render with a dark "Canvases" panel and cursor; right lime #dff23e rounded card 457 px with icon, "Move from plan to space." (40 px bold), 17 px paragraph, BETA pill, underlined "Learn more about 3D" | image radius about 60 on outer corners
OBS-012-018 | section-5 | observed | VERIFIED | Corner "selection handles": 12 px solid squares in olive/maroon at the 4 corners of the slab, offset outside the slab (x 260/1654, y 337/995) like a design-tool bounding box; brand-specific signature | squares at (266,343), (1654,343)
OBS-012-019 | transition-5-6 | measured | VERIFIED | 12 px white gap between slabs (4049 to 4061) so they read as stacked cards on the same canvas | gap 12
OBS-012-020 | section-6 | measured | VERIFIED | Vermilion slab #e74214 (y 4061-4700) mirrors the olive one: left maroon #4d0a13 rounded card (458 wide) with spark icon, "Bring your ideas to life with AI." in white and orange body text, right room photo with orange "Edit with AI" tag, dotted lasso ellipse and a white prompt bar "Add a person with a macbook" | image x 795-1615
OBS-012-021 | section-6 | inferred | STRONG | Orange body copy on maroon is low contrast (about 4.3:1 if the text is the slab orange #fc3e0c; text colour not sampled) and 17 px: the slab prefers palette purity over legibility | -
OBS-012-022 | transition-6-7 | measured | VERIFIED | Grid paper ends at y 4740 right after the AI slab; "More features" H2 starts at 4900 on plain white (160 px) | -
OBS-012-023 | section-7 | measured | VERIFIED | "More features" H2 about 50 px (x 802-1120) + grey 24 px subline (repeated verbatim from the toolbox subline); 2x3 card grid x 534-948 and 972-1386, 414x623 each, gutter 24 px vertical and horizontal, fill #efeee9, radius about 40 | rows start 5104, 5751, 6399
OBS-012-024 | section-7 | observed | VERIFIED | Card anatomy repeats six times: 48 px rounded icon square (maroon with orange glyph or olive with lime glyph alternating), bold 28 px title, 17 px paragraph (4-5 lines), underlined "Learn more ->", then a full-bleed image or UI crop at the card foot (bedroom mood board, section menu, floor-plan toolbar, asset library, interior render, multiplayer cursors Jeanne/Chris/Thomas) | image zone 275 px tall
OBS-012-025 | section-7 | inferred | STRONG | Icon colours alternate maroon/olive across the grid in a checkerboard; the images at the foot differ in scale and crop (photos vs dense UI), so the grid is consistent in structure and uneven in visual density | -
OBS-012-026 | section-7 | measured | VERIFIED | Black pill "Explore all features" 188x48 at y 7103-7151, 80 px under the grid, a repeat of the gallery button | -
OBS-012-027 | section-8 | measured | VERIFIED | Academy block: maroon #4d0a13 rounded rectangle x 272-1648, y 7301-8118 (817 tall, radius about 40); inside a framed video of a presenter at a desk (x 388-934) beside a vermilion tile with "Rayon Academy" (80 px bold maroon), body copy and "Start learning" button; cream frame around the pair, orange corner squares and two horizontal orange rules crossing the maroon | tile 1144x617
OBS-012-028 | section-8 | inferred | STRONG | The academy block is the page's only video-led human moment and the only place maroon becomes a full-width field; it is a mid-page palette reset | -
OBS-012-029 | section-9 | measured | VERIFIED | "Hear it from our users" 2-line H2 about 48 px centred at y 8607-8680 (x 827-1094) with "See customer stories" link below; around it seven portraits 135x187 (x 322-1603) scattered in a loose ring over about 1460 px, no quote text | portraits at (450,8278), (1414,8358), (322,8754), (686,9048), (1176,8938), (594,9378), (1468,9418)
OBS-012-030 | section-9 | inferred | STRONG | Quotes are missing from the capture (reveal-on-scroll or hover state) and the section reads as a face field. Even so, no names, roles or numbers are visible | -
OBS-012-031 | section-9 | observed | VERIFIED | Photos are warm, muted, natural-light portraits of architects/designers; they echo the cream/tan palette and avoid corporate headshot looks | -
OBS-012-032 | transition-9-10 | measured | VERIFIED | White to beige #e3d6b6 hard edge at y 9738; the band runs 1191 px to y 10929 | band 9738-10929
OBS-012-033 | section-10 | measured | VERIFIED | "Welcome to the Rayon Community" 2-line H2 about 48 px + black 20 px subline; three tall cards 412 px wide (x 317-728, 753-1166, 1190-1603): Student (brown linen texture with Discord and Rayon icons), User (colour photo of two people clapping, taller by 75 px), Creator (vermilion duotone portrait in a circle); white 40 px bold labels at the top of each | card tops 10224, 10149, 10224
OBS-012-034 | section-10 | inferred | STRONG | The raised centre card breaks the symmetry; the photo is the only saturated, candid colour image on the page (blue sweater, greens), so the community band is the emotional peak of the lower page | -
OBS-012-035 | section-11 | observed | VERIFIED | Desktop collage: a rounded light-grey tile with "Rayon V4" logo, colour badges (3D lime hexagon, 2D olive square, AI maroon circle), orange squares at corners, cut-out black marble table and oak chair overlapping the tile and spilling out of it; "Rayon for Desktop" H2 about 82 px bold | collage y 11050-11440; H2 y 11506-11575, x 634-1291
OBS-012-036 | section-11 | measured | VERIFIED | Two black pill buttons stacked: "Download for macOS" (240x50) and "Download for Windows" (254x49) with platform glyphs, 16 px gap, then "Prefer not to install? Open Rayon in the browser ->" as a text link; subline 24 px grey above | buttons y 11695-11811
OBS-012-037 | footer | measured | VERIFIED | Footer #050505, y 12033-12523 (490 tall): left tagline 36 px bold white "Interior Design, All in one place" + white and dark-grey buttons (150x41 and 121x41); five link columns at 750/920/1120/1290/1460 (Rayon, Resources, Company, Socials, Alternative to AutoCAD, SketchUp, Vectorworks, Revit, ArchiCAD, FloorPlanner, Planner 5D, Cedreo, Icovia), 16 px white, 24 px pitch; copyright and Terms/Privacy 13 px | container x 316-1555
OBS-012-038 | transition-12-13 | observed | VERIFIED | White tail y 12523-12804 (281 px) below the footer: capture artifact (page height exceeds content) | tail 281
OBS-012-039 | global | observed | VERIFIED | Background alternates by role: cream+grid for the hero and the toolbox/slab zone (canvas), white for proof/features/people/download, beige for community, black for footer. Grid paper appears in two places only (y 0-1424, 2722-4740) | -
OBS-012-040 | global | measured | VERIFIED | Closed palette sampled: vermilion #fc3e0c, maroon #4d0a13, olive #4c5119, lime #dff23e, cream #f6f5f0, grey #efeee9, beige #e3d6b6, black #050505; colour is spent in 5 large blocks, otherwise the page is white/grey | -
OBS-012-041 | global | measured | VERIFIED | Radius system: buttons 10, chips 12, nav pill 16, cards 28-40, slabs 36-60, pills 999; no shadows anywhere on cards | -
OBS-012-042 | global | measured | VERIFIED | Type scale: 88 (H1 and Desktop H2 about 82), 80 (Academy), 50 / 48 / 46 (H2s), 40 (slab titles), 36, 28 (card titles), 24 (sublines), 17 (body), 14-15 (links) | -
OBS-012-043 | global | inferred | STRONG | Section spacing is irregular (30, 159, 160, 200, 443, 150, 132 px) because blocks carry their own bleed (slabs, bands); vertical rhythm is set by colour edges rather than by a spacing scale | -

### Critical read

Rayon makes the page itself a drawing board. The cream hero carries a 25 px graph-paper grid, big slabs are framed by solid 12 px corner "handles" like a selection box (OBS-012-009, -018), and the colours are a closed set of vermilion, maroon, olive and acid lime. That palette discipline, plus a heavy, tightly tracked Title Case grotesque (cap 62 px, about 88 px type) is what makes it feel expensive and ownable; it is also the page most clearly designed as a system rather than as a sequence of templates. The two feature slabs mirror each other (OBS-012-017, -020), and the beige community band with a raised centre card (OBS-012-033, -034) gives the lower half a human, candid peak.

The weaknesses are mostly in what was not captured and in readability. The hero's largest element is a blank vermilion rectangle (OBS-012-008); if its demo fails the first screen is a block of colour with a loader. The portrait section spends about 1460 px on seven unlabeled faces and no visible quotes (OBS-012-029, -030). Feature cards are structurally identical and visually uneven, and orange-on-maroon body copy is hard to read (OBS-012-021). Footer content ends 281 px before the page does and has a long competitor-list column that serves SEO more than people.

Removable: chips row, one of the two black "Explore" buttons, the competitor column, 500 px of portrait whitespace. Essential: the grid-paper-plus-handles motif, the colour slabs, the heavy grotesque and the architectural photography. The lesson is that a page can be built from a handful of oversized, flat, rounded blocks if the palette is closed and the background carries the product metaphor.

## REF-006 - GO Club ("steps & water")

Capture: 1920x8838, 9 tiles. Identity corrected from the inventory's "steps & water" to the product name GO Club (monogram in nav, giant "GO Club" wordmark in footer, "Arkade Club Private Limited" copyright).

### Observation log

OBS-006-001 | nav | measured | VERIFIED | Transparent nav over the hero: "GO" monogram in a white-outlined pill (91x53 at x 291) left; Home, Feature, FAQ centred-right (x 924-1215); X, Instagram, Threads icons; "Download on the App Store" lockup at far right (to x 1628). No bar background, no CTA button, just a text lockup | band y 64-117, container 291-1628 (1337)
OBS-006-002 | nav | inferred | WEAK | Only the App Store lockup acts as nav CTA, so the primary action is delegated to Apple's brand rather than a branded button | -
OBS-006-003 | hero | observed | VERIFIED | Split hero: text column left (x 291-952), hand-held iPhone right (x 980-1560, y 190-850), tilted about 20 degrees, blue-lit UI with a giant bar chart; the phone is the largest and brightest shape and the first read | phone #2454ff glow region
OBS-006-004 | hero | measured | VERIFIED | Headline "steps & water" lowercase, very heavy rounded sans, light-weight "&"; x-height of "s" 50 px (y 404-454), glyph band 388-471 => about 100 px type; width 592 px; sits 90 px above the tagline | x 293-884
OBS-006-005 | hero | measured | VERIFIED | Tagline "two habits. one simple tracker" in a light weight about 46 px, 660 px wide, white; weight contrast with the heavy headline is the typographic hook | band y 497-538, x 292-951
OBS-006-006 | hero | observed | VERIFIED | Pre-headline label "Made for iPhone" with Apple glyph (about 24 px) sets the platform first | y 300-330
OBS-006-007 | hero | measured | VERIFIED | CTA "Download Now": pill about 258x70, gradient #2346e8 to #355cfb, 1 px light border, blue glow shadow; same hue as the background so it reads as a lit blob rather than a contrasting button | x 291-549, y 633-703
OBS-006-008 | hero | observed | VERIFIED | Below CTA: two large laurel awards (App Store Award 2025 Finalist in light blue, Editors' Choice in yellow with serif) at about 230x110 each, then a row of 9 small laurel badges (App of the Day, Accessibility, New & Noteworthy, Apps We Love, Updated for iOS 26, Updated for watchOS 26, Family Sharing, New Apps & Updates, Your Fitness Journey) | y 780-900 and 950-990, row width 1646
OBS-006-009 | hero | observed | VERIFIED | Hero background: navy #0c1640 at the corners rising to #2454ff behind the phone, violet #3e3c77 glow at bottom centre; reads as light spilling from the device | samples (100,100) #0d1857, (1800,700) #1940f7, (960,1000) #3e3c77
OBS-006-010 | hero | inferred | STRONG | Hero density is very high (nav + 3 text tiers + button + 2 laurels + 9 laurels + phone); the 9 micro-badges are about 13 px type and effectively decoration | -
OBS-006-011 | transition-1-3 | observed | VERIFIED | Hero fades through navy to a violet bloom and then to #0e0e0f; the press row starts about 110 px after the badge strip, so no hard edge | transition y 1010-1100
OBS-006-012 | section-3 | observed | VERIFIED | "AS SEEN ON" tracked uppercase label (with laurel marks) over a monochrome white press-logo row (Economic Times, Newsroom, Telegraph and three more) separated by hairlines | label y 1123, logos y 1160-1190, x 445-1475
OBS-006-013 | section-4 | measured | VERIFIED | "Watch those steps." bold serif "Watch" + sans "those steps."; "Reward those goals." in yellow #f2f82e; centred; cap/ascender band 1405-1471 (66 px) | x 706-1212
OBS-006-014 | section-4 | observed | VERIFIED | Apple Watch (Ultra-style) hero render, 900 px wide, viewed from a low angle with a 365-steps blue screen with orange flare and a yellow bar; cropped by the next block; faint concentric rings behind it | x 510-1410, y 1590-2150
OBS-006-015 | section-5 | measured | VERIFIED | Three centred paragraphs, about 22 px white on #0e0e0f, 37 px line pitch, width 1170 (375-1545); one phrase in yellow ("Apple App Store Award Finalist for 2025") | y 2210-2490
OBS-006-016 | transition-5-6 | measured | VERIFIED | Gap from last paragraph (2490) to the "Features" H2 (2723) is 233 px of near-black | gap 233
OBS-006-017 | section-6 | measured | VERIFIED | "Features" H2 centred, band 2723-2765 (42 px ascender height) => about 60 px bold; followed by a two-card carousel (592 px cards at x 350 and 978, y 2840-3404, radius about 36) showing phone water screen (18%) and watch (350 ml) on blue glow; arrows (52 px circles) at x 287 and 1633 | cards 592x564
OBS-006-018 | section-6 | observed | VERIFIED | Pagination: one long white dash + 5 dots, centred y 3479; only the first of 6 slides is visible | -
OBS-006-019 | section-7 | measured | VERIFIED | "What makes us stand out" H2 about 60 px, centred (612-1307), followed by four paragraphs at 22 px, 1165 px wide, pure white; text wall about 480 px tall with 37 px line pitch | y 3678-4203
OBS-006-020 | section-7 | inferred | STRONG | This block and section-5 are the same kind of text wall; copy repeats the visuals and slows scroll without a visual anchor | -
OBS-006-021 | section-8 | observed | VERIFIED | Testimonial scene resets to blue: text left (x 360-950), hand-held iPhone showing four widgets right (x 960-1600, y 4420-5160), blurred App Store icons floating at far left and far right as depth-of-field props | blue glow x 0-1920
OBS-006-022 | section-8 | observed | VERIFIED | Left stack: gold Editors' Choice laurel (serif), H2 "What Our Users Say" about 60 px bold, 3-line intro, 5 yellow stars (#f9fe10, 36 px), review title "They Cooked with This App!" + fire emoji, review body (4 lines), author "slavaslaa" in dim grey, 4 pagination dots | H2 y 4657-4712; stars y 4915-4950
OBS-006-023 | section-8 | inferred | STRONG | Only one review is visible and it is a single quote from a username; proof here is weaker than the claims (stats and awards) elsewhere | -
OBS-006-024 | transition-8-9 | observed | VERIFIED | The blue glow fades into black over about 200 px before the stats row; no hard edge | y 5270-5480
OBS-006-025 | section-9 | measured | VERIFIED | Four stats at x 365/720/1061/1440: numerals about 80 px bold white (cap 58 px, y 5484-5542), each with an icon + label 22 px beneath (countries, Categories, features, Out of 5) | gaps between stat columns about 350 px
OBS-006-026 | section-9 | measured | VERIFIED | Award card strip: rounded cards about 260x300 (y 5652-5952), radius about 28, gap 44, pitch 304; materials alternate: dark grey (Mobbin Top Rated), blue (App of the Day), B/W photo (Developer Spotlight), blue illustration (Apps We Love), cream (Designed for Accessibility), dark (WWDC keynote), orange cut off at left | cards bleed off both edges, row y 5652-5952
OBS-006-027 | section-9 | observed | VERIFIED | The strip is the most colourful and varied block after the hero; each card has a laurel + uppercase bold label + source mini-logo; it reads as a trophy shelf | -
OBS-006-028 | transition-9-10 | measured | VERIFIED | 228 px gap from card bottom (5952) to contact heading (6180); near-black | gap 228
OBS-006-029 | section-10 | measured | VERIFIED | Contact: "We'd love to hear from You" (28 px bold, left), 2 half-width fields, 1 full-width field, textarea 180 px tall, outlined inputs (#303030 border, about 4 px radius), "SUBMIT" pill #151515 200x50; at right a dark greyscale street map (x 983-1540) with a "Go Club" pin | fields y 6257-6617, form 378-909
OBS-006-030 | section-10 | inferred | STRONG | This is the lowest-energy zone of the page (greys on black, small type, placeholder text), and it sits between the proof section and the FAQ, interrupting the build to the final CTA | -
OBS-006-031 | section-11 | measured | VERIFIED | FAQ H2 "Frequently Asked Questions" about 56 px (band 6890-6947, 774 wide); six rows, first expanded, row pitch about 118 px, question text 30 px, answer 22 px, hairline #303030-ish dividers, chevrons at x 1516; list 377-1543 | rows y 7016-7749
OBS-006-032 | transition-11-12 | measured | VERIFIED | FAQ ends at y 7749; the blue footer band starts hard at y 7982 (233 px of black then a flat colour edge; the only hard section edge on the page) | edge y 7982
OBS-006-033 | footer | measured | VERIFIED | Footer band #2048f7 top to #2915b4 bottom: tagline "together, every step forward" with a fast-forward icon (about 40 px bold white), "Built for all, Made in India", copyright "Arkade Club Private Limited"; at right Terms of Use, Privacy Policy, social icons, App Store lockup | tagline y 8049-8129, x 281-561
OBS-006-034 | footer | measured | VERIFIED | Giant white "GO Club" wordmark: G height 231 px (y 8268-8499), spanning x 332-1587 (1255 px) => about 330 px type; overlaid on a flat-vector runner on a bridge road with city skyline in 3 blues + orange road lines; small line "DESIGNED BY HUMANS, NOT ALGORITHMS." tracked uppercase 22 px | footer art y 8160-8838
OBS-006-035 | footer | inferred | STRONG | The runner's foot overlaps the "C" and the wordmark is partly behind the figure, giving depth; the footer is the one place with a non-photographic illustration style | -
OBS-006-036 | global | observed | VERIFIED | Page rhythm: lit blue (hero) / dark text / lit blue watch / dark text walls / lit carousel / dark text / lit blue review / dark stats / dark form / dark FAQ / lit blue footer. Blue scenes are used for devices, black for words | -
OBS-006-037 | global | measured | VERIFIED | Colour: #0e0e0f body, ultramarine #2454ff / #1f2fff family for light, yellow #f2f82e as the single second colour, coral #ff5a3c only inside the app UI | samples
OBS-006-038 | global | measured | VERIFIED | Type scale: 330 (footer wordmark), 100 (hero), 80 (stat numerals), 60 (H2s), 46 (tagline), 30-36 (FAQ Q, review title), 22 (body), 13-18 (laurel micro-labels) | -
OBS-006-039 | global | observed | VERIFIED | Apple vocabulary everywhere: Apple glyph before labels, App Store lockups (nav, footer), App Store Award, Editors' Choice, WWDC card; trust is borrowed from Apple | -
OBS-006-040 | global | inferred | STRONG | Section spacing is large and uneven (177-233 px gaps between text and next section, 110 px in the hero), and body text at 22 px full white makes the middle of the page read as slow compared with the spectacle zones | gaps 233, 177, 216, 228, 190, 233
OBS-006-041 | global | inferred | WEAK | Carousels (Features, reviews, awards) imply interactive or auto-advancing content that a still cannot show | dots and arrows

### Critical read

GO Club is the loudest of the four pages. Its identity is a single emissive ultramarine, shown as light spilling from an iPhone and an Apple Watch onto a near-black page (OBS-006-009, -021, -037). The hero works because of its contrast: a 100 px ultra-bold lowercase "steps & water" next to a hair-light 46 px tagline, a hand-held phone at a steep tilt, and a glowing pill that disappears into the same hue. It feels expensive in the hero, the watch render and the footer: real rim-lit device art, depth-of-field blurs and a 330 px wordmark over a flat-vector runner (OBS-006-034, -035) is a far more ownable end than a typical footer.

It is also the most overloaded. The hero stacks three levels of Apple validation (two large laurels, nine micro-laurels, then a press row) before the page has explained anything (OBS-006-008, -010, -012), and the awards come back as a stats row and a six-card strip (OBS-006-026). The two white 22 px text walls (OBS-006-015, -019) repeat the visuals in prose and slow the middle of the page; the contact form and greyscale map (OBS-006-029, -030) are the weakest blocks and sit just before the FAQ and the final CTA. The final ask is only a small App Store lockup in the footer, not a big button. Typography mixes a rounded sans, a light geometric weight and a bold serif without a stated rule.

What survives removal: all the text walls, the contact form and most micro-badges. What is essential: the blue-on-black light, the hand-held devices (used twice, bookending the page) and the illustrated wordmark finale. A usable lesson: a single lit hue plus device renders carries a page; proof can be layered and repeated, but it needs restraint.

## REF-016 - Dockset ("Your Dock. Reimagined.")

Capture: 1920x7072, 7 tiles, white page. Tiles t02 and most of t03 are blank (artifact).

### Observation log

OBS-016-001 | nav | measured | VERIFIED | Transparent full-width bar, no border or fill; logo (octopus tile + "Dockset" semibold) at x=370, three text items centred (Product dark, Pricing and Resources grey with chevron), CTA pill at right edge x=1549. Nav spans 370-1550 (1180) while page container is 1080 | nav band y 24-63, CTA 135x40
OBS-016-002 | nav | observed | VERIFIED | Nav CTA is a quiet grey pill (#efefee) with Apple glyph, not the dark primary; it saves the black for the hero button so there is only one black block in the viewport | pill #efefee vs hero button #19181d
OBS-016-003 | hero | measured | VERIFIED | Headline "Your Dock. Reimagined." two lines, centred, high-contrast serif, tight tracking; cap height 57 px (D and R) => about 84 px font size; baseline pitch 81 px (line-height about 0.95) | cap=57, lh=81, width 435 (742-1177), #1a191f
OBS-016-004 | hero | measured | VERIFIED | Subline two lines centred, grotesque about 20 px, colour #4e4e50, max width 440 px (740-1180); gap headline bottom (549) to subline top (578) is 29 px | band y 578-624
OBS-016-005 | hero | measured | VERIFIED | Primary CTA: black #19181d, white label with Apple glyph, 148x47 px, radius about 10 px; sits 32 px below subline | x 886-1033, y 656-702
OBS-016-006 | hero | observed | VERIFIED | Under the CTA: price line "From $14.99 - One-time purchase" and underlined "14-day money-back guarantee" in 12-13 px grey; removes the cost objection at the first decision point | y 720-758
OBS-016-007 | hero | observed | VERIFIED | Nine product cards orbit the headline: Finder icon, Messages icon with red "3" badge, battery rings, music player, reminders, focus timer, weather, AAPL stock, folder "Projects", yellow sticky, calendar, revenue chart. All rotated roughly 3-12 degrees, soft diffuse shadows | floaters occupy x 415-1520, y 150-1033
OBS-016-008 | hero | inferred | STRONG | Floaters leave a clear rectangle around the text (about 740-1180 wide); no card overlaps copy, so the headline stays the first read. The scatter is asymmetric (more weight bottom-right) which keeps it from looking like a frame | text zone 740-1180 x 380-760
OBS-016-009 | hero | observed | VERIFIED | Scroll-down arrow in a 45 px light-grey circle centred below the CTA group | circle x 937-982, y 776-821
OBS-016-010 | hero | inferred | VERIFIED | Fold: hero is a full 1080 px section, last floater ends at y=1033; viewport shows the complete composition with no peek of the next section (nothing visible below) | last element y 1033
OBS-016-011 | hero | inferred | WEAK | Tilted, scattered cards suggest a floating or parallax animation on load/scroll; a still cannot prove it | -
OBS-016-012 | transition-1-3 | observed | VERIFIED | Capture artifact: from y 1033 to y 3016 the page is pure white (t02 entirely blank, t03 blank until y~3000). About 1980 px of nothing | gap 1983 px
OBS-016-013 | transition-1-3 | inferred | STRONG | The blank run implies a scroll-triggered, pinned or lazy section that did not render; any demo or screenshot there is NOT CHECKED | tiles t02, t03
OBS-016-014 | section-3 | measured | VERIFIED | "A little more your Mac." centred serif H2 about 40 px (band 3016-3063 including descender) followed by a 16 px grey line "Use Dockset with your macOS Dock..." | H2 x 756-1124 (368 wide)
OBS-016-015 | section-3 | observed | VERIFIED | Two centred columns: left "Add a Custom Dock." with two overlapped widgets (AAPL + weather) above a blue "Custom Dock" pill; right "Keep your familiar Dock." with grey "macOS Dock" pill and no illustration. Left is visually richer; the pair is asymmetric in weight | pills at y~3290, links at y~3455
OBS-016-016 | section-3 | observed | VERIFIED | Colour appears only as blue text links with arrows ("See the widgets" down arrow, "Explore saved layouts" diagonal arrow) | link y~3455
OBS-016-017 | section-4 | measured | VERIFIED | Eyebrow "For your Custom Dock" (12-13 px grey) above serif H2 "Lots of widgets. All included." (about 34 px); gap eyebrow to H2 about 25 px | eyebrow y 3563, H2 y 3600-3625
OBS-016-018 | section-4 | measured | VERIFIED | Widgets panel: rounded box #e3e3e4, 1040 px wide (440-1480), 420 px tall (y 3657-4077), radius about 28 px, containing 15 widgets in 3 rows with captions (Stock, Calendar, Reminders, Now Playing, Battery, Shortcut, Paddle, Watchlist, Alarm, Time Progress, Hydration, System Activity, AI Usage); some edge widgets are clipped by the panel edges (Stock at left, Now Playing at right) | panel #e3e3e4, row pitch 132 px
OBS-016-019 | section-4 | observed | VERIFIED | Density peak of the page: 15 mini UIs, mixed colours (green rings, orange chart, blue Hydration tile is the only saturated block). The catalogue density is itself the proof | hydration tile x 878-1070
OBS-016-020 | section-4 | observed | VERIFIED | Footnote line "I add new widgets regularly. Have an idea? Let me know or let me know on X." - first-person, underlined links; humanises | y 4111
OBS-016-021 | section-5 | measured | VERIFIED | Alternating block: left text column x 452-800 (eyebrow "Switching works with both Docks", serif two-line H2 about 30 px, two 16 px paragraphs, black link "Explore Dock switching"), right visual: shortcut pill "Work ^ option 1" over a mini dock bar 380 px wide with 6 app icons and a widget; carousel dash and chevron below | visual x 1050-1432, y 4280-4455
OBS-016-022 | section-5 | observed | VERIFIED | This is the only left-aligned heading block until the FAQ; it breaks the centred rhythm and lowers contrast (grey-on-white small illustration) so it reads as a quieter beat | text y 4215-4460
OBS-016-023 | section-6 | measured | VERIFIED | Feature grid: 3 columns of 344x200 px #efefef cards, 24 px gutter, container 420-1500, radius about 24 px; two rows at y 4704-4904 and 5062-5262 | row gap between card bottom (4904) and next card top (5062) is 158 px because title and 2-line description sit below each card
OBS-016-024 | section-6 | observed | VERIFIED | Each card: small illustration centred in grey (folders P/W/R, stacked docks with shortcut badges, "Dock position" settings card with toggle, Shortcut dock, AirDrop arrow, saved setups) occupying about 40 % of the card area; below: bold grotesque title about 20 px ("Keep the useful things close.") and grey 16 px description | title y 4936, desc y 4970-4992
OBS-016-025 | section-6 | observed | VERIFIED | Centred eyebrow "The little things, taken care of" with no H2 above the grid; the eyebrow is the only heading (12-13 px) so this section starts quietly | eyebrow y 4654
OBS-016-026 | section-7 | measured | VERIFIED | "What people are saying." serif H2 about 34 px, then 3 testimonial cards 351x172 px (#efefef, radius about 24), text 16 px, quote marks and @handle with diagonal arrow; no avatars, no logos, no numbers | cards y 5576-5747, x 420-1500
OBS-016-027 | section-7 | observed | VERIFIED | Quotes are short (6-17 words), one includes an emoji; proof is real but thin | handles @cwkdotone, @martin_myhello, @joelcipriano
OBS-016-028 | section-8 | measured | VERIFIED | FAQ: left column serif H2 "A few things to know." (x 420) with "Still have questions? Get in touch" underneath; right column 9 questions at 16 px semibold-ish with chevrons, hairline #efefef dividers, 53 px pitch, list x 823-1500 | rows y 5904-6368
OBS-016-029 | transition-8-9 | measured | VERIFIED | Last FAQ divider at y 6368; the CTA band starts at y 6513 (white to #e1dcd7), a 145 px gap; band is full-bleed 1920 wide and 411 px tall | band y 6513-6924
OBS-016-030 | section-9 | measured | VERIFIED | Final CTA: grain-textured gradient #e3ded8 (top-left) to #dcd7d9 (bottom-right); serif H2 "Make yourself at home." about 44 px (width 418, 751-1169); subline 17 px; black "Get Dockset for Mac" button 204x46; price line + guarantee link; huge darker octopus silhouette (#c2bfba region) bleeding off the right edge and bottom | only band on the page with colour
OBS-016-031 | footer | measured | VERIFIED | Minimal footer on white: octopus + "Dockset" left (448), 7 grey links right (Pricing, Manual, Changelog, Support, Terms, Privacy, Refunds), copyright "Vznaries AS - Made by benja" and "Payments by paddle" on second row; 148 px tall | footer y 6924-7072, links 13 px
OBS-016-032 | global | measured | VERIFIED | Section gaps are consistent at 145-150 px between feature grid, testimonials, FAQ and CTA; headings stack 27-52 px above their content | gaps 148, 153, 145
OBS-016-033 | global | observed | VERIFIED | Radii system: button about 10, cards about 24, panel about 28, pills fully rounded; no card borders, no card shadows (flat #efefef), shadows only on hero floaters | -
OBS-016-034 | global | observed | VERIFIED | Colour is spent in three places only: product widgets (hero, panel), a blue link accent, and the final band tint. Everything else is white, #efefef and near-black | -
OBS-016-035 | global | inferred | STRONG | Type system: serif display for H1/H2 (sentence case, full stops), neutral grotesque for everything else; H3 card titles semibold grotesque; about 5 distinct sizes in body range | scale 84/40/34/30/20/16/13
OBS-016-036 | global | inferred | STRONG | Page is short for a product (7072 px) and every section after the hero is uniform in weight; no second dramatic moment until the final band | peaks: hero (y0), panel (y3657), CTA (y6513)

### Critical read

Dockset sells a utility by letting the utility's own output do the talking. The hero is a textbook centred stack whose novelty is the ring of nine tilted widget cards: no device frame, no gradient, just a big serif headline (cap 57 px, about 84 px type) on white with the product's mini-UIs around it. It is memorable because the scatter is asymmetric and the cards carry real data (stock chart, now-playing, Finder icon), so you understand the product category in one glance. It feels expensive for restraint: an achromatic page, a single black button colour, a 1080 container, one 24 px gutter and one card geometry reused across the features and testimonial grids, and sentence-case headlines that end in full stops.

Below the hero the page is calm but also flat. The widget panel (OBS-016-018) is the density peak and the best argument; after it, the feature grid and testimonial grid are the same grey rectangles at the same size, so attention is held by headings, not by visual change. The switching section (left text, right illustration) is the only real asymmetry before the FAQ. The three grey-card illustrations are small and generic; the testimonials are thin. What saves the ending is the tinted, grain-textured band with the giant octopus silhouette, the only colour moment on the page and the page's emotional sign-off.

What could go: the scroll-arrow circle, one of the two testimonial rows if there were more, and the "A little more your Mac." block (merge with widgets). What is essential: floating widgets around the headline, the serif/grotesque pairing and the warm close. A caveat: about 1980 px of the capture are blank (OBS-016-012), so a hidden pinned scene may carry content this analysis cannot see.

## Batch cross-reference (REF-005, REF-012, REF-006, REF-016)

### Numbers side by side (1920 viewport)

| | REF-005 conversation design | REF-012 Rayon | REF-006 GO Club | REF-016 Dockset |
|---|---|---|---|---|
| Page height | 17036 | 12804 (content 12523) | 8838 | 7072 |
| Dominant colour | cyan #31c0e3 | cream #f6f5f0 + vermilion #fc3e0c | near-black #0e0e0f + ultramarine #2454ff | white + product colour |
| Hero headline size | about 190 px lowercase, heavy | about 88 px (cap 62), heavy | about 100 px lowercase, heavy | about 84 px (cap 57), serif |
| Display class | geometric sans | neo-grotesque | rounded sans | transitional serif |
| Body container | 760 px column | 1376 / 852 | 1170 | 1080 |
| Card radius | about 20-30 | 28-40 | 28-36 | 24-28 |
| Card shadow | soft | none | none | none (floaters soft) |
| Section gap | 200-400 (+ blanks) | irregular 30-443 | 177-233 | 145-150 |
| Nav | none | floating pill | transparent | transparent bar |
| Primary CTA | none | vermilion + black pills | glowing blue pill, App Store lockup | black pill |
| Blank in capture | 38 % | hero panel + portraits | none | 28 % (1980 px) |
| Proof density | none | medium (3 logos, 7 faces, 12 project tiles) | very high | low (3 quotes) |

### Shared patterns

1. One dominant hue carries the identity and everything else is neutral: cyan (OBS-005-039), vermilion on cream (OBS-012-040), ultramarine on black (OBS-006-037), achromatic chrome with colour only inside product widgets (OBS-016-034).
2. The subject is shown, not described: product UI cards ringed round the headline (OBS-016-007), lit device renders (OBS-006-003, -014), product crops and architectural photography (OBS-012-017, -024), 3D props (OBS-005-031, -037).
3. Heavy, tightly tracked display type with sentence or lowercase casing: OBS-005-003, OBS-012-003, OBS-006-004; the exception is the serif in OBS-016-003, which uses full stops for the same calm authority.
4. Big rounded rectangles as the single container shape: OBS-016-023, OBS-012-023/-041, OBS-006-026, OBS-005-027. Shadows are rare or absent on cards: OBS-012-041, OBS-016-033.
5. Background field flips mark chapters: sky/white/night (OBS-005-020, -034), black/blue lit scenes (OBS-006-036), cream grid / white / slabs / beige / black (OBS-012-039), white then a single tinted band (OBS-016-029).
6. An ownable sign-off: octopus band (OBS-016-030), 330 px wordmark over a runner illustration (OBS-006-034), night moon (OBS-005-037). REF-012's plain black footer (OBS-012-037) is the counter-example.
7. Unrendered scroll or video states are common in all four live captures: OBS-016-012, OBS-012-008, OBS-012-030, OBS-005-042, OBS-006-041 (carousels).
8. Edge-bleeding strips imply continuation: OBS-012-014, OBS-006-026, OBS-005-017.

### Contrasts and outliers

- Density: REF-006's hero stacks about 17 distinct elements (OBS-006-010) while REF-016's hero is 1 headline, 1 button and 9 loose cards (OBS-016-008); REF-005 is nearly empty everywhere (OBS-005-042).
- Proof: REF-006 stacks Apple laurels, press, stats and award cards (OBS-006-008, -012, -025, -026); REF-016 uses three plain quotes (OBS-016-027); REF-005 uses none.
- Conversion: REF-005 has no CTA at all (OBS-005-038), REF-012 has about 13 CTA labels, REF-016 repeats one black button, REF-006 relies on Apple's App Store lockup (OBS-006-002).
- Outlier REF-005: a narrative microsite (no product, no nav, 760 px column). Outlier REF-012: the page-as-canvas device (grid paper plus corner handles, OBS-012-009, -018). Outlier REF-006: borrowed trust from Apple (OBS-006-039).
- All four are "good, not perfect": REF-005 fails legibility (1.41:1 dim text, OBS-005-008), REF-006 overloads and has a weak final CTA (OBS-006-010, -029/-030), REF-012's hero panel is empty (OBS-012-008), REF-016's mid-page is flat grey cards (OBS-016-036).

### Candidate principles

P1. Spend colour in a few large flat fields from a closed palette of 1-5 hues and keep everything else neutral. Support: OBS-012-040, OBS-016-034, OBS-006-037, OBS-005-039. Label: universal.

P2. Make the product's own output the hero imagery (rotated mini-UI cards, lit device renders, real deliverables) instead of an illustration of it. Support: OBS-016-007, OBS-006-003, OBS-012-014, OBS-012-017. Label: contextual (works when the product has a visible output).

P3. Let the background carry the brand metaphor (graph paper with selection handles, sky with cloud banks) so the whole page behaves like the product world. Support: OBS-012-009, OBS-012-018, OBS-005-002, OBS-005-020. Label: brand-specific for the motif; universal for the idea of a single spatial metaphor.

P4. Mark chapters by flipping the field colour (sky, white, night; black, lit blue; white, colour slab), not by inventing new section templates. Support: OBS-005-022, OBS-005-034, OBS-006-036, OBS-012-039, OBS-016-029. Label: universal.

P5. Fix one container width, one radius family and one gutter and reuse them on every grid. Support: OBS-016-023, OBS-016-032, OBS-016-033, OBS-012-023, OBS-012-041. Label: universal.

P6. Use heavy, tightly tracked display type with sentence or lowercase casing and full stops; a hero cap height of 57-62 px (84-88 px type) holds a two-line headline in a 1920 viewport, and 100-190 px is used when the type is the image. Support: OBS-016-003, OBS-012-003, OBS-006-004, OBS-005-003. Label: contextual (type-led pages), universal for the tight tracking.

P7. End on an ownable sign-off (mascot band, oversized wordmark over art, a night finale) rather than a plain link grid. Support: OBS-016-030, OBS-006-034, OBS-005-037; counter-example OBS-012-037. Label: universal.

P8. Put proof where the decision is made (price, guarantee and laurels beside the first CTA) and scale it to what you have: three honest quotes are enough, a laurel wall is not. Support: OBS-016-006, OBS-006-008, OBS-006-010, OBS-016-027. Label: universal.

P9. Mirror consecutive feature slabs (media left / card right, then card left / media right) with a thin gap to get rhythm from one template. Support: OBS-012-017, OBS-012-019, OBS-012-020. Label: contextual.

P10. Design the still state: any scroll-driven text, pinned scene or video needs a legible fallback (reduced motion, no-JS, failed load, screenshot). Support: OBS-005-009, OBS-005-042, OBS-016-012, OBS-012-008, OBS-012-030. Label: universal.

P11. Keep text contrast at or above about 4.5:1 even in decorative or dim states; tone-on-tone titles and unread-text states at 1.4:1 fail. Support: OBS-005-008, OBS-005-026, OBS-012-001, OBS-012-021. Label: universal.

P12. Break a run of centred sections with one asymmetric block (left text/right visual, or a right-weighted chapter title) every 3-4 sections. Support: OBS-016-021, OBS-016-028, OBS-005-015, OBS-006-021. Label: universal.

P13. Bleed a strip of tiles off both viewport edges to signal more content and add a horizontal beat to a vertical page. Support: OBS-012-014, OBS-006-026, OBS-005-017. Label: contextual.

P14. Echo the primary-action colour in the hero visual so the button reads as part of the scene (vermilion button on a vermilion panel; blue pill in a blue scene) and reserve black for secondary or nav. Support: OBS-012-005, OBS-012-006, OBS-006-007, OBS-016-002. Label: contextual.

P15. Embed small UI elements inside the copy (chips, toggles, pills) when the topic is the interface itself. Support: OBS-005-012, OBS-005-013. Label: brand-specific.
