# A1 batch: REF-011 Appdeck, REF-018 dusk bot, REF-002 WorkOS Atlas, REF-007 Artec

Method: overview sheet first, every tile read in order, PIL measurements on the original full-page files (1920 px wide, px = CSS px at DPR 1, STRONG). Crops are in `research/crops/REF-XXX/` (7-10 per reference). Fonts are never named: UNKNOWN. Motion is inferred only. Inventory identities confirmed for all four; no corrections.

OBS format: `OBS-<ref#>-<nnn> | region | kind | confidence | statement | numbers`

---

## REF-011 Appdeck (1920 x 19185, 19 tiles)

Capture warning: 8,908 px (46 %) of the page is blank in the capture (y2926-6520, 7740-11792, 12378-13640). Tiles 4, 5, 6, 9, 10, 11 and most of 13 are white. This is a scroll-track for pinned/sticky sections, not designed whitespace. Everything after is read as "first state" content.

```
OBS-011-001 | nav | measured | VERIFIED | Minimal nav: 32 px glossy black rounded-square mark + "Appdeck" at x432; 5 centred links (How it works, Modules, Brain, Pricing, FAQ); right "Sign in" text + black pill "Connect my app ->" (x1326-1492, ~38 px high, soft shadow). Nav width 1060 (432-1492), narrower than the 1180 content | nav_h~88, items=5
OBS-011-002 | hero | measured | VERIFIED | ~210 px of air between nav and headline cap-top (y299). H1 is 2 lines, centred, cap 68 px => ~96 px font, baseline pitch 92 (lh ~0.96), widest line 578 px | cap=68, pitch=92, w=578
OBS-011-003 | hero | measured | VERIFIED | Two-tone headline: "Your apps," #000, "run by agents." #7a838a (cool slate grey). Colour change, not size, separates claim from payoff | #000 / #7a838a
OBS-011-004 | hero | measured | VERIFIED | Sub is 3 lines ~20 px #303437, width 658-1261 (603), pitch 29-30 | w=603
OBS-011-005 | hero | observed | VERIFIED | Primary CTA is an input: white pill field 690-1232 (542 wide) with search icon, placeholder "Your app's name", inner black button "Connect my app ->" (~48 px). A black tooltip "Type your app's name" with a small cursor arrow hangs under it. Micro-line "7 days free. Mobile, web or desktop." #828483 14 px | field_w=542, btn_h~48
OBS-011-006 | hero | measured | VERIFIED | Product visual: dashboard window x377-1542, y784-1598 in perspective (left edge dragged up), ~35-55 px bezel made of a blurred pixel-mosaic landscape photo (blue sky top, green/yellow/red field bottom), r ~40; large soft shadow (blur ~80, y-offset ~40) | w=1165, h~814
OBS-011-007 | hero | observed | STRONG | The dashboard is sharp in its top half and progressively blurred below, with a horizontal seam at y~1080: a scroll-linked blur/tilt transform captured across two tiles | seam y~1080
OBS-011-008 | hero | observed | VERIFIED | Dashboard content is specific: "$5,377 last 30 days", MRR $5.9K, churn 5.0 %, "What to improve" list with "$298/mo upside". Text 9-12 px, illegible at page scale but credible | type 9-12 px
OBS-011-009 | hero | inferred | WEAK | A small cursor labelled "Agent" inside the dashboard (x~1005,y~1030) and the cursor on the input suggest an auto-playing cursor demo; cannot be verified from a still
OBS-011-010 | hero | measured | VERIFIED | Fold y1080 cuts the dashboard at ~28 % of its height. All text and the CTA are above the fold; art is below. Page background is pure #ffffff | fold=1080
OBS-011-011 | section-2 | measured | VERIFIED | "Plugs into the tools you already use" 14 px grey, then 9 greyscale logos (Supabase, Superwall, GitHub, Vercel, Resend, OpenAI, Gemini, Postgres...) ~18 px, fading at both ends (clipped "og", "Postgre") at y1716-1763 | logos=9
OBS-011-012 | section-3 | measured | VERIFIED | H2 "Add your app in minutes. / Watch it grow for months." centred, two-tone as hero, A cap 42 => ~58 px, pitch 60 (lh ~1.03); ~130 px below the logo strip | cap=42, pitch=60
OBS-011-013 | section-3 | measured | VERIFIED | Stepper: left 4-step vertical list (step 1 black circle, steps 2-4 grey outline with connecting line; titles 22 px, active one has 17 px body) + black pill "Connect my app" (179x48). Right: #f2f2f4 panel x806-1550, y2286-2926 (744x640, r ~34) with tab pill (Mobile/Web/Desktop) and an "Add app" input card; counter "1 / 4" bottom-left | panel 744x640, r~34
OBS-011-014 | section-3 | inferred | STRONG | "1 / 4" counter plus three greyed steps = scroll-pinned stepper whose later states fire on scroll; capture shows state 1 only
OBS-011-015 | transition-3-4 | measured | VERIFIED | After the stepper panel (y2926) the page is pure white to y6520: 3,594 px without a single element
OBS-011-016 | transition-3-4 | inferred | STRONG | The blank is the tall scroll runway of a pinned section; a full-page capture only paints the sticky child at the track top. Same pattern 7740-11792 (4,052 px) and 12378-13640 (1,262 px)
OBS-011-017 | global | measured | VERIFIED | Blank total 2926-6520 + 7740-11792 + 12378-13640 = 8,908 px = 46 % of 19,185 px; populated rows total ~10,277 px | blank=46 %
OBS-011-018 | section-5 | measured | VERIFIED | H2 "Every module your app needs. / Each one run by its own agent." two-tone, ~50-52 px, pitch 58; sub 18 px #444 2 lines. Then showcase frame x342-1578, y6887-7668 (1236x781, r ~40) with the same mosaic-photo bezel (~55 px) as the hero | frame 1236x781
OBS-011-019 | section-5 | observed | VERIFIED | Inside the frame: row of 8 module tiles (56 px, r ~16, emoji-style 3D glyphs) with a "stem" joining the active tile (lifebuoy = Support) to the white content card; card has 38 px headline "Agentic support, right inside your app.", 17 px body, black CTA left; iPhone chat mock + 5 capability rows right (first row expanded as a white card)
OBS-011-020 | section-5 | observed | VERIFIED | Only tab 1 of 8 is rendered; the 3D emoji tile set (lifebuoy, shop, ship, ladybug, potion, clipboard, people, laptop) is reused on every pricing card: it is the icon system
OBS-011-021 | section-7 | measured | VERIFIED | "Nine modules. One brain. / It knows your app inside out." H2 ~50-60 px; 9 tiles (~70 px) in an arc at y~11940-12020 with vertical offsets +-15 px and varied scale; 3D brain emoji in a white 164 px circle inside a lilac radial glow (~470 px across); chip "0 of 9 modules connected" at y12316 | tiles=9
OBS-011-022 | section-7 | inferred | STRONG | "0 of 9" and dimmed tiles = initial state of a scroll-linked fill
OBS-011-023 | transition-7-9 | measured | VERIFIED | After the chip (y12378) the page is white until y13640: 1,262 px
OBS-011-024 | section-9 | measured | VERIFIED | Brain bento, content x370-1550 (1180): row 1 = 382 + 779 wide (gap 16); row 2 = dark night-photo card 370-1150 (#1c2127, "Works while you sleep.", moon arc, "23:02") + 383 card; row 3 = three 382 cards; grey #f2f2f4, r ~22 | gap=16
OBS-011-025 | section-9 | observed | VERIFIED | Four cards are in empty state: "Ask it anything" empty chat field, MCP terminal showing only ">", "A brief every morning" with a single row, and "Every app you run." completely empty (card ~415 px tall with only a title + sentence)
OBS-011-026 | section-9 | inferred | STRONG | Empty cards = animations (typing, terminal, list) not yet fired in the capture
OBS-011-027 | section-9 | observed | VERIFIED | Card titles are benefit sentences ("Works while you sleep.", "Nothing big ships without you.", "Fixes from your own coding agent."), 22-24 px #111 over 15-17 px #555 copy; the approvals card shows Decline/Approve buttons as proof of human control
OBS-011-028 | section-10 | measured | VERIFIED | Pricing H2 "Every module on every plan. / Pick the size that fits." two-tone; pill toggle Monthly / Yearly + green "2 months free"; 3 cards x400-763, 778-1142, 1157-1520 (363 wide, gap ~15), y15786-16446 (660 tall), r ~34. Solo and Scale grey #f2f2f4 with white outline CTA; Studio white with 2 px black border and black CTA. Prices 56 px ($48, $150, $450) | cards 363x660
OBS-011-029 | section-10 | observed | VERIFIED | Same 9-tile emoji row in every card, all modules in all plans: differentiation is by limits (apps, MAU, actions), shown as check rows 16 px; 3-item trust row below ("7 days free, no card" etc.)
OBS-011-030 | section-11 | measured | VERIFIED | FAQ: left "Questions? / Answered." two-tone ~56-60 px + 17 px lead; right accordion x844-1520, 18 rows ~67 px with 1 px hairlines (no cards), first row open (6-line answer), last row "Ask anything else about Appdeck..." with up-arrow (AI input) | rows=18
OBS-011-031 | section-11 | observed | VERIFIED | 17 questions plus the AI row: the longest FAQ in the batch (REF-007: 5, REF-018: 8, REF-002: none)
OBS-011-032 | transition-11-12 | measured | VERIFIED | The white page ends at y18105 as a curtain: ~48 px bottom radii and a heavy dark shadow (~60 px) onto a flat #bcc2ce field. Footer-reveal construction
OBS-011-033 | section-12 | measured | VERIFIED | Final CTA on flat #bcc2ce: "Bring the whole fleet aboard." white ~92-96 px with a dark soft glow, 2 lines; sub 17 px white at ~55 %; white pill CTA x870-1050 (180x~48); ~360 px of empty field below | font~94
OBS-011-034 | section-12 | inferred | STRONG | Flat grey plus a glow on the text suggests the intended backdrop (image/video) did not load; sub contrast ~2:1 in the capture
OBS-011-035 | footer | measured | VERIFIED | 1-line footer at y~19130: logo tile + "Appdeck (c) 2026 Made with heart by @jurree" left, 6 text links right, hairline above at y19084; white at ~50 % on grey (contrast ~1.7:1)
OBS-011-036 | global | measured | VERIFIED | Stepped width family: nav 1060, hero frame 1165, content 1180 (370-1550), pricing/FAQ 1120 (400-1520), module frame 1236. Gutters 16 | 1060/1120/1180/1236
OBS-011-037 | global | measured | VERIFIED | Palette: #fff page, #f2f2f4 cards, #000/#111 text, #7a838a secondary headline; CTAs black everywhere; chroma only in mosaic frames, green status chips (#1a9360-ish), purple brain
```

