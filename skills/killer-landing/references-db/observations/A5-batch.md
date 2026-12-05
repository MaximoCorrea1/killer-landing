# A5 batch: REF-010 Raycast, REF-013 Bevel, REF-009 Portal

Method: overview sheet first, every tile read in order, 29 native-resolution crops in `research/crops/REF-0XX/` (9 + 10 + 10), measurements by PIL on the original files (colours sampled, JPEG +-3; sizes in CSS px at 1920, STRONG; font size = cap height / 0.70-0.73, +-8%). Fonts are never named as fact. Motion is never VERIFIED from a still. Inventory identities were all correct (no corrections).

Format: `OBS-<ref#>-<nnn> | region | kind | confidence | statement | numbers`

---

# REF-009 Portal (1920x9112, 9 tiles)

OBS-009-001 | nav | measured | VERIFIED | Transparent nav over the sky: white rounded-square mark plus serif wordmark "Portal" left; three text items right with "Product" in a translucent darker-blue pill; no CTA in nav | logo x64-175 y40-75, items=3, pill ~88x36 at x1613-1701
OBS-009-002 | nav | inferred | STRONG | Nav appears only in t01 and not in later tiles, so no sticky bar is visible in the capture | tiles t02-t09 have no header
OBS-009-003 | hero | measured | VERIFIED | Sky gradient from violet-blue to magenta/pink horizon, then painted mist into the page colour | #4063fd y0, #667ef4 y300, #898aea y500, #be7bdc y700
OBS-009-004 | hero | observed | VERIFIED | Sparse starfield (1-6 px white/pale-blue dots) in the top third only, none behind the product frame | dots in y0-330
OBS-009-005 | hero | measured | VERIFIED | White serif headline, two lines, centred, very tight negative tracking and leading | cap=36 ('Y' y188-223), font ~52, pitch ~48 (lh ~0.92), width 684 (x618-1301)
OBS-009-006 | hero | observed | VERIFIED | Line 1 is a brand-ish promise, line 2 carries the real proposition at identical size and weight, so there is no size step between them | both lines ~52 px
OBS-009-007 | hero | measured | VERIFIED | Subhead 4 centred lines in white sans, ragged with a short last line | 18 px, pitch 21.5, rows y296-375, width 556
OBS-009-008 | hero | measured | VERIFIED | Single CTA "Join beta" as a white pill with dark navy label; only button above the fold | 138x48 at x890-1028 y414-461
OBS-009-009 | hero | measured | VERIFIED | Product frame: white-bezel tablet shape, soft shadow, 90 px below the CTA; fold cuts it at ~82% | 1000x645 at x460-1459 y552-1197, bezel ~13, outer radius ~58
OBS-009-010 | hero | observed | VERIFIED | Frame content is a painted dusk scene (orange robot on a flowery hill) in the same violet/pink palette as the page sky, so the screenshot echoes the hero | image-in-image
OBS-009-011 | hero | observed | VERIFIED | Portal UI card inside the frame is frosted over the painting; its text is 7-9 px so it works as texture, not message | card x521-917, radius ~24
OBS-009-012 | transition-1-2 | measured | VERIFIED | The sky never ends in an edge: painted teal-green mist climbs both lower corners and fades to the page grey | #283b42 y880, #55666d y940, #bcc1c5 y1000, #edefee y1040, #f5f5f5 y1080
OBS-009-013 | transition-1-2 | measured | VERIFIED | Frame bottom to intro H2 is 84 px and the layout narrows from 1000 px frame to a 600 px column | 1197 -> 1281, 1000 -> 600
OBS-009-014 | section-1 | measured | VERIFIED | Intro H2 is left-aligned serif, 3 lines, black, in the 600 px column | cap ~26 ('A' y2161-2186 in the next block), font ~37, pitch 36, x660-1260
OBS-009-015 | section-1 | measured | VERIFIED | Body copy: three paragraphs of 16 px sans at ~75 characters per line, near-black on #f5f5f5 | pitch 21.5-22, paragraph gaps ~12
OBS-009-016 | section-1 | measured | VERIFIED | Feature index of 9 items in two columns with 36 px solid circle icons (blue, green, orange, pink); the only chroma in the body besides buttons; "Personalize your portals" is listed twice | columns x660/x962, row pitch 63, icon #0961f7/#43c01a/#ff8718
OBS-009-017 | section-1 | observed | VERIFIED | Hand-drawn blue annotation "Latest feature release" with a curved arrow pointing at the last list item | at x900-1060 y960-1000 of tile t02
OBS-009-018 | global | measured | VERIFIED | Five dashed 1 px hairlines, 600 wide, are the only section dividers; space below each rule is 84-86 px, above 77-120 px | y2074, 4042, 5152, 5931, 6916; x660-1260
OBS-009-019 | section-2 | observed | VERIFIED | Four feature rows alternate card-left/text-right and text-left/card-right; the illustrative cards are rotated 1-4 degrees and overflow the 600 px column (x550-1400) | rows y2498-3922
OBS-009-020 | section-2 | observed | VERIFIED | Project-type stack: four white cards (Fixed-price, Hourly rate, Subscription, Milestone-based), ~1 degree tilt, soft shadow, 3D icon plus 14 px serif title each | stack 340x320 at x552-892, radius ~16
OBS-009-021 | section-2 | observed | VERIFIED | Type split: serif for section-level statements, bold sans 18-20 px for feature-level titles, 16 px sans body | feature title pitch 24
OBS-009-022 | section-2 | measured | VERIFIED | Vertical gaps between feature rows are tight: 73 (intro to first card), 67, 73, 55 px | card bottoms 2818/3187/3545 to next tops 2885/3260/3600
OBS-009-023 | section-2 | observed | VERIFIED | Subscriptions row: a "New Payment Received +4,500 EUR 10:02 AM" notification card sits on top of a list card (4 paid projects), both tilted | x1040-1375 y2885-3187
OBS-009-024 | section-2 | observed | VERIFIED | Contract row: sheet with signature field in a pale blue box and a blue "Sign Contract" pill, framed by a faint illustrated border, stacked template chips above | x1030-1400 y3600-3922
OBS-009-025 | section-3 | observed | VERIFIED | Payments block is a 2x2 grid with dashed hairlines (vertical at x959, horizontal at y4667); each cell a 48 px icon circle, bold title, 16 px body | cell width ~300, icons blue/green/pink/orange
OBS-009-026 | section-3 | observed | VERIFIED | Blue isometric 3D "Pay" key with vibration arcs, beside the line "Let your clients simply click and pay, easy as that."; the only 3D render on the page | key ~195x95 at x1095-1290 y4980-5075
OBS-009-027 | section-4 | observed | VERIFIED | Showcase strip: four themed portal screenshots fanned to the right, first fully visible (orange car scene), others peeking; white bezel and rounded corners | strip 600x260, x660-1260 y5572-5832, radius ~28
OBS-009-028 | section-5 | observed | VERIFIED | Five numbered steps with 36 px blue circles joined by a dashed vertical connector; titles bold 18, body 16 | circles x660-695, color #1457ee, step pitch 112-157
OBS-009-029 | section-6 | observed | VERIFIED | Pricing is one sentence ("as low as 1%") with a 74 px scalloped blue badge in serif numerals, plus a blockquote with a 3 px blue left rule comparing to 20% platform fees; no tiers | badge x660-735 y~7075
OBS-009-030 | section-7 | measured | VERIFIED | Founder memo: white paper card rotated ~-2 degrees with a grainy stacked-paper edge on left and bottom; 16 px body; handwritten "With love, Roman" plus avatar and "Maker of Portal" | ~650x640 at x630-1293 y7390-8030, radius ~14
OBS-009-031 | section-8 | measured | VERIFIED | Final CTA repeats the hero structure: glossy app icon, serif H2 (same ~52 px), 3-line paragraph, and a blue pill (the page's one saturated button) | icon 72 px, H2 cap 36, btn 140x48 #0960fe at x889-1029 y8513-8560
OBS-009-032 | footer | observed | VERIFIED | Footer is a personal note with cross-links (Droppable, App Stacks, here, Twitter), "With much love from Berlin, Germany", right-aligned Contact/Blog/Legal, copyright line | links 16 px, copyright 12 px y8851
OBS-009-033 | footer | observed | VERIFIED | A painted mountain (orange meadow, blue and pink ridges) rises from the bottom edge as a half-dome and is cropped by the page end; it bookends the hero sky | ~1250 px wide, y8920-9112
OBS-009-034 | global | measured | VERIFIED | Body column is 600 px (31% of 1920) with 660 px empty margins each side; background is one flat grey from y~1100 to the end | #f5f5f5, 69% horizontal whitespace
OBS-009-035 | global | observed | STRONG | Palette discipline: violet-pink sky, one UI blue (#0960fe to #1464f7), semantic icon hues (green, orange, pink), black on #f5f5f5 | 4 chroma families
OBS-009-036 | global | observed | VERIFIED | Copy voice is casual and indie: "rad as heck, I know!", "Smooth like butter", "Cherry on top", "buy yourself something nice" | body copy
OBS-009-037 | global | observed | VERIFIED | Visible copy errors: "Recieve reoccurring payments", "paid our to your linked bank account", "to you connected Stripe account" | steps, payments grid
OBS-009-038 | global | inferred | WEAK | Tilted, overlapping cards and the fanned strip suggest scroll or hover animation, but stills show only one frame; there is no logo wall or testimonial grid anywhere | motion NOT VERIFIED

## Critical read: Portal

Portal's page is a hero and a letter. The hero is the only place with a designed world: a violet dusk sky, a white-bezel tablet that contains a painted robot scene in the same palette, and mist that dissolves the whole thing into #f5f5f5 so the fold never lands on a seam. That is memorable and it feels expensive because three things agree: palette, painting and frame radius (~58 px).

Below it the page switches to a document. A 600 px column, serif H2s, 16 px paragraphs and dashed rules carry 7,000 px with no background change. The restraint is part of the charm and the personality (hand-written annotation, tilted paper founder memo, casual copy) is what holds attention, but rhythm is flat: every block is H2, paragraph, visual. The eye is led by chroma only in the icon circles and a blue button, and the paragraphs are long.

What is weak: the hero UI is unreadable at page scale (7-9 px), feature cards use 12-14 px type, copy has typos and a duplicated list item, there is no CTA for 7,400 px between hero and close, and there is no external proof (no logos, no numbers). What could go: the nine-item index (it repeats section 3 and 4), the second intro paragraph, and most of the long paragraphs. What is essential: the sky-to-mountain painting bookend, serif headlines, dashed rules, hand-drawn marks, the founder memo.

Attention is held by novelty of small objects (tilted cards, 3D key, signature) at ~900-1,100 px intervals, not by density or colour. Density peaks in the steps and payments grid; whitespace is spent on side margins, not between blocks. A strong lesson for the skill: a quiet, narrow page can feel premium if the hero is truly crafted and the rest has one disciplined device (the hairline).

---

# REF-010 Raycast (1920x16028, 16 tiles)

OBS-010-001 | nav | measured | VERIFIED | Floating bar with hairline border inset to the content container; logo plus wordmark left, nine centre items, Log in, and a light Download button | bar x358-1561 (1204) y16-91 (76), fill #0d0d0f on #08090b, button 116x36 #e0e0e0 at x1412-1528, items=9 plus Log in
OBS-010-002 | nav | inferred | STRONG | Bar sits 16 px from the top and is not full width, so it follows a floating-pill convention; it does not repeat in later tiles | no sticky evidence in capture
OBS-010-003 | global | measured | VERIFIED | One background colour from top to footer, near-black with a cool tint | #08090b sampled at y500, 1500, 6000, 9000, 11800, 13500, 15700
OBS-010-004 | hero | measured | VERIFIED | White two-line semibold headline, centred, line height about 1.0, overlapping the red slashes | cap=47 ('Y' y377-423), font ~64, pitch ~62-65, x724-1195 (472), rows y377-501
OBS-010-005 | hero | observed | VERIFIED | Four to five red diagonal slashes with dithered edges and blue-violet shadow halves sit behind the headline; thin diagonal hairline rays continue up to the right | slashes x~700-1230 y~220-730, peak #ee0029, mid #cd1536
OBS-010-006 | hero | measured | VERIFIED | Subhead 2 lines in white, 18 px, over the slashes | rows y533-549/554-570, x728-1191
OBS-010-007 | hero | measured | VERIFIED | Primary CTA is a light button with Apple glyph, a 12 px mono OS note and a "Install via Homebrew / Download V1" line below; secondary outlined pill "Introducing Raycast MCP ->" with red-tinted border | btn 174x35 at x873-1046 y784-818 (#e3e3e3), pill 224x32 at x848-1072 y922-954
OBS-010-008 | hero | observed | VERIFIED | At y=1080 there is 126 px of empty black below the MCP pill; no product visual in the first viewport (first screenshot starts y1515) | fold = void
OBS-010-009 | transition-1-2 | measured | VERIFIED | Void between the MCP pill and the next heading | 954 -> 1414 = 460 px of #08090b
OBS-010-010 | section-1 | measured | VERIFIED | Two-tone centred heading pair: white lead sentence + grey follow-up (#6c6d6f); small type | cap=14 ('T' y1407-1420), font ~20; repeated for "Don't repeat yourself.", "Built for professionals like you.", "Stay in the loop.", "Take the short way."
OBS-010-011 | section-1 | measured | VERIFIED | macOS desktop frame with 1 px hairline, menu bar (Finder File Edit...) and Clipboard History launcher window whose preview shows a coral #FF6363 swatch on a white card | frame 1204x737 at x358-1561 y1515-2252, launcher 748 wide x586-1334, radius ~16
OBS-010-012 | section-1 | observed | VERIFIED | Dock-style strip of five 54-56 px rounded icons with a tooltip "Clipboard History"; the selected icon is raised and lighter, reading as a feature switcher | y~2150-2220, x~800-1120
OBS-010-013 | section-2 | observed | STRONG | A keyboard-tile block (keys esc/1/2/3, tiles "Fast. Think in milliseconds.", "Ergonomic. Keyboard first.", "Personal. Your tools, your way.", "Reliable. 99.8% crash-free rate.") is captured at ~15-25% opacity: reveal not fired | x905-1530 y2560-3250
OBS-010-014 | section-2 | observed | VERIFIED | Alignment switches from centred to left for "It's not about saving time. It's about feeling like you're never wasting it." with a Download button | text x382, button 117x35 x382-498 y2956-2991
OBS-010-015 | section-3 | measured | VERIFIED | Carousel of four extension cards, brand-tinted (Linear indigo, Google Translate blue, Spotify green, Arc indigo/red); fourth card bleeds off the right edge; tabs Productivity/Engineering/Design/Writing top right | cards 360x535 at x358/774/1190/1606, pitch 416, gap 56, radius ~16; tabs x1186-1561
OBS-010-016 | section-3 | observed | VERIFIED | Card anatomy: 40 px brand tile + name + chevron button, 15 px white description, hairline, 300 px art area with brand-specific demo (rings, translated lines, album art + player, Arc logo) | ecosystem proof via third-party brands
OBS-010-017 | section-3 | measured | VERIFIED | Header row and control row respect the 358/1561 container edges: heading left, tabs right; "Browse thousands more ->" left, 56 px round arrow buttons right | arrows x1434-1562 y~4250-4305
OBS-010-018 | transition-3-4 | measured | VERIFIED | Largest void on the page between "Browse thousands more" and the AI eyebrow | 4278 -> 4791 = 513 px
OBS-010-019 | section-4 | measured | VERIFIED | AI chapter opens with a red mono eyebrow "AI AGENT" (12 px, letterspaced), an H2 "Meet your new virtual assistant" and a grey 17 px two-line sub; the only section with an eyebrow | H2 cap=24 (M y4810-4833), font ~33; eyebrow x926-991 y4786-4794
OBS-010-020 | section-4 | measured | VERIFIED | AI chat window with traffic-light controls and a fading transcript, then two half cards: "Quick AI" (typed prompt, suggestion list fading by mask) and "AI Extensions" (empty dark panel) | window 1018x533 x451-1469 y4970-5503; cards 470x511 at x451-945 and x976-1469 y5535-6046, radius ~20
OBS-010-021 | section-4 | observed | VERIFIED | Card text is left aligned with 24 px padding: 16 px white title, 15 px grey description, "AI Chat / Quick AI / AI Extensions" as a one-wide-plus-two-half bento | text x474
OBS-010-022 | section-5 | observed | VERIFIED | Testimonial selector of three well-known people with fade at both edges; the active card (Guillermo Rauch, CEO, Vercel) is boxed with glow; below: mono labels "Favorite Feature:" and "Top Extension:" with chips and a 22 px quote whose middle phrase is white and the rest grey | active card x793-1127 y~6668-6765; quote x1009; hairline fading at both ends y6861
OBS-010-023 | section-5 | observed | VERIFIED | Vertical hairline at x960 splits the detail panel; a large grey opening quote mark sits at x980 | y~6958-7180
OBS-010-024 | section-6 | observed | VERIFIED | "Don't repeat yourself." bento: full-width Snippets card with blue/cyan slash image and a chat mock ("Sure, here you go:", Send button); below two half cards: Quicklinks (search mock) and Hotkeys (keycaps option + command + L) | Snippets 1204x216 x358-1561 y7720-7936; half cards x358-939 and x981-1561, y7978-8320; keycaps ~110x105
OBS-010-025 | section-7 | measured | VERIFIED | "What else can Raycast do? It can take notes. Track your flights. Convert anything..." is a 24 px paragraph with a white first sentence and progressively dimmer remainder; right: a notes mock over red slashes | text x382-780, cap=17 ('W' y8778-8794), mock x992-1403 y8777-9147
OBS-010-026 | section-8 | observed | VERIFIED | Two community cards (Slack 37k members, X/Twitter 90k followers) with mono counts and "Join ->"/"Follow ->"; giant red slashes resurface behind them, making the fifth appearance of the motif (hero, notes, community, footer, snippets in blue) | cards x511-939 and x981-1409, y9660-9825; slashes x900-1300 y9600-10190
OBS-010-027 | section-8 | measured | VERIFIED | YouTube thumbnail strip: five 16:9-ish thumbs with faded ends, captions 15 px, then "Check out our YouTube channel..." and a YouTube link | thumb 230x128 at x575-805, pitch 270, y9994-10123
OBS-010-028 | section-9 | measured | VERIFIED | Developer section sits on a visible blueprint grid: vertical rules and 356 px modules, six cells labelled FIG_01-FIG_06 with isometric linework (blue #4888ff-#5088ff fills), "Build the perfect tools." in light/regular weight | rules at x427/782/1138/1494; title cap=41 ('B' y10780-10820), font ~56, pitch 66; grid y~10570-13300
OBS-010-029 | section-9 | observed | VERIFIED | The developer block switches body copy to 14 px monospace in grey and uses 24 px white sans titles ("Cross-platform", "Built-in UI", "Batteries included", "Publish to the Store"), corner arrows, "Read the docs" / "Get started" links | different language from consumer sections
OBS-010-030 | section-9 | observed | VERIFIED | Cells alternate text position (bottom-right, bottom-centre, bottom-left, bottom-right) against illustrations (retro Mac, toggle buttons, battery charger, floppy disk): a checkerboard with nostalgic hardware metaphors | FIG_02-FIG_06
OBS-010-031 | section-10 | measured | VERIFIED | Closing keyboard graphic is lit by a radial vignette so C, V, B and Cmd are brightest (copy/paste); "Take the short way. Download and use Raycast for free." and a repeat of the hero Download button | keyboard x~220-1680 y13610-14240; btn 174x35 x873-1046 y14429-14465
OBS-010-032 | footer | measured | VERIFIED | Red slashes rise from y~14790 and are overlapped by the translucent footer starting at a hairline; six link columns (65 links, counted), headings white, links #9a9a9c | line y14952; columns x453/631/810/989/1167/1346 (pitch ~179), link pitch 37
OBS-010-033 | footer | observed | VERIFIED | Newsletter row: label left, input and #bfbfbf Subscribe button right, 12 px legal microcopy; page ends at 16028 | input x1038-1313, btn 138x42, y~15830-15930
OBS-010-034 | global | measured | VERIFIED | At least three container widths: 1204 (nav, extensions, bento, community), 1018 (AI window), 1067 (developer grid); carousels bleed past the right edge | x358-1561 / x451-1469 / x427-1494
OBS-010-035 | global | observed | VERIFIED | Type scale: 64 hero, 56 developer title, 33 AI H2, 24 notes and feature titles, 20 section leads, 18/15-16 body, 14 mono, 12 mono eyebrow; most section titles are 20-24 px | hero and dev title are outliers
OBS-010-036 | global | measured | VERIFIED | Colour is only inside images: red slashes, brand-tinted cards, blue linework; UI is #08090b, white, #6c6d6f, #9a9a9c and a #e0e0e0 button | monochrome chrome
OBS-010-037 | global | observed | STRONG | Several blocks appear dim or empty (keyboard tiles, AI Extensions panel, bottom of notes mock): reveal or lazy states caught mid-flight | not necessarily the live look
OBS-010-038 | global | measured | VERIFIED | Voids between blocks run 258-518 px (460, 513, 427, 455, 467, 273, 258), so roughly a third of the 16,028 px is empty black | gaps measured from tile offsets

## Critical read: Raycast

Raycast is a dark, quiet page where the brand is a colour that only exists inside pictures. The hero is a 64 px headline over red slashes with one light button; everything chromatic after that (extension cards, notes, community, footer) is either a product image or a recurrence of the slash. The effect is expensive because chrome is monochrome and borders are hairlines: nothing competes with the imagery.

Attention is held by alternating a small centred two-tone heading with a big framed visual, by recurring red, and by tactile product UI (typed carets, keycaps, a lit keyboard). The page ends on the keyboard that closes the "shortcut" idea, which is the strongest piece of narrative design. The developer blueprint grid is a deliberate second visual language, and it works because it speaks to a different reader.

Weaknesses: most H2s are 20-33 px against a 64 px hero, so mid-page hierarchy is thin and the headings are easy to skip; grey #6c6d6f on #08090b is low contrast for body copy; about a third of the page is empty, which could read as luxury or as slow scrolling; some blocks are captured dim or empty, so if those states are live the page loses a key feature explainer. The hero has no product above the fold. The developer block is mono and small and feels like a different site.

What could go without harm: the second Download button block, footer link volume, the YouTube strip, two of six FIG cells. What is essential: slashes, keyboard imagery, launcher window as product, two-tone headings. Density peaks at the AI window plus bento (y4970-6050) and the developer grid; whitespace is spent between blocks, not inside them. The transferable lesson: colour scarcity plus real product UI beats decoration, provided the empty states are designed.

---

# REF-013 Bevel (1920x13964, 14 tiles)

OBS-013-001 | nav | measured | VERIFIED | Floating pill nav, translucent white over the sky: black "b" mark + "Bevel" wordmark, About, Login, and a black "Download App" pill | pill 472x54 x724-1196 y16-70, fill ~#f2f7fd/#eff6ff, button 145x37 #18181c x1043-1187 y24-61
OBS-013-002 | hero | measured | VERIFIED | The hero is a rounded card inset 8 px from the viewport on all sides: cloud sky #dbeaff fading to cream #f8f3ed with an iridescent horizontal streak | card x8-1912 y8-1100 (1904x1092), radius ~30, streak y~480-900
OBS-013-003 | hero | measured | VERIFIED | Headline bold near-black, two lines, tight tracking, line height about 1.0 | cap=58 ('Y' y114-172), font ~80, pitch 80, x668-1254 (588), colour #191a1e
OBS-013-004 | hero | measured | VERIFIED | Subhead two lines in semibold grey | font ~25, pitch 32, width ~585, rows y285-340
OBS-013-005 | hero | measured | VERIFIED | Black App Store badge is the highest-contrast element on a pastel hero, with "4.8 / 64.7k ratings globally" and five stars directly beneath | badge 160x52 x880-1039 y383-434, rating line y461 at ~13 px
OBS-013-006 | hero | observed | VERIFIED | Product composite: iPhone rotated ~5 degrees with a watch overlapping in front, a blood-insight card with violet gradient border and a "7.6 years younger" chart card, both tilted; QR "Download for iOS" tile bottom right | QR tile ~224x80 at x1680-1904 y984-1064
OBS-013-007 | hero | inferred | STRONG | The phone bottom masks into the cream base so the product dissolves around the fold | fade y~900-1100; fold 1080
OBS-013-008 | hero | observed | VERIFIED | The iridescent streak (blue, teal, magenta, yellow, motion-blurred) is the only saturated colour band and sits directly behind the phone; the headline stays on pale cloud | y~480-900, full width
OBS-013-009 | transition-1-2 | measured | VERIFIED | Rounded hero bottom is visible, then white page begins; the hero is a discrete card, not full bleed | hero ends 1100, "Works with" text at 1188 (gap ~88)
OBS-013-010 | section-1 | measured | VERIFIED | "Works with" row: label ~22 px and five monochrome black logos (Apple Watch, Oura, Garmin, Amazfit, Google Health) | logos ~24-26 px tall, span x620-1300, y1250-1270
OBS-013-011 | section-2 | observed | VERIFIED | Two grey laurel badges ("Apple Watch Spotlight", "New and Noteworthy") sit directly above the section headline | ~160x60 each, y1430-1480, 160 px below the logo row
OBS-013-012 | section-2 | measured | VERIFIED | H2 "Join over 2.5 million members on their health journey": bold, 2 lines, black, number-led | cap ~45, font ~62-64, pitch 64, x528-1393 (866), rows y1524-1648
OBS-013-013 | section-2 | observed | VERIFIED | UGC story strip: six visible Instagram-story tiles with app widgets over real photos; outer tiles faded by a mask, bleeding off the 1440 container | tile 236x420 at x487-723, pitch 268, gap 32, radius ~20, y1726-2146
OBS-013-014 | section-3 | measured | VERIFIED | "Start the day with confidence" at 64 px with a 24 px semibold sub, then three pastel cards each with a phone cropped at the bottom edge | cards 459 wide at x240/731/1221, gap 32, top y2561, radius ~28
OBS-013-015 | section-3 | measured | VERIFIED | Card fill #e5ecf6 with a tint per card (peach at bottom of Strain, lavender Sleep, green Recovery); titles 40 px semibold, 24 px grey body, phone ~337 px wide plus overlapping info cards ("Daytime HR 45 bpm", "Resting HRV 85 ms") | title cap=29 ('Strain' y2613-2642)
OBS-013-016 | section-3 | measured | VERIFIED | Ragged row: Recovery card is 31 px taller than Strain and Sleep because its copy runs four lines | bottoms y3324 / 3324 / 3355
OBS-013-017 | section-4 | measured | VERIFIED | "Understand what you eat" card: text left, a dense nutrition UI collage (food sliders, barcode photo, kcal slider, macro dots, nutrient bars) cropped at the card's right edge | card 1440x689 x240-1680 y3387-4076, gradient #e6eaf6 -> #cfc6fa, title at x320
OBS-013-018 | section-4 | measured | VERIFIED | "Connect your health records" mirrors the layout: phone left, concentric arcs with eight floating app-icon tiles, text right; teal-blue gradient | card 1440x687 y4108-4795, text x1217, tiles 64-110 px
OBS-013-019 | transition-4-5 | measured | VERIFIED | Hard white-to-charcoal edge at y4956; the dark chapter is the only full-bleed colour inversion and fills a quarter of the page | #18171c, y4956-8425 = 3,469 px (25%)
OBS-013-020 | section-5 | observed | VERIFIED | Dark intro: three 140 px 3D coach orbs (Commander red, Friend blue/violet selected, Guardian orange with halo) with pill labels, and a two-tone heading: grey "Go deeper with" over white "Bevel Intelligence" | heading 64 px, grey #8f8f94, orbs top y~5120
OBS-013-021 | section-5 | measured | VERIFIED | Four identical stacked cards ("Get answers from your data", "Proactive check-ins", "Finds sources you can trust", "Personalized training plans"), each a #e5ecf6 base with one radial colour blob (violet, peach, pink, teal) at bottom, and left-aligned title (~60 px) plus 24 px sub at x320 | 1440x620 at x240-1680, tops y5645/6297/6949/7601, gap 32, radius ~28
OBS-013-022 | section-5 | inferred | STRONG | The right half of every dark-section card (~720x620) is empty in the capture, so demo visuals did not render (lazy or reveal) | 4 cards x ~720 px blank
OBS-013-023 | transition-5-6 | measured | VERIFIED | Dark padding after the last card is 204 px, then white; the opening padding before the orbs is ~164 px | last card bottom 8221, dark ends 8425
OBS-013-024 | section-6 | observed | VERIFIED | "And that's not all": left accordion with an active card (white gradient top, spinner ring) and three collapsed cards inset 22 px with grey titles and arrow circles; one phone on the right | active x363-944 y8777-8903, collapsed x385-922; phone x1167-1489 y8597-9270
OBS-013-025 | section-6 | measured | VERIFIED | A hard black ellipse shadow sits under the phone, heavier than any other shadow on the page | ~400x40 at y~9250-9300
OBS-013-026 | section-7 | measured | VERIFIED | "Built for privacy" card: dark green gradient with green corner glow, embossed padlock (~550x700) behind centred 64 px white text and a grey 24 px sub; the lock bleeds beyond the card edges | card 1440x650 x240-1680 y9604-10254, #1b2f2d -> #215244
OBS-013-027 | section-8 | observed | VERIFIED | Photo mosaic: fourteen portrait tiles (outdoor sport and lifestyle) in eight columns forming an arch around "Crafted with Care Loved Everywhere"; warm natural photography against the cool pastel UI | tiles 151 wide, gap 16, heights 165-355, radius ~24, y10632-11162
OBS-013-028 | section-8 | measured | VERIFIED | Review carousel: cards with orange stars, bold title, grey author line and a semibold body; the reviews are in Spanish | cards 384x404 at x321/737/1153/1569, gap 32, fill #dce2eb, radius ~28, y11421-11825
OBS-013-029 | section-9 | measured | VERIFIED | "Ready When You Are" at 64 px, 24 px sub, repeat of the App Store badge, then a flat-lay of eight real objects (bottle, sunglasses, energy gel, AirPods, phone, keys, watch, cap) with soft shadows; outer objects are cut by the viewport edges and the phone is centred | badge 160x52 y12355; flat-lay y12390-13160, phone 273 px wide x823-1097
OBS-013-030 | footer | observed | VERIFIED | Footer: logo and "© Finerpoint, Inc. 2026" left, four link columns (Company, Product, Company, Legal: "Company" appears twice), 18 px semibold black links, five social icons, HIPAA and SOC 2 badges | columns x731/924/1181/1447, badges x1580-1680 y~13763
OBS-013-031 | footer | measured | VERIFIED | 360 px of white between the flat-lay and the footer content | flat-lay bottom 13160 -> footer top 13520
OBS-013-032 | global | measured | VERIFIED | One container: 1440 (x240-1680) for hero-adjacent cards, bento, dark cards, privacy and footer; text blocks centred at 600-870 | margin 240 each side
OBS-013-033 | global | observed | STRONG | Typography is a single bold grotesque: headlines 700 with tight tracking at 64-80 px and line height ~1.0; all supporting text is 24 px at ~600 weight in grey | scale 80/64/60/40/24/22/17/13
OBS-013-034 | global | observed | VERIFIED | Palette: white, charcoal #18171c, pastel #e5ecf6 surfaces with one rotating accent blob per card, black buttons, orange stars as the only warm functional colour | pastel violet #cfc6fa, teal, peach, pink
OBS-013-035 | global | observed | STRONG | Radius system: ~30 hero, ~28 cards (bento, dark, reviews, privacy), ~24 mosaic, ~20 story tiles, full pills; cards have no borders and no shadows | +-4 px
OBS-013-036 | global | inferred | STRONG | Pacing: light feature cards, then a 25% dark AI chapter, then light accordion and a dark-green privacy card, so colour inversion happens twice | y4956-8425 and y9604-10254
OBS-013-037 | global | observed | VERIFIED | The download action appears four times (nav, hero badge, hero QR tile, closing badge) with no mid-page CTA between y1100 and y12355 | CTA count 4
OBS-013-038 | global | inferred | WEAK | Tilted phone and floating cards, the story strip and the accordion suggest scroll or hover animation; stills cannot confirm | motion NOT VERIFIED

## Critical read: Bevel

Bevel is the most conventional of the three and the most polished consumer page. A bright cloud hero card with a rainbow streak gives the headline room; the black App Store badge with a rating beneath is the clear focal action; the phone and watch composite is angled so it reads as a product rather than a screenshot.

The body is built from one container (1440) and one radius (~28): three pastel metric cards, two large bento cards, then a charcoal AI chapter of four identical 620 px cards. This repetition is what feels expensive: nothing shifts, only the accent blob colour rotates. Pacing relies on the colour inversion at y4956 and the dark-green privacy card; type is 64 px bold everywhere, so rhythm comes from containers, not type. The page closes with a flat-lay of real objects with the app at the centre, a genuinely memorable idea that humanises a health data product.

Weaknesses: the supporting copy is 24 px at weight ~600 in grey, which feels heavy and competes with titles; in the capture the four AI cards are half empty and the dark chapter reads as 3,469 px of repeated text blocks; the metric row has ragged bottoms; shadow language is inconsistent (flat cards, hard black ellipse under one phone); Spanish reviews and a doubled "Company" column look unreviewed; and there is no mid-page CTA.

Removable: the QR tile, one of the AI cards, the laurel row. Essential: inset sky hero, pastel 1440 cards, bold tight type, dark AI chapter, real-object flat-lay. Density peaks in the nutrition collage; whitespace is spent above the footer and flanking the narrow text blocks. Attention is held by alternating the card colour, phone crops and a photographic pause (mosaic) before the reviews.

---

# Batch cross-reference

## Shared patterns

1. All three open with a centred text stack, one primary CTA and an atmospheric hero visual in the first 1,100 px (Portal sky OBS-009-003/008, Raycast slashes OBS-010-004/005/007, Bevel cloud streak OBS-013-002/003/008).
2. Display type is set at line height ~0.92-1.0 with negative tracking at 52-80 px (OBS-009-005, OBS-010-004, OBS-013-003).
3. Each page ends by echoing a hero element and repeating the primary CTA (Portal OBS-009-031/033, Raycast OBS-010-031, Bevel OBS-013-029).
4. Cropped or bleeding strips signal carousels in all three (OBS-009-027, OBS-010-015/027, OBS-013-013/028).
5. Chroma is concentrated (OBS-009-035, OBS-010-036, OBS-013-034).

## Contrasts

| Axis | Portal | Raycast | Bevel |
|---|---|---|---|
| Content width | 600 text column (OBS-009-034) | 1204 container, 1018 and 1067 inner (OBS-010-034) | 1440 (OBS-013-032) |
| Mode | light after sky hero | dark whole page (OBS-010-003) | white with 25% dark chapter (OBS-013-019) |
| Section titles | 37 px serif | 20-33 px two-tone (OBS-010-035) | 64 px bold (OBS-013-033) |
| Separation | dashed rules (OBS-009-018) | voids + hairlines (OBS-010-038) | colour inversion and cards (OBS-013-019/021) |
| Proof | founder letter, price (OBS-009-029/030) | named people, counts (OBS-010-022/026) | counts, UGC, reviews, badges (OBS-013-011/012/013/028) |
| Copy density | very high | low | medium |

## Outliers

- Portal: a 600 px column on 1920 and a founder memo as the only trust device (OBS-009-030).
- Raycast: a second visual language for developers (OBS-010-028/029) and 260-520 px voids (OBS-010-038).
- Bevel: photographic flat-lay close with real objects (OBS-013-029) and an inset rounded hero (OBS-013-002).

## Candidate principles

| # | Principle | Support | Label |
|---|---|---|---|
| 1 | Confine chroma: spend colour in one place (hero sky, imagery, or one blob per card) and keep UI chrome neutral so one hue becomes the brand. | OBS-009-035, OBS-010-036, OBS-013-034 | universal |
| 2 | Decide the hero's lower edge on purpose: dissolve it into the next section (mist, mask fade) or contain it as a rounded card; avoid an accidental cut at the fold. | OBS-009-012, OBS-013-002, OBS-013-007, OBS-010-008 | universal |
| 3 | Fix one container width and one card radius for all feature cards; rotate accent colour, not geometry. | OBS-013-032, OBS-013-035, OBS-010-034, OBS-009-034 | universal |
| 4 | Set display type at 52-80 px with line height ~1.0 and negative tracking; keep it to two lines. | OBS-009-005, OBS-010-004, OBS-013-003 | universal |
| 5 | Choose heading scale by audience: small two-tone headings for technical/dark pages, 64 px bold repeats for consumer pages. | OBS-010-010, OBS-010-035, OBS-013-012, OBS-013-033 | contextual |
| 6 | Use one separation device per page (hairline rule, colour inversion or void) and keep it consistent. | OBS-009-018, OBS-013-019, OBS-010-038 | universal |
| 7 | Show product as stylised objects (tilted, overlapped, cropped by the card edge, framed by glow) instead of full screenshots. | OBS-009-019, OBS-013-015, OBS-010-011 | contextual |
| 8 | Use one colour-inverted chapter to give the longest or most valuable feature block its own pacing break. | OBS-013-019, OBS-013-036, OBS-010-019 | contextual |
| 9 | Echo a hero motif at the page's end (bookend) and repeat the primary CTA there. | OBS-009-033, OBS-010-026, OBS-010-031, OBS-013-029 | universal |
| 10 | Replace missing external proof with a human artefact (founder letter, plain-language pricing) and add counts or names as the product matures. | OBS-009-029, OBS-009-030, OBS-010-022, OBS-013-012 | contextual |
| 11 | On dark pages, pair a white lead sentence with a grey follow-up as the default heading unit. | OBS-010-010, OBS-013-020 | contextual |
| 12 | Design the pre-reveal state: every scroll- or lazy-revealed visual needs a legible layout without its art (empty halves and dim blocks read as broken in captures). | OBS-010-013, OBS-010-020, OBS-013-022 | universal |
| 13 | Give a second audience (developers) its own visual language (grid, mono, linework) inside the same page. | OBS-010-028, OBS-010-029 | contextual |
| 14 | Use hand-drawn marks and tilted paper cards to humanise a text-heavy page. | OBS-009-017, OBS-009-030 | brand-specific |

Not checked: motion, hover states, sticky behaviour, responsive behaviour, exact font families, contrast ratios, any text smaller than ~11 px.
