# A2 batch: REF-004 Cap, REF-014 Tripsy, REF-003 Vovy, REF-008 Cluely

Evidence words follow research/schema/reference-record.md. All px are CSS px at 1920 viewport (STRONG) measured with PIL on the original file. Motion is never VERIFIED from a still.

---

## REF-004 Cap (17 tiles, 1920 x 16851)

### Observation log

OBS-004-001 | nav | measured | VERIFIED | Full-width bar on #fbfbfb, hero card starts at y=76 so nav zone is 76 px; logo (blue ring in white square + 'Cap') left, 8 text links (Product and Help carry dropdown chevrons) | nav h=76, link text ~16 px
OBS-004-002 | nav | measured | VERIFIED | Right cluster: GitHub star count (25.8k), Login, outlined Sign Up (94x43) and solid #181818 Download (109x41, radius ~10) | btn h=41-43
OBS-004-003 | nav | observed | STRONG | Nav shows on tile 1 only; no repeat on later tiles so not sticky in this capture | none
OBS-004-004 | hero | measured | VERIFIED | Hero is an inset rounded card x 32-1888 (1856 w), y 76-1595 (1519 h), radius ~28-32; sky gradient #92addb at top to #e6ebf1 at bottom with painted clouds and warm diagonal light shaft | card 1856x1519
OBS-004-005 | hero | observed | VERIFIED | Dark announcement pill 'New Introducing Cap Infra Read the post' at y 132-168, 312 wide, centred | h=36
OBS-004-006 | hero | observed | STRONG | Segmented pill 'Instant / Studio / Screenshot Mode' (756-1164 x 205-245) above headline with blue 'Click me' bubble and cursor glyph: invites interaction before reading | pill h=40
OBS-004-007 | hero | measured | VERIFIED | Headline 2 lines, cap height of 'T' = 43 px (y 309-351) => about 62 px font; line 1 sans spans 508-1412 (904 px); lines are 63 px apart | cap=43, lh=63, w=904
OBS-004-008 | hero | observed | VERIFIED | Second headline line 'for everyone.' is a serif italic, same size, black; the only italic on the page | none
OBS-004-009 | hero | measured | STRONG | Subhead is serif, 3 lines, centred, ~20 px, line pitch ~28.5, width 720-1200 (480 px), grey | size~20, lh 28.5
OBS-004-010 | hero | measured | VERIFIED | Primary CTA 'Download free for Linux' 254x52 (x 713-967, y 588-640), pale-blue gradient #eff6fc to #cee1f4, blue border, OS icon (detects platform); secondary 'See how Cap works' white with hairline border | h=52, w=254
OBS-004-011 | hero | observed | VERIFIED | Below CTAs two micro-lines: 'Switching from Loom? Import your library' and 'Also available on' with Apple/Windows/Chrome icons | text ~14 px
OBS-004-012 | hero | observed | VERIFIED | At y=1080 the fold cuts the laptop mock at mid-screen; the recorder popup (y 970-1260) straddles the fold | fold inside product
OBS-004-013 | hero | measured | VERIFIED | Laptop mockup 400-1520 wide (1120), y 780-1513; screen shows a painterly San Francisco wallpaper with a cable car and the Cap recorder popup | 1120x733
OBS-004-014 | transition-1-2 | measured | VERIFIED | Hero card bottom y=1595 then 128 px of #f1f5f8 before first pill chip at y~1723; no divider, background steps from #e6ebf1 to #f1f5f8 | gap=128
OBS-004-015 | section-2 | measured | VERIFIED | Opener pattern: pill chip (icon + label, ~44 high, white fill, accent icon) > H2 ~48 px (line pitch 54, width ~455-480) > 3-line serif sub with accent-coloured bold phrases | h2 lh=54
OBS-004-016 | section-2 | measured | VERIFIED | Panel 400-1520 (1120 wide), y 2044-2692, radius ~32, tint #e4ebfb at top fading to #fbfbfb, big soft shadow; contains browser mock over Brooklyn-bridge painting, floating Live share card, webcam circle | 1120x648
OBS-004-017 | section-2 | observed | STRONG | Floating segmented tab pill 'Record / Stop and paste / Watch' straddles the panel bottom edge; selected tab has tinted fill | pill h~48
OBS-004-018 | section-2 | measured | VERIFIED | Feature list below hairline: 3 columns at x 400, 787, 1173 (pitch 387), 32 px tinted icon chips (radius ~8), bold lead-in + grey 16 px body, 6 cells in 2 rows | pitch 387, row pitch 138
OBS-004-019 | transition-2-3 | measured | VERIFIED | After the feature grid ends (~y3115) the next pill sits at y~3370: 255 px of empty space | gap~255
OBS-004-020 | section-3 | observed | VERIFIED | Studio Mode repeats the module in purple (#9469da icon, #ede5fb panel tint, purple serif emphasis); 5-tab pill (Zoom, Camera, Captions, Blur, Background); 9 features in 3x3 | 3x3 grid
OBS-004-021 | section-4 | measured | VERIFIED | White banner card 430-1490 (1060 w), radius ~24: 'Try it on your next recording' left, Download free right; narrower than the 1120 column | w=1060
OBS-004-022 | section-5 | observed | VERIFIED | Screenshot Mode is the only left-text/right-visual section: text at x 400-850, mint panel 912-1520; four hairline-separated rows with green chips; left aligned heading unlike all others | text col 450
OBS-004-023 | section-6 | measured | VERIFIED | Cap AI panel is a double gradient: outer #fbefdb, inner card gradient #fae2bf to #f7c2b1; right 'Summary' pane is empty with 'Writing' dot | 2 nested radii
OBS-004-024 | section-7 | observed | VERIFIED | Storage panel has dotted-grid texture on light blue (#e2f0f9); diagram: file card, dashed connector, Cap Cloud card with mono share URL; storage tabs (Cap Cloud, S3, Google Drive, Self hosted) | dot grid
OBS-004-025 | section-7 | measured | VERIFIED | Trust row is 4-up (x 400, 690, 980, 1270, pitch 290) with open source, SOC 2/ISO 27001, HIPAA, no lock-in | pitch 290
OBS-004-026 | section-8 | observed | VERIFIED | OS cards: 3 equal white cards (~366x267, radius ~24) then asymmetric row of 2 (462 and 648 wide); detected OS card has black button and 'Your device' tag; other buttons grey | 3+2 bento
OBS-004-027 | section-8 | observed | VERIFIED | Developer card contains mono CLI lines on #eeeff3 block (3 commands) | mono ~13 px
OBS-004-028 | section-9 | observed | STRONG | Agents panel is a 1120x485 empty mint-to-white gradient with shadow; content did not render | blank 485 px
OBS-004-029 | section-10 | measured | VERIFIED | Testimonials: 9 white cards in 3 masonry columns (359-749, 764-1155, 1170-1560; ~390 w, gutter ~15), serif quote text ~16 px, 36 px avatars with name and handle; no logos | col w=390
OBS-004-030 | section-11 | measured | VERIFIED | Pricing: 3 white cards 369-755, 766-1153, 1164-1551 (386 w) in a 1180 box, radius ~24-28; price numerals ~44 px; Pro card flagged only by 'Best value' chip and blue gradient button (h~48); Monthly/Annual toggle default Monthly | card 386x~545
OBS-004-031 | section-12 | measured | VERIFIED | FAQ is two-column: 3-line heading at x 410 (~48 px, line pitch 48), right list 830-1510 with 10 rows, pitch 81, circular plus chips | row pitch 81
OBS-004-032 | section-13 | observed | VERIFIED | Loom banner: white card 400-1520, heading left, Import from Loom button and coupon chip 'MIGRATE20' (black mono chip) right | card h~270
OBS-004-033 | section-14 | measured | VERIFIED | Final CTA H2 cap height 57 px (R, y 15615-15671) => ~80 px font, 2 lines, pitch 75, width 592-1334 (742 px): larger than hero H1 (62 px) | cap=57, lh=75
OBS-004-034 | transition-14-15 | measured | VERIFIED | Container with #f1f5f8 ends y~16085 with rounded bottom corners, 15 px of #fbfbfb, then footer #efefef full-bleed from y=16100 | footer bg #efefef
OBS-004-035 | footer | observed | VERIFIED | Footer: logo + blurb + 3 social circles left, 5 link columns (x 516, 765, 1013, 1262, 1511), SOC2/HIPAA/ISO seal circles, legal links right; giant faint blue arch (ring) watermark behind; empty #efefef ~270 px after copyright | footer 1536 wide
OBS-004-036 | global | measured | VERIFIED | Spacing between sections 120-275 px, majority ~255 px; section pitch about 1000-1500 px each | gaps 120-275
OBS-004-037 | global | observed | VERIFIED | Same 'Ledgerly invoice' mock appears in 5 panels (instant, studio, screenshot, AI, storage) with different painted backdrops | 5 reuses
OBS-004-038 | global | observed | STRONG | Three type registers: tight light sans for headings, book serif for sub-copy/testimonials/card descriptions, mono for code | 3 registers
OBS-004-039 | global | measured | VERIFIED | No dark section; page is #fbfbfb outer, #f1f5f8 container; only black fills are nav Download, Linux button and coupon chip | 0 dark sections
OBS-004-040 | global | observed | STRONG | Fixed 56 px black chat bubble at (1872, 1032) appears once; floating over hero/laptop edge | 56 px

### Critical read

Cap is a calm, light, editorial product page. The hero is a single rounded sky card with the headline centred on clouds and a laptop rising out of the bottom; the fold cuts the laptop, so the product is the promise. After that the page becomes a catalogue. One module is repeated seven times: pill chip, 48 px H2, serif sub with a coloured emphasis phrase, a pastel-tinted panel with a floating tab pill, a caption, and a feature grid. Each mode owns a hue (blue, purple, green, orange, sky, mint), which is the page's only colour system. Expensive feel comes from restraint (no dark band, no gimmick), from the warm painted wallpapers behind a reused fake invoice app, and from the serif body type against a tight sans.

It is also long and repetitive. From y=1700 to y=11300 the grammar never changes except for the Screenshot split and the OS cards, and the feature cells are small grey text under 32 px icon chips. The pale-blue primary CTA is weaker than the black nav button; the Pro pricing card is barely emphasised; the Agents panel is empty in capture. Density peaks in the Studio 3x3 grid, pricing lists and the FAQ; air is spent in the hero and the 250 px gaps. Attention is held by changing hue and by the tab pills that imply interaction; the final CTA is set larger (80 px) than the hero (62 px), a nice inversion. Removable: Try-it banner, half the feature cells, repeated compliance seals. Essential: sky card, serif italic accent, per-mode hue.

---

## REF-014 Tripsy (14 tiles, 1920 x 13635)

### Observation log

OBS-014-001 | nav | measured | VERIFIED | Floating white pill nav x 498-1421 (923 wide), y 32-86 (54 high), fully rounded, soft shadow; page margin above it is white | w=923, h=54
OBS-014-002 | nav | observed | VERIFIED | Logo (orange suitcase icon + lowercase bold 'tripsy') left; 4 centred grey links (Pricing, AI Agents, Blog, Support); black pill 'Get the app' with circled download icon right (145x32) | 4 links
OBS-014-003 | nav | observed | STRONG | Nav does not repeat on later tiles: not sticky in capture | none
OBS-014-004 | hero | measured | VERIFIED | H1 two lines, cap height 39 px (F, y 272-310), line pitch 54 => about 54 px bold, near-solid leading, first line width 600 (658-1257), centred; black | cap=39, lh=54, w=600
OBS-014-005 | hero | observed | STRONG | H1 and all body text render in a system-fallback wide bold sans (DejaVu/Verdana-like): intended webfont not loaded in capture | fallback font
OBS-014-006 | hero | measured | STRONG | Sub is 4 centred lines, ~20 px, line pitch 26, grey (~#4a4a4a), width ~590 | size 20, lh 26
OBS-014-007 | hero | observed | VERIFIED | Trust trio directly under sub (y 465-535): Editors' Choice laurel badge, App of the Year 2024 Finalist with App Store icon, five orange stars + '15.000+ 4,7 star reviews 1.5M+ Downloads' | 3 badges
OBS-014-008 | hero | observed | VERIFIED | No CTA button in the hero body; only the 32 px nav pill carries the action | 0 hero CTAs
OBS-014-009 | hero | measured | VERIFIED | Product composite y 600-1300: centre iPhone (360 wide, Paris photo) with 5 floating UI cards (flight LHR-CDG 295 wide, itinerary left, expenses right 207 wide, ride card, documents) | phone 360x700
OBS-014-010 | hero | observed | VERIFIED | Fold at y=1080 slices the phone mid-screen and cuts left itinerary and right documents cards; product continues to y~1290 | fold in product
OBS-014-011 | transition-1-2 | measured | VERIFIED | Hero art ends ~y1290, awards heading starts y1414: 124 px of pure white, no divider | gap~124
OBS-014-012 | section-2 | measured | VERIFIED | 'Made for travelers. Recognized by Apple and the press.' 3-line H2 centred, same size as H1 (line pitch 54) | H2 lh=54
OBS-014-013 | section-2 | measured | VERIFIED | Two award cards 460-948 and 972-1460 (488 w, 192 high, y 1604-1796), radius ~28, fills #f9f4f0 (warm) and #f9f9f9; Apple glyph / MacStories logo, orange small label, bold quote | gutter 24
OBS-014-014 | section-2 | observed | VERIFIED | Monochrome press logo row (9to5Mac, BGR, Canaltech, techradar, The Verge, MacStories) evenly spaced across 494-1420; orange text link beneath | 6 logos
OBS-014-015 | section-3 | observed | VERIFIED | 'You book it. Tripsy builds it.' one-line H2 (~840 wide), 4-line sub, phone on lilac/blue/pink radial glow with seven pastel icon discs (croissant, plane, bed, tree/bench, fork, pin, cocktail) floating at varied sizes (60-78 px) | 7 discs
OBS-014-016 | section-4 | observed | VERIFIED | Five overlapping pastel discs (blue plane, purple bed, orange fork, pink pin, yellow bag; 86 px each) lead 'All trip activities in one place'; below, three phones (map-radius, list, route), centre one larger and raised | 5 discs, 3 phones
OBS-014-017 | section-5 | measured | VERIFIED | Left-aligned H2 at x=500 'Stay ahead of every flight change'; panel 460-1460 x 4483-5048 (1000x565) fill #f4f4f4, radius ~28; contains two notification cards, 4-item check list, angled phone, globe cropped on the right | panel 1000x565
OBS-014-018 | section-6 | measured | VERIFIED | Heading pair 'Plan Smarter' (orange, cap 39) over 'Sync with Your Calendar' (black); both the same size, line pitch 64; centred | pitch 64
OBS-014-019 | section-6 | observed | VERIFIED | iPad month-calendar screenshot x 495-1425, y 5427-5940, fades to white at the bottom edge (no frame, no shadow) | 930 wide
OBS-014-020 | section-7 | observed | VERIFIED | Left-aligned heading again (x=500) 'Share Your Trip / Set Permissions for Each Guest' (orange then black); two 488-wide #f9f9f9 cards with orange icon, bold ~30 px title, ~20 px grey paragraph; wide #f9f4f0 card (1000x445) with memoji row and star | 2 cards + 1 wide
OBS-014-021 | transition-7-8 | measured | VERIFIED | Cream favourite-guests card ends y~7220; 'Organize Expenses' H2 starts y~7345: 120 px | gap=120
OBS-014-022 | section-8 | observed | VERIFIED | Two tilted phones (about 15 degrees) on a vertical gradient from white to #f5f5f5 (y 7420-8340) ending in a hard cut back to white at y~8340-8360 | seam y8340
OBS-014-023 | section-9 | observed | VERIFIED | 'Everything you need / Stored in one place' with a glassy translucent blue folder (380 wide) and ghost grey mail/photo/doc/link icons at low opacity around it | folder 380x290
OBS-014-024 | section-10 | observed | VERIFIED | 'Tripsy Book / A beautiful look back at your travels' (about 1100 px wide second line); three phones, left white list, centre and right deep indigo stats screens: the only saturated colour block on the page | 3 phones
OBS-014-025 | section-11 | measured | VERIFIED | Text-only 'Looking for a TripCase or TripIt alternative?' 3-line H2 plus 5-line paragraph on a white-to-#f5f5f5 gradient (y 10500-11100); no image | pure text
OBS-014-026 | section-12 | measured | VERIFIED | Reviews H2 wraps as 'From casual travelers to / frequent / flyers, people love Tripsy.' (orphan line, awkward break) | 3 lines
OBS-014-027 | section-12 | measured | VERIFIED | 9 review cards in 3 masonry columns (460-780, 800-1120, 1140-1460; ~320 w, gutter 20) radius ~28; orange 5-star row, grey 'App Store' or 'Email' chip, bold title, ~16 px body, handle + date | card w=320
OBS-014-028 | transition-12-13 | measured | VERIFIED | Review wall fades to #f5f5f5 then abruptly to black at y=12658: the only dark flip on the page | black from y12658
OBS-014-029 | section-13 | measured | VERIFIED | Final CTA on #000: H2 'Your next trip starts here' (white bold, 766 px wide, size similar to H1), grey sub, 159x47 dark-grey (#3e3e3e) 'Get the app' pill | button 159x47
OBS-014-030 | footer | observed | VERIFIED | Black footer with 4 link columns at x 470, 720, 970, 1220 (pitch 250), orange 'PRO' tag, integrations list (MCP, Claude, Cursor, Codex, ChatGPT, Grok Bot, Gemini, Raycast), 'Import your trips' group, hairline then copyright + two social icons | 4 cols
OBS-014-031 | global | measured | VERIFIED | One main column 460-1460 (1000 wide) for cards, panels and reviews; headings centred except sections 5 and 7 (left at x=500) | container 1000
OBS-014-032 | global | measured | VERIFIED | Gaps between modules 115-200 px; repeated module is heading (1-2 lines) + 3-4 line grey paragraph + 500-700 px image | gaps 115-200
OBS-014-033 | global | observed | VERIFIED | Accent: orange #eb601f for first-line headings, stars, links; everything else black/greys; colour otherwise only inside product art | accent #eb601f
OBS-014-034 | global | measured | VERIFIED | Type scale is flat: H1 and every H2 share cap 39 / size ~54; body ~20; card title ~30; labels ~14; no larger display size anywhere | single heading size
OBS-014-035 | global | observed | STRONG | Phones are used in six different poses (straight, tilted, triptych, angled with globe, glow orbit, hero cluster): variety comes from image composition, not layout | 6 poses

### Critical read

Tripsy's page is carried entirely by its product renders. The hero stacks a bold two-line headline, a trio of Apple-and-rating proof badges, and a central iPhone ringed by floating UI cards; the fold slices through the phone so the eye keeps going. What dominates is the black headline, then the badge row, then the phone. Each later section repeats one recipe (orange feature name over black benefit, grey paragraph, big device image), with variety coming from how the phones are posed: glow-and-orbit discs, a triptych, an angled phone with a globe, a tilted pair, a glass folder. The orange first line is the page's single colour device and an easily copied tactic; the pastel category discs are the second.

It is a weaker page than its assets. This capture shows a system-fallback typeface, so display type looks unstyled and wide; do not read this as intent. Even so, structure problems exist: H1 and every H2 are the same size (cap 39), the hero has no body CTA, the final CTA is a dark-grey button on black, gradients end in hard seams, and the review heading orphans the word 'frequent'. Density peaks at the 9-card review wall and inside the UI screenshots; whitespace is spent around each device (115-200 px). Memorable: awards under the H1, the phone cluster, the orange accent. Removable: the competitor-alternative text block, half the reviews, the fade seams. Essential: device-led imagery, two-tone headings, proof near the top. A good example of how far product renders alone can carry a page, and how a flat type scale and a missing hero CTA hold it back.

---

## REF-003 Vovy (8 tiles, 1920 x 7699)

### Observation log

OBS-003-001 | nav | measured | VERIFIED | Floating white pill nav docked at the top (x 512-1407, y 0-52, ~860 wide) with outward-curving top corners (tab shape), soft grey shadow and a thin blue gradient line along its bottom edge | w=860, h=52
OBS-003-002 | nav | observed | VERIFIED | Pixel-font sky-blue 'vovy.ai' wordmark with mascot head left; 3 grey links (How it works, Pricing, FAQ) centred; blue 3D 'Email me the Mac link' button right (~170x34) | 3 links
OBS-003-003 | hero | measured | VERIFIED | H1 'You talk.' cap height 72 px (Y, y 140-212) => about 100 px, ultra-bold, tight tracking; line 2 'Vovy builds.' spans 655-1265 (610 px) with a mascot image between the words; line pitch ~100 | cap=72, lh~100
OBS-003-004 | hero | measured | VERIFIED | 'Vovy' fills from cyan (#b6e3fa) to blue (#76bdf6) and 'builds.' deepens to ~#1b86e0: text gradient left to right across the line; 'You talk.' is near-black | gradient text
OBS-003-005 | hero | observed | VERIFIED | Sub in two lines: grey 'Vovy is a computer use agent that works like a technical co-founder.' then black 'Say what you want and watch it build in any app on your computer.' ~21 px, width ~645 | 2 sentences, grey then black
OBS-003-006 | hero | measured | VERIFIED | Primary CTA 'Email me the Mac link' 262x51 (737-999, 440-491), solid #1793e3 with 4 px hard bottom edge #0c64a8 (3D pressable look); secondary 'See how it works' white with pale-blue bottom edge; 'Vovy for Windows' link beneath in grey small | h=51
OBS-003-007 | hero | observed | VERIFIED | macOS desktop demo 1200 wide (360-1560, y 567-1347): sunset Golden Gate wallpaper, menu bar, Dock, browser window with a Lovable-style PawPals booking build, prompt pill 'Build me a booking app for my dog walkers' (spoken-voice caption) | frame 1200x780
OBS-003-008 | hero | observed | VERIFIED | A black rectangle sits over the top of the prompt bubble at (885-1035, 567-595): redacted or unrendered element | artifact
OBS-003-009 | hero | observed | STRONG | At y=1080 the fold lands inside the demo's product UI (PawPals card, calendar widget), so the 'result' is partly visible with the mascot cursor next to the chat input | fold in demo
OBS-003-010 | hero | observed | VERIFIED | Scenario tabs 'Building / Work / School / Everyday' pill under the demo (y 1376-1439, ~380 wide) with soft shadow; first tab selected | 4 tabs
OBS-003-011 | transition-1-2 | measured | VERIFIED | Tabs end y~1439, mascot of section 2 at y 1582: 143 px of white, no divider | gap=143
OBS-003-012 | section-2 | measured | VERIFIED | Grad-cap mascot (120x133) above H2 'Every app. One Vovy.' (cap 43 => ~60 px fallback bold, 2 lines, orphaned 'Vovy.' on line 2) | cap=43, lh=60
OBS-003-013 | section-2 | observed | VERIFIED | App cloud: 2 rows of ~12 app tiles (80 px rounded white tiles with hairline) clipped at x~450 and ~1450, central blue Vovy app icon (134 px) with large blue radial glow; 'View Example Tasks' blue 3D button (248x55) below | 24 tiles
OBS-003-014 | transition-2-3 | measured | VERIFIED | CTA ends y~2266; next H2 'Works on your whole computer.' starts y~2455: 189 px | gap=189
OBS-003-015 | section-3 | measured | VERIFIED | H2 2 lines (~60 px fallback bold, black, 'computer.' orphaned), sub 2 lines grey ~20 px | H2 lh 48-60
OBS-003-016 | section-3 | measured | VERIFIED | 3x2 card grid, cards at x 384-756, 773-1146, 1163-1535 (373 w), 331 high, rows y 2669-3000 and 3017-3350, gutter 16-17, fill #f6f7fb, radius ~12, no border | card 373x331
OBS-003-017 | section-3 | observed | VERIFIED | Each card repeats the same 80 px mascot (headset, laptop) then bold title, 2-line grey description and 2-4 tiny app icons at the bottom | 6 identical mascots
OBS-003-018 | section-4 | measured | VERIFIED | Work Mode: laptop mock (374-967 wide) left y 3540-3910; right text col from x=1038: H3 'Work Mode' (~36 px) with keycap chips fn + control, sub, grey bold quote 'Put my app live' (~36 px) and 'Also try' line | col split ~47/53
OBS-003-019 | section-4 | observed | VERIFIED | Explain Mode mirrors it: text left at x=384 ('What is this error?' quote), laptop right (1030-1544) showing a table with a red error bar and a 'Micro lesson' tooltip | mirrored
OBS-003-020 | transition-4-5 | measured | VERIFIED | Laptop ends y~4365; pricing mascot at 4560 (195 px) | gap=195
OBS-003-021 | section-5 | measured | VERIFIED | 'Simple pricing.' 1 line (~60 px), sub '7-day free trial with 100 credits', Monthly/Yearly pill toggle (790-1130 wide, 52 high) with 'SAVE UP TO 33%' chip | toggle 340x52
OBS-003-022 | section-5 | measured | VERIFIED | Two pricing cards 576-948 and 972-1344 (372 w, ~430 high), radius ~28: Pro white with hairline (price ~50 px bold), Max inverted blue gradient #73b8e9 to #3b8dd3 with 'Most popular' chip and large blue glow shadow; buttons: blue 3D (Pro) and white 3D (Max) | card 372x430
OBS-003-023 | section-6 | observed | VERIFIED | FAQ: H2 2 lines, sub, 4-tab category pill (Getting started, What it does, Privacy & safety, Plans & pricing), then 4 bordered rows 768 wide (576-1344), 58 high, pitch 70, radius ~12 with chevrons | rows 768x58
OBS-003-024 | transition-6-7 | measured | VERIFIED | Last FAQ row ends y~6178; final heading at ~6370: 192 px | gap=192
OBS-003-025 | section-7 | measured | VERIFIED | Final H2 'Hold fn + Control. Say what you want.' two lines (~60 px), sub 'Try it free for 7 days.', 'EMAIL ME THE MAC LINK' uppercase blue 3D button (324x60) with small platform note ~13 px | button 324x60
OBS-003-026 | transition-7-8 | measured | VERIFIED | Page background fades white to #277ecd between y~6690 and ~7000 (~310 px smooth vertical gradient) into a solid blue footer: only saturated area on the page | fade 310
OBS-003-027 | footer | observed | VERIFIED | Footer: white pixel logo + copyright + team@vovy.ai + 'BOOK A FOUNDER CALL' 3D button + 6 social icons left; 5 link columns (Product, Explore, Resources, Account, Legal; x 728-1522, pitch ~198); links at ~70% white | 5 columns
OBS-003-028 | footer | measured | VERIFIED | Giant mascot head + pixel 'vovy.ai' wordmark spans x 425-1495 (1070 wide), y 7490-7699 with white-to-transparent top fade; its descender is cut flush by the page bottom | wordmark 1070 wide
OBS-003-029 | global | measured | VERIFIED | Gaps between sections are nearly constant at ~190 px (143-195) | gaps 143-195
OBS-003-030 | global | observed | STRONG | Font mismatch: nav, hero H1, sub and buttons use a refined grotesque; every heading, card, pricing and FAQ text from y~1750 down is a wide system-fallback bold sans (web font not loaded below the hero in this capture) | fallback below y~1100
OBS-003-031 | global | observed | VERIFIED | Single hue (sky blue) for buttons, gradients, mascot, footer; no secondary accent except a small orange date chip in the demo UI | one hue
OBS-003-032 | global | observed | VERIFIED | 3D hard-edge bottom border on every button (nav, hero, app cloud, pricing, final CTA, footer founder call) | 7 buttons
OBS-003-033 | global | observed | VERIFIED | Mascot appears in 3 poses (headset+laptop inline, grad cap above headings, head-only icon) and about 12 times | 12 uses

### Critical read

Vovy is a hero page with a long, plain tail. The headline is the loudest element on the page: roughly 100 px ultra-bold, tight, black 'You talk.' over a cyan-to-blue 'Vovy [mascot] builds.', a face dropped into the sentence. Eye path: black line, blue line plus mascot, chunky blue button, then a large macOS desktop demo with a spoken prompt and a built app, and the fold lands inside that demo. The hard-edged 3D buttons are the page's most distinctive tactile detail and are repeated seven times.

After the hero the page loses energy. Spacing settles at an even 190 px, headings drop to a ~60 px fallback bold sans, six capability cards repeat the same mascot with no new information, and the two mode showcases use small laptops whose UI is unreadable. Colour appears only in buttons and, at the very end, in the footer, where the page fades from white into saturated blue and a cropped pixel wordmark closes the page: a good ending with a strong brand stamp. Density peaks in the app-icon cloud and the card grid; whitespace is spent between all sections evenly, which flattens rhythm. Memorable: the inline mascot, the 3D buttons, the footer fade and pixel wordmark. Removable: duplicate mascots in cards, FAQ category tabs, one of the two mascots in pricing and app cloud. Essential: tight hero headline, mascot, single hue. Weak: typography below the hero and the thin middle.

---

## REF-008 Cluely (7 tiles, 1920 x 6946)

### Observation log

OBS-008-001 | nav | measured | VERIFIED | Transparent nav over the sky: circular glyph + 'Cluely' wordmark (white, x 396-479, y 23-44) and 3 white links (Undetectability, Mobile, Blog) at x 550-780; no visible nav CTA; logo sits 44 px inside the 352 content edge | 3 links
OBS-008-002 | hero | measured | VERIFIED | Sky gradient: #236dcc at top, #7ac0ea mid, fading to white at the left/right edges by y~600; centre top #297fd6; painted snowy mountain silhouettes behind the demo at both sides and a bright sun glow at x~1420, y~490 | #236dcc to #fff
OBS-008-003 | hero | measured | STRONG | H1 two lines '#1 Undetectable / AI for Meetings', white light serif, centred, cap height 56 px => about 80 px, line pitch 73, line 1 width 481 (719-1200) | cap=56, lh=73
OBS-008-004 | hero | observed | VERIFIED | The serif H1 is the only serif on the page; contrast white on #236dcc is high | 1 serif use
OBS-008-005 | hero | measured | VERIFIED | Sub 2 centred lines in white grotesque ~20 px (pitch 26), width ~546: 'Cluely takes perfect meeting notes and gives real-time answers, all while completely undetectable' | size 20, lh 26
OBS-008-006 | hero | measured | VERIFIED | Single CTA 'Get for Mac' 147x43 (886-1033, 408-451), glossy blue #1f77e0 with Apple glyph, bevel highlight and blue glow, radius ~8 | h=43
OBS-008-007 | hero | measured | VERIFIED | macOS demo window 1152 wide (384-1536), y 524-1201: orange/blue Sonoma-like wallpaper, menu bar strip, dark call window (571-1341) with two video tiles (~360x358) and a bottom bar (Unmute, Start Video, red End), Dock under it | frame 1152x677
OBS-008-008 | hero | observed | VERIFIED | Cluely overlay: dark translucent glass panel (700-1220 x 618-852) with a blue 'What should I say?' chip, a quoted answer, 4 action chips (Assist, What should I say?, Follow-up questions, Recap) and an input with Smart and send button; a black pill 'Hide' + stop sits above at 876-1044 | overlay 520x234
OBS-008-009 | hero | observed | VERIFIED | Fold at y=1080 lands inside the demo window just above the call bar; Dock and halo are below the fold | fold in demo
OBS-008-010 | hero | observed | VERIFIED | Demo has a two-colour halo shadow (blue glow left, orange glow right) extending ~60 px below the frame to y~1260 | halo 60 px
OBS-008-011 | transition-1-2 | measured | VERIFIED | Window ends y~1201, next H2 starts y~1470: 269 px of white | gap=269
OBS-008-012 | section-2 | measured | VERIFIED | H2 'How Cluely helps during a meeting' left-aligned at x=357, single line 863 wide, cap height 40 => about 54 px; text is a gradient from #030305 (left) to slate #2c2b31+ (right) | cap=40
OBS-008-013 | section-2 | measured | VERIFIED | Two cards 352-946 and 974-1567 (594 wide), y 1572-2157 (585 high), radius ~32: left saturated blue #4e78f0 to #3d69e5 with white text; right frosted lavender-white glass with hairline | card 594x585
OBS-008-014 | section-2 | observed | VERIFIED | Card headings have an inline pill highlight on one word ('listens' with a waveform icon in a frosted pill; 'assists' with a sparkle in a white pill); left card also shows '00:00 Recording', dotted waveform and a blurred dark UI at the bottom | 2 inline pills
OBS-008-015 | section-2 | observed | VERIFIED | Right card shows the dark overlay mock (512 wide) with 'Viewed screen' text and the 4 action chips: reuse of the hero overlay | overlay reused
OBS-008-016 | transition-2-3 | measured | VERIFIED | Cards end y~2157, 'Instant meeting notes' starts y~2429: 272 px | gap=272
OBS-008-017 | section-3 | measured | VERIFIED | H2 centred ~50 px with the same black-to-slate gradient, grey 18 px sub 'The easiest way to get beautiful, shareable meeting notes.'; panel 896 wide (512-1408), y 2582-3124, lavender #b6c0db to #d5dbeb with radial light, radius ~28 | panel 896x542
OBS-008-018 | section-3 | observed | VERIFIED | Notes screenshot inside the panel is ~670 px wide with 9-11 px text: legible only as a texture at page scale | 10 px UI text
OBS-008-019 | transition-3-4 | measured | VERIFIED | Panel ends y~3124, next H2 at y~3395: 271 px | gap=271
OBS-008-020 | section-4 | measured | VERIFIED | 'Undetectable in every way' H2 (~50 px) + sub 'Suite of features to use Cluely without a trace.'; three lavender cards 352-736, 768-1152, 1184-1568 (384 wide), y 3556-3922 (366 high), gutter 32, radius ~28, each with a white inner UI card | card 384x366
OBS-008-021 | section-4 | observed | VERIFIED | Card 1 participants list with 'No bots detected' badge and 4 avatars; card 2 split 'Visible to you' / 'Invisible to others' with a green frame and drag handle over code; card 3 macOS wallpaper with chat plus keyboard keys (command + arrows) | 3 different visuals
OBS-008-022 | section-4 | observed | VERIFIED | Captions are bold lead-in + grey sentence, ~20 px, 3 lines: 'Doesn't join meetings.', 'Invisible to screen share.', 'Follows your eyes.' | 3 captions
OBS-008-023 | section-4 | observed | VERIFIED | Small uppercase tracked label 'COMPATIBLE WITH EVERY TOOL' (~13 px, grey) then a row of 5 app names with tiny icons (Zoom, Slack, Webex, Microsoft Teams, Google Meet), 18 px dark | 5 names
OBS-008-024 | transition-4-5 | measured | VERIFIED | Logo row ends y~4200, stats block at y~4516: 316 px | gap=316
OBS-008-025 | section-5 | measured | VERIFIED | Split: lavender card 463x593 (384-847, 4516-5109) with a white transcript sheet; right col from x=920: H2 'Real-time transcription' (~50 px) and 3 stat rows (numerals 12+, 300ms, 95% ~50 px light, label ~36 px, grey 18 px desc) separated by hairlines | rows pitch 173
OBS-008-026 | transition-5-6 | measured | VERIFIED | Stats end y~5109, FAQ first row at y~5494: about 385 px: the largest gap on the page | gap~385
OBS-008-027 | section-6 | measured | VERIFIED | FAQ: 6 rows, no heading, 1216 wide hairlines (352-1568), pitch 69, question text ~24 px near-black, chevrons at x 1553 | row pitch 69
OBS-008-028 | transition-6-7 | measured | VERIFIED | White background fades to #d5dbeb between y~5960 and ~6200 (about 240 px) and stays lavender to the end of the page | fade 240
OBS-008-029 | section-7 | measured | VERIFIED | Final CTA left-aligned at x=352: line 1 near-black ~28 px 'Meeting AI that helps during the call, not after.', line 2 slate-blue gradient 'Try Cluely on your next meeting today.'; button 211x57 (351-562) glossy blue #4884e6 with glow | text 28 px
OBS-008-030 | section-7 | observed | VERIFIED | Two frosted-glass keycaps (command about 120 px, return about 120 px) tilted 15-20 degrees at x 1140-1480, y 6190-6470 with blue glow: the only 3D objects on the page | 2 keys
OBS-008-031 | footer | measured | VERIFIED | Hairline y=6576, then logo left (352) and 4 columns at x 834, 1005, 1158, 1387 (Product, Resources with blue 'New' tag, Compare with Cluely vs Otter/Granola, Support); 'All systems operational' pill with green dot; hairline, copyright, 4 social icons | 4 cols
OBS-008-032 | global | measured | VERIFIED | Content column 352-1568 (1216) reused by headings, cards, FAQ, footer; hero demo narrower (1152) and notes panel narrower (896) | container 1216
OBS-008-033 | global | measured | VERIFIED | Gaps between sections 269-385 px (mostly ~270): largest of the batch | gaps 269-385
OBS-008-034 | global | observed | VERIFIED | One CTA label ('Get for Mac') used twice; no secondary CTA, no pricing section, no testimonials | 2 CTAs, same label
OBS-008-035 | global | observed | VERIFIED | Radii are large and consistent (28-32 px) on every panel; lavender gradient fills with radial highlight | radius 28-32
OBS-008-036 | global | observed | STRONG | Saturation budget: hero sky + demo wallpaper + blue card + CTA buttons; everything else is desaturated lavender-grey | 3 saturated zones
OBS-008-037 | global | observed | STRONG | The serif is used once; all later headings are a tight grotesque with a gradient fill, so the hero's editorial tone is not repeated | 1 serif use

### Critical read

Cluely opens with the most atmospheric hero of the batch: a deep-blue painted sky with mountain silhouettes and a sun glow, a light white serif headline and a macOS demo window with a blue-and-orange halo that ties the product to the sky. The fold lands inside the demo, on a believable video call with a dark overlay answering 'What should I say?'. What dominates is the headline against saturated blue; the eye then drops to the glowing button and into the demo.

After y~1260 the page switches to a quiet, slow, desaturated system: very large gaps (270-385 px), black-to-slate gradient H2s, lavender-grey panels with 28-32 px radii, and one saturated blue card as a focal break. Content is sparse and well edited: two states of use, notes, three undetectability proofs, three stats, a FAQ. The final CTA fades the page into lavender and ends on two frosted glass keycaps, which is a clever way to close on the product gesture. Weak points: the serif never returns, there is only one CTA label and no CTA in the nav, panel screenshots contain 10 px text, there are no testimonials, the FAQ has no heading, and the sky energy does not come back after the hero, leaving a long beige-grey middle. Removable: the tool-name row, one of the three cards. Essential: sky + serif H1, halo demo, lavender panels, keycaps. Expensive feel comes from slow pacing and consistent radii, not from detail density.

---

## Batch cross-reference

### Shared patterns

- All four heroes are a centred text stack over a large product visual, and in every case y=1080 slices through the visual, so the product starts above the fold and continues below it (OBS-004-012, OBS-014-010, OBS-003-009, OBS-008-009).
- Single centred content column of 1000-1216 px with only walls (testimonials, footer) or demos allowed to differ: Cap 1120 (OBS-004-036), Tripsy 1000 (OBS-014-031), Vovy 1152 (OBS-003-016), Cluely 1216 (OBS-008-032).
- Section grammar repeats with little variation: heading + short sub + one big image/panel. Cap runs it 7 times (OBS-004-015, 004-036), Tripsy 9 times (OBS-014-032), Vovy and Cluely 3-4 times (OBS-003-029, OBS-008-033).
- Large radii (24-32 px) on every panel: Cap OBS-004-016, Tripsy OBS-014-013/027, Vovy OBS-003-022, Cluely OBS-008-035.
- Three of four use soft-skeuomorphic gradient or bevel buttons in a cool blue (Cap OBS-004-010, Vovy OBS-003-006, Cluely OBS-008-006); only Tripsy uses a flat black pill (OBS-014-002).
- Light page with an end-of-page change of background: black band (OBS-014-028), saturated-blue fade (OBS-003-026), lavender fade (OBS-008-028), rounded container + grey footer (OBS-004-034).
- Product UI is staged on a backdrop rather than shown bare: painterly wallpapers (OBS-004-037), phone renders with floating cards (OBS-014-009), macOS desktop wallpapers (OBS-003-007, OBS-008-007).
- FAQ appears on 3 of 4 pages (OBS-004-031, OBS-003-023, OBS-008-027); pricing on 2 of 4 (OBS-004-030, OBS-003-022).

### Contrasts

| Axis | Cap | Tripsy | Vovy | Cluely |
|---|---|---|---|---|
| Page height | 16851 (very long) | 13635 | 7699 | 6946 (shortest) |
| Section gaps | 120-275 | 115-200 | ~190 constant | 269-385 |
| H1 size est. | 62 px | 54 px (equals H2s) | 100 px | 80 px |
| Final CTA headline | 80 px (bigger than H1) | ~54 px (same) | ~60 px (smaller) | 28 px (much smaller) |
| Colour strategy | pastel hue per mode | one orange accent + product art | one blue hue | saturated hero, lavender rest |
| Proof | testimonials late (OBS-004-029) | awards under H1 (OBS-014-007) | example prompts only (OBS-003-018) | stats (OBS-008-025) |
| Type | tight sans + serif body + mono | fallback bold sans | fine hero, fallback below | one serif H1 + grotesque |
| Hero CTA | 2 buttons | none in body (OBS-014-008) | 2 buttons | 1 button |

### Outliers

- Tripsy has no CTA in the hero body (OBS-014-008) and a flat heading scale (OBS-014-034); Cluely has no CTA in the nav and no pricing or testimonials (OBS-008-034).
- Cap is an order of magnitude longer and text-heavier; it uses a rounded inset container and a serif body copy (OBS-004-004, OBS-004-038) that none of the others do.
- Vovy is the only page with a mascot (OBS-003-033) and a hard-edge 3D button language (OBS-003-032).
- Capture artifacts bias typography: Tripsy and Vovy show system-fallback fonts (OBS-014-005, OBS-003-030), so only Cap and Cluely type is trustworthy as intent. Cap's Agents panel is blank (OBS-004-028).

### Candidate principles

1. **Let the fold cut through the product, not under it.** Start the hero visual so about 40-50% is above y=1080 and the rest invites the scroll. Supported by OBS-004-012, OBS-014-010, OBS-003-009, OBS-008-009. Label: universal.
2. **Hold one content column of 1000-1216 px and widen only for walls or demos.** OBS-004-036, OBS-014-031, OBS-003-016, OBS-008-032. Label: universal.
3. **Keep a repeating section grammar, but break it at least once or twice.** Cap breaks with a split (OBS-004-022) and a banner (OBS-004-021); Tripsy with left-aligned headings and card blocks (OBS-014-017, OBS-014-020); Vovy with a mirrored split (OBS-003-018/019); Cluely with a stats split (OBS-008-025). Without breaks the page fatigues (Cap OBS-004-036, Tripsy OBS-014-032). Label: universal.
4. **Assign colour by section when the product has several modes; use one hue when it has one idea.** Cap: one pastel per mode (OBS-004-015, OBS-004-020); Vovy/Cluely: single blue discipline (OBS-003-031, OBS-008-036). Label: contextual.
5. **Put third-party proof where the product has some (awards, ratings) directly under the H1; otherwise delay proof to after the features.** OBS-014-007, OBS-014-013 vs OBS-004-029 and OBS-008-025. Label: contextual.
6. **Keep the H1 clearly the largest text unless the final CTA is deliberately larger.** Vovy 100 px and Cluely 80 px dominate (OBS-003-003, OBS-008-003); Tripsy's flat scale weakens the page (OBS-014-034); Cap's 80 px close is a deliberate inversion (OBS-004-033). Label: universal.
7. **Always put a primary CTA in the hero body.** Present in Cap, Vovy, Cluely (OBS-004-010, OBS-003-006, OBS-008-006); its absence is Tripsy's biggest structural gap (OBS-014-008). Label: universal.
8. **For cool-blue light pages, a gradient or bevelled primary button with a visible edge reads as the tactile call to action; keep its contrast higher than any neighbour.** OBS-004-010, OBS-003-006, OBS-008-006; Cap's pale button is weaker than its nav's black one (OBS-004-002). Label: contextual.
9. **If a serif is used, carry it deliberately.** Cap uses italic accent + serif body throughout (OBS-004-008, OBS-004-038); Cluely uses it once and loses it (OBS-008-004, OBS-008-037). Label: universal.
10. **Make the page ending different from the body: a background shift, a fade, or a dark band.** OBS-014-028, OBS-003-026, OBS-008-028, OBS-004-034. Label: universal.
11. **Use segmented tab pills under demo panels to imply interactivity, but only if the tabs really swap content.** OBS-004-017, OBS-003-010, OBS-008-021 (drag handle). Label: contextual.
12. **Set vertical gaps by content density: 190-275 px on 1920 reads calm and premium for sparse sections, 270-385 slows to luxury (Cluely), 115-200 suits image-heavy pages.** OBS-003-029, OBS-004-036, OBS-008-033, OBS-014-032. Label: contextual.
13. **Specify and verify the font stack and loading behaviour; a fallback stack that renders wide and heavy damages the whole design.** OBS-014-005, OBS-003-030. Label: universal (process).
14. **Use one signature object per page for memory, and make it brand-specific.** Inline mascot (OBS-003-003), pastel icon orbit (OBS-014-015), serif italic line 2 (OBS-004-008), glass keycaps (OBS-008-030). Label: brand-specific.

### Notes for the synthesis pass

- 'Soft-skeuomorphic cool-blue buttons' and 'pastel panels with floating tab pill' are the two most transferable UI patterns here.
- Do not use Tripsy or Vovy below-hero typography as evidence of design intent.
- Inventory identities all confirmed: REF-003 Vovy, REF-004 Cap, REF-008 Cluely, REF-014 Tripsy (no corrections).