### Critical read: REF-011

What dominates is the two-tone 96 px headline, then the pill that doubles as an input; the dashboard is the third beat and, in the capture, half-blurred. Eye path is straight down the centre axis. Density peaks twice: the brain bento (nine cards, y13640-15404) and the 18-row FAQ; whitespace is spent above the hero headline (210 px) and in what is probably a scroll runway. Attention is held by structure: every H2 is the same two-tone claim/payoff pair, so the reader learns the grammar in one section and skims the rest; black pill buttons recur, and the mosaic photo frames mark the two product showcases. The rhythm alternates short static sections with long pinned stages (stepper, module tabs, brain fill).

Memorable: the mosaic landscape bezel and the 3D emoji module icons, because they are the only warm texture in a white-grey-black page. Expensive: monochrome discipline, perspective depth, real data in every UI.

Could go: the integration strip (it repeats in the FAQ), duplicate black CTAs inside modules, half the FAQ. Essential to identity: two-tone headlines, mosaic bezel, brain-and-modules metaphor, name-your-app input.

Weak: nearly half the page is an unseen scroll runway, so promises about modules and the brain depend on pinned scrolling working perfectly; the blurred hero UI is hard to read; the final CTA and footer fail contrast in this capture; four bento cards look unfinished here; a brand colour is absent, so black pills do all the work.

---

## REF-018 dusk bot (1920 x 11487, 12 tiles)

```
OBS-018-001 | nav | measured | VERIFIED | Minimal text nav on white: 36 px blue-to-lime rounded-square app icon (white cat face) + "dusk bot" at x364; links download, docs, pricing; black pill "sign in" x1479-1555, y17-56 (39 px high). Nav width 364-1556 (1192) | nav 1192 wide
OBS-018-002 | nav | observed | VERIFIED | Every string on the page, nav and buttons included, is lowercase; headings end with a period. Voice is a system, not a headline trick
OBS-018-003 | hero | observed | VERIFIED | Platform pill "available on macos . windows . linux . ios . android" x708-1211, y143-175, #f2f2f0, with platform glyphs: "will it run on mine" answered before the headline | pill 503x32
OBS-018-004 | hero | measured | VERIFIED | Headline "meet [purple pixel cat] dusk bot": single line, x-height 57, ascender 77 => ~108 px, very tight tracking, medium weight, width 602-1327 (725). The mascot (~62 px) replaces a word | xh=57, asc=77, w=725
OBS-018-005 | hero | measured | VERIFIED | Sub 2 lines ~20 px with inline rounded tags for chatgpt, claude, gemini, grok (logo + bold name); width 572-1345 (773), pitch 32 | pitch=32
OBS-018-006 | hero | measured | VERIFIED | CTAs: black split-button "download for free | v" x767-992 (226x48, full pill) + #f2f2f0 pill "star on github" x1005-1152 (148x48); micro-line "free for personal use. add your own models." 14 px | h=48
OBS-018-007 | hero | measured | VERIFIED | Product frame x289-1630 (1341 wide) from y561, r ~34, filled with a pixel-art sky (#17aefc) to lime (#b7ec3c) scene with purple hills; inside it a macOS-style window (traffic lights, title "dusk bot", mono label "a live demo. click around.") listing 7 bots with pixel avatars and a right-hand chat/summary panel | frame 1341 wide
OBS-018-008 | hero | observed | VERIFIED | Only the frame carries colour; the fold above it is monochrome white/black/grey: the colour is the product's, not the page's
OBS-018-009 | hero | observed | VERIFIED | Fold (y1080) cuts the window at the 6th of 7 rows ("Bookkeeper... Waiting for you"), so the proof is the UI's own content; frame ends y1413
OBS-018-010 | hero | inferred | WEAK | A trio of pixel bots clipped at the top-right of the window (y~590-610) is probably mid-animation; "a live demo. click around." makes the window interactive (STRONG for the text, WEAK for the animation)
OBS-018-011 | section-2 | measured | VERIFIED | "works with" label at x380 and 8 coloured logo+name pairs right-aligned to x1540 plus "or your own api key", 18 px, y~1470; coloured logos, not a greyscale wall
OBS-018-012 | section-3 | measured | VERIFIED | Statement set at heading scale: 3 lines, ~56 px, pitch 63, width 380-1522 (1142), with 5 inline pixel icons (3 bots, computer, notebook): "text a bot [..] what you need. it does the work on its own computer [..] and remembers how you like things done [..]." | pitch=63
OBS-018-013 | section-3 | observed | VERIFIED | No CTA, no image: ~150 px of white above and below; the manifesto acts as a second hero and the inline icons turn text into a rebus
OBS-018-014 | section-4 | measured | VERIFIED | "give each bot a job." is a scene card x380-1540, y1970-2886 (1160x916, r ~32) of pixel sky, sun and sailboats with a white panel (x460-1460, 1000x514, r ~24) holding a 2x3 list of jobs with ~22 px pixel avatars; heading ~52 px | scene 1160x916
OBS-018-015 | section-4 | observed | VERIFIED | The panel covers the top half; sea and boats show only below it, so the scene works as a frame/window rather than a backdrop
OBS-018-016 | transition-4-5 | measured | VERIFIED | Scene ends y2886; next heading ~y3040: ~150 px white, no divider
OBS-018-017 | section-5 | measured | VERIFIED | "work with many bots at once." ~56 px, 2 lines, left; paragraph aligned to the right column (x1083). 2x2 grey #f2f2f0 cards x380-952 / 968-1540 (572 wide, gap 16, r ~32), y3199-4063; each has a 24 px title, 17 px desc and a white mini-UI | cards 572x~432
OBS-018-018 | section-5 | observed | VERIFIED | Mini-UIs: agent browser with "take the mouse", routine toggles, memory notes with yellow highlighter, a #launch group chat with @mentions. Mono type for meta (live, times, "from dana's email, on tuesday")
OBS-018-019 | section-6 | measured | VERIFIED | "you can call them too. and they plug into 60+ apps." with a ~145 px pixel pink rotary phone at left and 9 app icons (44 px, "+52" grey tile): a ~120 px breather row at y4140-4260
OBS-018-020 | section-7 | measured | VERIFIED | "where your bots live." 3 cards x380-756 / 772-1148 / 1164-1540 (376 wide, gap 16). Top 370 px is a pixel scene (r ~28) with a white/grey inset list; below 22 px title, 16 px body, text link "download the app ->" | cards 376 wide
OBS-018-021 | section-8 | measured | VERIFIED | Lilac (#cab9f3) tape band rotated ~-2.0 deg (top edge y5438 at x60 -> y5374 at x1860), 48 px thick, full bleed, carrying 11 model chips (chatgpt ... your own api key) in ~24 px bold lowercase; 3 text columns below; mono link "pause the tape" | angle~2.0, thick=48
OBS-018-022 | section-8 | inferred | STRONG | "pause the tape" plus chips clipped at both edges: a running marquee. This is the only rotated element on the page
OBS-018-023 | section-9 | measured | VERIFIED | "for personal use, dusk bot is" (~44 px) above the word "free" built from square pixels, x530-1389 (859 wide) x y5818-6134 (316 tall), filled #16adfc fading to lilac/green/lime pixel bands at the foot; 3 bullet claims (green squares) at y6186 | free 859x316
OBS-018-024 | section-9 | observed | VERIFIED | "free" is the largest glyph in the whole batch (316 px): the price promise is the page's memorable image
OBS-018-025 | section-10 | measured | VERIFIED | "start free. add dusk cloud to keep it always available." ~56 px; toggle pill monthly / yearly ("2 months free" in mono). Cards x380-756 / 772-1148 / 1164-1540, #f2f2f0, r ~28, with 356x132 pixel scene headers, price ~56 px ($0 / $20 / $50), white pill CTA 316x48 | price 56
OBS-018-026 | section-10 | observed | VERIFIED | Scenes rank tiers: sea (free) -> meadow (plus) -> snowy mountains (pro). A ~105 px sleeping orange pixel cat sits on the free card. All three CTAs are the same white pill: no recommended tier
OBS-018-027 | section-11 | measured | VERIFIED | Full-bleed pixel hills band y7462-7814 (352 px; dithered ragged edges 7430-7850) with 4 bots at stair-step heights, each carrying a task chip ("sorting 41 new emails", "fixing the login bug"): the divider is an illustration at 100 % width | band 352 tall
OBS-018-028 | section-12 | measured | VERIFIED | "from download to a working bot in about two minutes." then 4 step cards (278 wide, gap 16) with numerals ~44 px, pixel-stepped corners (~8 px notches) and offset flat colour bars (sky, yellow, pink, lime) under each card: the only non-smooth card style | cards 278 wide
OBS-018-029 | section-13 | measured | VERIFIED | "the same bots on every computer." split header + scene card x380-1540, y8755-9283 (1160x528, r ~32): pixel meadow with cream laptop and monitor showing the same chat UI, pills "mac" and "windows and linux"
OBS-018-030 | section-14 | measured | VERIFIED | FAQ: "questions." left with a purple pixel cat (86 px); 8 rows x891-1540 (649x68, gap 8, fully round-ended, #f2f2f0) with "+" in a white circle, all collapsed | rows=8
OBS-018-031 | transition-14-15 | measured | VERIFIED | White to blue (#2784ed) is made by a ragged pixel-dither edge at y10190-10230 rather than a gradient; the final section is #2784ed -> #1ab8fb
OBS-018-032 | section-15 | measured | VERIFIED | "meet your first bot." white ~108 px (x-height 55), 2-line white sub, buttons black "download for free" 788-966 + white "get dusk cloud" 976-1132 (48 high); below, a sea scene (y450-830 in the tile) with ~20 tiny bots on white platforms, 5 sailboats, sand strip fading to white by y11100 | h1~108
OBS-018-033 | footer | measured | VERIFIED | Footer on white: icon + tagline, 5 columns (product, learn, guides, dusk bot, legal) with mono lowercase 12 px headers and 16 px links, last line in mono "made at dusk. the bots did most of it. the bots, chats and numbers shown on this page are samples."
OBS-018-034 | global | measured | VERIFIED | Container 380-1540 (1160); nav 1192; hero frame 1340; bands full-bleed. Gutters 16. Vertical gaps 150-220 between sections, 77 at the smallest | gap 16
OBS-018-035 | global | observed | VERIFIED | Palette: white/#f2f2f0/#111 neutrals; colour fields are all illustration (sky #17aefc, lime #b7ec3c, lilac #cab9f3, sand #f7e9c9, purple mascot); UI itself uses only blue (#2563eb-ish bubbles, toggles). ~9 saturated pixel blocks across 11,487 px
OBS-018-036 | global | observed | STRONG | Three voices: lowercase sans display (very tight), sans body 16-18 px, monospace for meta; pixel art as a third visual voice
OBS-018-037 | global | observed | VERIFIED | A cast of ~12 pixel characters (cat, heart, robot, star, drop, cherry, jelly...) works as avatars, list bullets, inline headline glyphs and decoration: the icon system is the mascot set
```

### Critical read: REF-018

What dominates is the 108 px lowercase headline with a pixel cat standing in as a word, and immediately after it the sky-and-lime framed app window: type first, then colour inside a frame. Eye path: cat/headline, black "download for free", the window. Density peaks at "work with many bots" (four mini-UIs on grey, y3199-4063) and in pricing; whitespace is spent generously (150-220 px) around the manifesto and the "free" word, and nothing else competes with those two. Attention is held by pacing: a saturated pixel scene lands every ~1,200-1,500 px, so the reader gets a reward before text fatigue; the tilted tape (the only rotation) and the pixel "free" (316 px) are the two jolts. Rhythm shifts from tight grey cards to full-bleed illustration bands.

Memorable: the pixel world, the inline mascots, the lowercase voice, "free" built from pixels. Expensive: uncompromising consistency of voice, cast and illustration, with neutral UI that never competes; no shadows and no gradients except inside art.

Could go: the phone-call row, the hills band or the desk scene (one of the two repeats "it runs anywhere"), a few mini-UI cards. Essential: pixel art, lowercase voice, mascot cast.

Weak: pricing has no recommended tier and three identical white CTAs; the middle of the page is grey-card heavy; pixel art is soft (JPEG/upscaled) rather than crisp; lowercase body copy slows scanning; 12 px mono micro-type; "a team?" pricing is a footnote.

---

## REF-002 WorkOS Atlas (1920 x 7627, 8 tiles)

```
OBS-002-001 | nav | measured | VERIFIED | Transparent bar: logo mark + wordmark (black, x360-485); 5 text items (Products v, Docs, Customers, Resources v, Pricing) 15 px; outlined pill "Sign in" x1472-1560 (~36-40 px high). Nav/footer container 1200 (360-1560); ~84 px tall | container 1200, items 5
OBS-002-002 | nav | observed | STRONG | Nav is on the hero gradient with no border or fill; the only pill is an outline, so conversion is left to the hero CTA
OBS-002-003 | hero | observed | VERIFIED | Grey kicker "WorkOS Atlas" (~22 px, y171) above the headline: product-in-brand naming
OBS-002-004 | hero | measured | VERIFIED | Headline "Vibe-code anything. / Secure everything." 2 lines, #000, V cap 48 px => ~69 px font, baseline pitch 65 (lh ~0.94), width 667-1251 (585), very tight tracking | cap=48, pitch=65
OBS-002-005 | hero | observed | VERIFIED | Two parallel imperatives each ending in a period (antithesis: speed vs safety). Rhythm of 2 beats is the hero's whole message
OBS-002-006 | hero | measured | VERIFIED | Sub 2 lines ~24 px #434446, width 523 (699-1222), pitch 30
OBS-002-007 | hero | measured | VERIFIED | CTAs: black pill "Request early access" x777-951 (175x44) + grey pill "Watch the keynote" with play icon x964-1142 (179x44), gap 13, r = full | h=44
OBS-002-008 | hero | measured | VERIFIED | Hero bg is a vertical gradient #f7f7f5 (y100) -> #dee2ee (y600) -> #b4c2e9 (y1130) that ends on a hard edge into #fff at y1157 | hero h=1157
OBS-002-009 | hero | observed | VERIFIED | Art: 10x4 grid of emoji-style app tiles (~76 px, r ~18-20, soft shadow) in a hairline-ruled field x395-1527 (1132 wide), with a 144 px glass "A" tile spanning 2x2 cells and several empty cells | grid 1132 wide
OBS-002-010 | hero | inferred | WEAK | Empty cells and uneven tile presence suggest a build-in animation; cannot be verified
OBS-002-011 | hero | measured | VERIFIED | Fold y1080 cuts the 4th grid row (icons visible to the bottom edge); grid ends y1092: the art is almost entirely on screen | fold=1080
OBS-002-012 | transition-1-2 | measured | VERIFIED | Gradient to flat #fff in one pixel row (y1157/1158): hard edge, the colour change is the divider
OBS-002-013 | section-2 | measured | VERIFIED | Headline "Every app comes with the whole platform." left at x392, cap 38 => ~54 px, 2 lines, pitch 56 (lh ~1.03); sub 2 lines 17 px; right half of the heading row (x>940) is empty | cap=38
OBS-002-014 | section-2 | measured | VERIFIED | Two cards x392-949 / 970-1527 (557 wide, gap 20), #f2f2f4 on #fff, r ~24; heading 30 px, sub 17 px, 8-9 rows each at 56 px pitch with 40 px white rounded icon chips | cards 557 wide
OBS-002-015 | section-2 | observed | VERIFIED | No imagery: 17 list items + 2 headings in ~1000 px, the densest block on the page
OBS-002-016 | section-3 | measured | VERIFIED | Band #f2f2f4 y2264-3057 (793). Same left headline pattern at x392 (cap ~38). Three white cards (~365 wide, gap 20, r ~24): 34 px line icon, 30 px title, 3-4 lines 17 px body
OBS-002-017 | transition-2-3 | measured | VERIFIED | White -> #f2f2f4 hard edge at y2264; cards flip tone (grey cards on white become white cards on grey): one component, inverted
OBS-002-018 | section-4 | measured | VERIFIED | Dark #131313 from y3057; white heading (E cap 37 => ~52 px) and #c7c7c7 sub; one 3-column card x392-1527, y3445-3700 (#191919, 1 px hairline, r ~24, 1 px column dividers), 12 check-lines at 15 px | card 1135x255
OBS-002-019 | section-4 | observed | VERIFIED | The dark card is only ~6 luminance points lighter than the band: structure by hairline, no glow: security by restraint
OBS-002-020 | section-5 | observed | STRONG | Same dark band continues (no divider) into a centred "Connect your company's tools once. Every app can use them." (3 lines), white inverted pill "Request early access"; translucent tilted tiles at left (x316-520, y~3980-4230) at very low contrast
OBS-002-021 | section-5 | inferred | WEAK | The tilted tiles are cropped and ghostly: probably a scroll-in or parallax element
OBS-002-022 | transition-5-6 | measured | VERIFIED | Dark to near-white hard edge at y4540; the light section then ramps to #b8c6eb by y5317
OBS-002-023 | section-6 | measured | VERIFIED | "Built for the work your company actually does." left; a desktop dashboard UI (x1127 to beyond 1920, y4650-5300) and a chat window (x838-1215) overlap and bleed off the right edge | bleed right
OBS-002-024 | section-6 | observed | VERIFIED | Real-looking data ($96,000 chart, 1,200 leads, "Maya Chen" chat), type 9-11 px: proof by specificity, unreadable at page scale
OBS-002-025 | section-7 | measured | VERIFIED | "Your next 50 apps are already secure." centred; below, ~355 px grey cards with prompt quote + browser mock at staggered heights (x from <0 to >1860) interleaved with 120 px glass app icons ("Protected by SSO" green chip): a horizontally bleeding cluster | cards ~355 wide
OBS-002-026 | section-7 | observed | VERIFIED | Each quote embeds integration chips (Slack, Stripe, Linear): "say a sentence, get an app"
OBS-002-027 | transition-7-8 | measured | VERIFIED | White fades via gradient (#fafafa at y6352 -> #f7f6f4) into the CTA gradient: continuity, no edge
OBS-002-028 | section-8 | measured | VERIFIED | Final CTA: 120 px Atlas app icon (r ~28, navy-to-cream gradient), headline "Let everyone build. Keep IT in control." (L cap 35 => ~52 px), the same two pills as the hero; gradient #f7f6f4 -> #b9c7ec over y6352-7037 | icon 120x120
OBS-002-029 | footer | measured | VERIFIED | Footer #f7f7f9: logo only (#bcbed4), 4 link columns (13 / 3 / 6 / 8 links) in 15 px #74757a, bottom row (c) + 4 social icons; y7037-7627 (590)
OBS-002-030 | global | measured | VERIFIED | Band heights: hero 1157, white 1106, grey 793, dark 1483 (19 %), light showcase 778, white 1034, CTA gradient 685, footer 590. One dark mass in the page
OBS-002-031 | global | measured | VERIFIED | Container: nav/footer 1200 (360-1560); content 1136 (392-1528); gutter 20; section padding ~120 px bottom, ~128 px to first cap
OBS-002-032 | global | observed | STRONG | One grotesque voice, bold, tight negative tracking; every heading ends with a period; 54 px used for every H2
OBS-002-033 | global | measured | VERIFIED | Neutrals (#131313, #f2f2f4, #fff) carry the page; the periwinkle gradient is used only at the bottom of three light sections; colour otherwise comes from product art
OBS-002-034 | global | inferred | STRONG | No repeated nav in the capture; section-7 overflow and ghost tiles are scroll/carousel artefacts, not layout errors
```

### Critical read: REF-002

What dominates: the two-line antithesis headline in black on a pale gradient, then the emoji-tile grid with the glass "A". Eye path: headline, black pill, centre tile. The page is a sequence of equal-weight sentences: every H2 is the same size at the same x392, every section has ~120 px padding, so it reads as an argument rather than a gallery. Density peaks in section 2 (17 feature lines in 1000 px) and the dark three-column list; whitespace is spent at the right of every left-aligned heading (half the row empty) and around hero/CTA. Attention is held by tonal change: light, grey, a single long dark band, a gradient showcase, then a gradient bookend; no section repeats the previous background.

Memorable: the emoji app grid as proof of "anything", and the hard-edged periwinkle gradient. Expensive: restraint (three neutrals, one hue), strict heading grammar, crisp product mocks, soft glass tiles.

Could go: the ghost tiles in the dark band, one of sections 2 and 3, half the footer. Essential: antithesis headline, emoji grid with glass "A", periwinkle-and-near-black.

Weak: left-heavy headings leave dead space; 9-11 px UI mocks cannot be read and the right-edge crop looks accidental; the security card is almost invisible; the use-case cluster mixes three card types with no reading order; no customer proof at all, so credibility rests on copy and a brand name.

---

## REF-007 Artec (1920 x 7897, 8 tiles)

```
OBS-007-001 | nav | measured | VERIFIED | Transparent over sky: white slanted-mark wordmark x381-453; 5 centred white items (Features, Creators, Brand deals, Pricing, FAQ); right: glass-outline pill "Log in" (x1331-1409) + white pill "Try for free" (x1420-1540, 44 px high, blue label, soft shadow). Container 380-1540 | cta h=44
OBS-007-002 | nav | observed | VERIFIED | The nav CTA label equals the hero, mid-page, pricing-adjacent and final CTA labels: one verb repeated
OBS-007-003 | hero | measured | VERIFIED | Social-proof pill above the headline: 4 avatars + "Loved by 40k+ creators * 4.7", glass, x780-1139, y164-219 | pill 359x55
OBS-007-004 | hero | measured | VERIFIED | Headline "Create content on [toggle] Easy Mode." 2 lines, white (line 2 "Easy Mode." in a lighter ice tint), C cap ~53 px => ~75 px, baseline pitch 88 (lh ~1.17), width ~514, tight tracking | cap=53, pitch=88
OBS-007-005 | hero | observed | VERIFIED | An inline iOS-style toggle (#3fca5b, ~88x52, thumb white) sits in the headline where a word would be: the headline is the UI metaphor. The only saturated non-blue in the fold
OBS-007-006 | hero | measured | VERIFIED | Sub 2 lines ~20 px, near-white, x640-1255, pitch 28
OBS-007-007 | hero | measured | VERIFIED | CTA: white-to-ice glossy pill x825-1093 (~268x56), blue label, bottom shadow; micro-line "3 days free . $0 today" 14 px | h=56
OBS-007-008 | hero | observed | VERIFIED | Four 3D glass objects (4-point star, scissors, document + pen, play button, 70-100 px) flank the text; four ghost UI cards (Hook script, "$900 a video" deal, "AI video editor", "Add more B-roll") sit at 20-40 % opacity
OBS-007-009 | hero | inferred | STRONG | Ghost cards at graded opacity read as frames of a floating/loop animation; motion cannot be verified
OBS-007-010 | hero | measured | VERIFIED | Sky gradient #2969f1 (y100) -> #79adfa (y600) -> #c3d1eb (y950); white speck "stars" across the top; photographic clouds at both lower corners (~430x280) | clouds 2
OBS-007-011 | hero | observed | VERIFIED | iPhone mock x800-1120 (320 wide) from y730: greeting "Hi Sarah! You have 3 videos left today.", New Edit row, Script/Film/Analyze tiles, folders; bottom of the phone dissolves into the page background around y1200
OBS-007-012 | hero | measured | VERIFIED | Fold y1080 cuts the phone at the Script/Film/Analyze row: ~350 px of phone is above the fold. Hero is ~1220 tall | fold=1080
OBS-007-013 | transition-1-2 | measured | VERIFIED | Sky to #efefef in a ~300 px gradient (y900-1220): clouds remain, phone fades; no hard edge
OBS-007-014 | section-2 | measured | VERIFIED | "Brand deals from" label at x380 + 4 grey logos (Content Rewards, MediaMaxxing, viral.app, Lucra) ~38 px with edge fade ("t", "Luc") at y~1280
OBS-007-015 | section-2 | observed | STRONG | Edge-clipped logos: a horizontal marquee (motion itself WEAK)
OBS-007-016 | section-3 | measured | VERIFIED | "Artec is the ultimate creator tool." left at x384, A cap 37 => ~53 px, very tight tracking; sub 18 px #35383f; heading top y1470, first card y1599
OBS-007-017 | section-3 | measured | VERIFIED | Bento: 3 columns x380-753 / 773-1147 / 1167-1540 (373 wide, gap 20), 7 cards of mixed height (to y2478), r ~32. Fills: blue (#87b8fe -> #dee4ee), pale (#f4f8ff -> #cbe0fe), black-to-blue (#16171b -> #3e87fd) | cols 373
OBS-007-018 | section-3 | observed | VERIFIED | Card anatomy: tracked-uppercase tag pill (EDIT, FILM, REFINE, INSPIRE, LEARN, SCORE) + 24 px title + one 16 px line + a mini-UI (word-chip timeline with struck "Pause/Retake/Um", prompt bar with caret, 81 score gauge, 3 phone thumbnails)
OBS-007-019 | section-3 | observed | VERIFIED | Dark cards (Camera top-right, Templates bottom-left) alternate with pale ones across columns: a checkerboard of tone
OBS-007-020 | section-3 | measured | VERIFIED | "ALSO IN ARTEC" micro-label + 5 white pills (Content planner, Analytics, Artec Cloud, Teams, Web editor) at y2520-2570: secondary features demoted to chips
OBS-007-021 | section-4 | measured | VERIFIED | Avatar stack, "Top creators use Artec." (~53 px), "40,000+ creators, rated 4.7 from 350 ratings on the App Store"; four 275x393 portrait video cards (r ~20) with a play dot and name + outcome overlays ("$10K+/month from UGC") | cards 275x393
OBS-007-022 | section-4 | observed | VERIFIED | Below: 3 review cards ~375x135 (r ~28, white, shadow) with gold laurel wreaths and 5 stars; gold (#b8892e) is the only warm accent on the page
OBS-007-023 | section-5 | measured | VERIFIED | "The largest library of brand deals in the world." one line (x384-1282); 3 white cards 373 wide (r ~28) each with a pale-blue inset (r ~20) holding app icons / a search list / a notification, 22 px title, 16 px copy | cards 373 wide
OBS-007-024 | section-5 | observed | VERIFIED | Black glossy pill "Try for free" x828-1092 (264x56) at y4161 under the cards: a second CTA 2,900 px below the first
OBS-007-025 | section-6 | measured | VERIFIED | MCP panel white x380-1540, y4345-4923 (1160x578, r ~40): tag "Artec MCP", "Connect Artec to your agent." (word "agent." in blue), logos Claude/Muse/ChatGPT/Grok, black CTA; right 542x466 dotted pale-blue panel with 4 inputs -> central blue app icon -> 4 outcome pills | panel 1160x578
OBS-007-026 | section-6 | observed | VERIFIED | The only accent-coloured word in any headline of this page; the agent-integration story is the page's newest idea and is placed after the core pillars
OBS-007-027 | section-7 | measured | VERIFIED | "Try Artec completely free." centred; toggle pill Annually "Save 33 %" / Monthly x824-1096; cards x526-951 and x967-1392 (425 wide, gap 16, r ~28); Pro has a pale-blue gradient, 2 px blue border and "Best deal" pill; prices ~48 px ($19.99, $39.99) with strikethrough old price | cards 425 wide
OBS-007-028 | section-7 | observed | VERIFIED | Buttons: Creator = glossy black pill 366x52; Pro = glossy blue pill with glow; 6 check rows 16 px each; pricing width 866 is narrower than the 1160 container
OBS-007-029 | section-8 | measured | VERIFIED | FAQ: "* FAQ" tag pill + "Frequently asked questions" 2 lines ~53 px + black CTA at left; right 5 white rows x905-1540 (635x58, gap 10, r ~12) numbered 01-05 with "+" | rows=5
OBS-007-030 | section-9 | measured | VERIFIED | Final CTA panel x380-1540, y6373-6745 (1160x372, r ~48): blue gradient (#0d4cef -> #4088fe), speck texture, cloud at bottom-left; "Make your next video with Artec." ~56 px; the hero iPhone (x1120-1440) overflows the panel top by ~64 px | panel 1160x372
OBS-007-031 | transition-9-footer | measured | VERIFIED | Page bg #efefef -> blue gradient: #7eafff (y6900), #356ced (7000), #13369c (7200), #0a142f (7500), #090a0a (7800): ~1,000 px ramp from sky to black
OBS-007-032 | footer | observed | VERIFIED | Footer on the ramp: logo + tagline, TikTok/X/Instagram, 3 link columns (5/4/5) in white 16 px; a giant "ARTEC" wordmark (~1450 px wide, #2b3042 fading to black) is cropped by the page bottom
OBS-007-033 | global | measured | VERIFIED | Page body is flat #efefef for ~5,600 px between two blue ends; blue is spent in the top 1,200 px, in card gradients, in the CTA panel and in the bottom ~1,000 px
OBS-007-034 | global | measured | VERIFIED | Container 1160 (380-1540), gutter 20; section gaps 125-140 (up to ~190 after the logo strip); headings left except hero/pricing (centred)
OBS-007-035 | global | observed | VERIFIED | Three CTA skins for one verb: white glossy (on blue), black glossy (on grey), blue glossy (Pro). "Try for free" appears 5+ times; there is no secondary action
```

### Critical read: REF-007

What dominates is white type on saturated blue: the headline with the green toggle, then the glossy white pill; the phone coming up out of the clouds is the third beat. Eye path: toggle/headline, pill, phone. The fold is the most "branded" 1,200 px in the batch (sky, glass objects, clouds, phone); after it the page goes calm: grey body with white and blue cards on a strict 1160 container and 20 px gutters. Density peaks in the 7-card bento (y1599-2478) and pricing; whitespace goes around headings (125-140 px) and the logo strip. Attention is held by card anatomy repetition (tag, title, one line, mini-UI) and by tone alternation (dark/pale) inside the bento, then by a gradient return to blue at the bottom.

Memorable: the toggle inside the headline, the hero phone reused in the final CTA breaking its panel, the blue-to-black footer with a cropped giant wordmark. Expensive: glass and soft shadows, uniform card system, gradient hand-offs instead of hard edges.

Could go: the floating star/scissors/document objects, the second black CTA at y4161, the wordmark (decorative length). Essential: sky palette, glass gloss, toggle headline, phone.

Weak: seven near-identical "Try for free" CTAs; the grey body is the dullest 4,500 px; hero ghost cards fight the phone; pricing is narrower than the grid and has no team option; glossy black buttons feel like a different brand from the white-glass hero button.

---

# Batch cross-reference

## Shared patterns

1. Neutral working body, chroma in bounded zones: all four keep text sections white/grey/black and spend colour on a few zones (REF-002 gradients OBS-002-033; REF-007 OBS-007-033; REF-018 OBS-018-035; REF-011 OBS-011-037).
2. Strict heading grammar: one H2 size, one left edge, period-terminated sentences (OBS-002-013, -031, -032; OBS-007-016, -034; OBS-018-002, -017, -034; OBS-011-012, -018, -030).
3. Tight negative tracking in display type with 1.0-1.17 line height (OBS-002-004, OBS-007-004, OBS-018-004, OBS-011-002).
4. Product art is real UI with specific data, not abstract imagery (OBS-002-024, OBS-007-018, OBS-018-018, OBS-011-008).
5. Soft grey (#f2f2f0-#f2f2f4) cards with r 22-34 as the base component (OBS-002-014, OBS-007-017, OBS-018-017, OBS-011-024).
6. Hero is text-first with the product above or at the fold, plus an unusual CTA or proof element (OBS-002-011, OBS-007-012, OBS-018-009, OBS-011-010).
7. All four use agent/AI-integration logos as trust (OBS-002-026, OBS-007-025, OBS-018-011, OBS-011-011).
8. Final CTA echoes the hero (OBS-002-028, OBS-007-030, OBS-018-032, OBS-011-033).

## Contrasts

- Colour carrier: REF-002 gradient, REF-007 sky + gloss, REF-018 pixel art, REF-011 mosaic photo bezel. Same neutral skeleton, four different identity "skins".
- Primary CTA: REF-011 is an input (OBS-011-005); the other three are buttons; REF-018 has a split button (OBS-018-006); REF-007 repeats one verb (OBS-007-035).
- Pricing highlight: REF-007 by blue border and gradient (OBS-007-027), REF-011 by inversion (OBS-011-028), REF-018 none (OBS-018-026), REF-002 no pricing.
- Rhythm: REF-002 alternates band tones (OBS-002-030); REF-007 uses a flat body with gradient bookends (OBS-007-033); REF-018 uses white with periodic pixel scenes (OBS-018-035); REF-011 uses pinned runways (OBS-011-017).
- FAQ weight: 17 + AI row (OBS-011-031), 8 (OBS-018-030), 5 (OBS-007-029), none (REF-002).
- Voice: lowercase (REF-018), sentence-case benefit lines (others).

## Outliers

- REF-011: 46 % blank in capture (OBS-011-015 to -017): a measurement hazard for the corpus and a lesson on scroll-pinned design.
- REF-018: rotated tape (OBS-018-021) and pixel-built "free" 316 px tall (OBS-018-023): the loudest grid-breaks in the batch.
- REF-007: only reference with an inline UI component inside the headline (OBS-007-005) and an overflowing device (OBS-007-030).
- REF-002: the only reference with a dark mass (OBS-002-018, -030) and no pricing or customer proof.

## Candidate principles

1. **Concentrate chroma, keep the working body neutral.** Spend one colour system (gradient, art, or photo frame) in 2-4 bounded zones and let UI, text and cards stay grey/white/black. Supports: OBS-002-033, OBS-007-033, OBS-018-035, OBS-011-037. Label: universal.
2. **Define a heading grammar once.** One H2 size, one left edge, one padding value, period-terminated sentences; vary only content. Supports: OBS-002-013, -031; OBS-007-016, -034; OBS-018-017, -034; OBS-011-012. Label: universal.
3. **Two-tone headline = claim + payoff without extra colour.** Near-black line then slate line (or antithetical pair). Supports: OBS-011-003, -012, -018; OBS-002-004, -005; OBS-007-004. Label: contextual (works for restrained, text-led pages).
4. **Put the product at the fold, specific and real.** Show UI with true-looking numbers within the first 1080 px; inspect that it is legible at page scale (a failing in OBS-002-024 and OBS-011-008). Supports: OBS-002-011, OBS-007-012, OBS-018-009, OBS-011-010. Label: universal.
5. **Lead or follow the hero with a proof strip.** Avatars + count + rating (OBS-007-003), platform pill (OBS-018-003), integrations row (OBS-011-011, OBS-018-011, OBS-007-014). Label: universal.
6. **Standardise card anatomy; vary tone and height.** Tag, title, line, mini-UI, with tonal alternation (dark/pale or grey/white). Supports: OBS-007-017 to -019; OBS-002-017; OBS-018-017; OBS-011-024. Label: universal.
7. **Break the grid once, on purpose.** A single rotated band, oversize glyph, overflowing device or inline component per page. Supports: OBS-018-021, -023; OBS-007-005, -030; OBS-002-009. Label: contextual (needs a calm base to read as an event).
8. **Bookend the page.** Repeat the hero asset or palette in the final CTA, ideally breaking its container. Supports: OBS-002-028; OBS-007-030, -031; OBS-018-032; OBS-011-033. Label: universal.
9. **Transition by continuity or by one hard edge, never by a divider line.** Gradient hand-offs (OBS-007-013, -031; OBS-002-027), hard tone edges (OBS-002-012, -017, -022), dither edge (OBS-018-031). Label: contextual.
10. **Use one dark band for the trust section only.** Light pages gain gravity from a single dark mass carrying the security/compliance story. Supports: OBS-002-018, -019, -030. Label: contextual (B2B/enterprise).
11. **Highlight a pricing tier by inversion or border, not a new colour; keep all plans' CTA hierarchy clear.** Supports: OBS-011-028, OBS-007-027; counter-example OBS-018-026. Label: contextual.
12. **Make the CTA a task when the product is a task.** "Your app's name" input with a black submit. Supports: OBS-011-005; compare OBS-018-006. Label: contextual.
13. **Every pinned-scroll stage needs a static fallback and a measured runway.** Capture shows empty runways and unfired states: OBS-011-015 to -017, -025, -026. Label: contextual (scroll-driven pages); risk for corpus measurement.
14. **A mascot or sprite cast can replace the icon system.** Avatars, bullets and inline headline glyphs from one set. Supports: OBS-018-037, -012, -004; (emoji tile equivalent: OBS-002-009, OBS-011-020). Label: brand-specific (for pixel/emoji identities).
15. **Make the main promise the largest visual.** "free" at 316 px; the antithesis headline; the toggle. Supports: OBS-018-023, -024; OBS-002-004; OBS-007-005. Label: contextual.
