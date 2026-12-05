# A6 batch: concepts and hero shots, REF-019 to REF-033

Evidence words follow research/schema/reference-record.md. Pixel values are measured with PIL on the ORIGINAL file (hex sampled, JPEG ±3). Almost all images here are design concepts on a canvas or mockup, so sizes are artboard px; "@1440" means normalized to a 1440-wide frame and is WEAK. Live captures (REF-022, REF-023) are DPR 1 viewport px (STRONG). Motion is never VERIFIED from a still. No font family is named as fact.

Designs: Gabrun = REF-019/020/030 (one design, three presentations). CentryAI = REF-024/025/026 (one design, hero + two portrait crops). 11 unique designs in 15 files.

---

## REF-019 Gabrun long concept (1024 x 3771, 4 tiles)

### Observation log

OBS-019-001 | global | measured | VERIFIED | Artboard is a Dribbble-style presentation: grey canvas #d8dce0, white page frame x51-973 (922 wide, radius ~22), page bg #fefdff; hero panel inset 16 px inside the frame | frame=922, inset=16
OBS-019-002 | hero | measured | VERIFIED | Hero panel x67-957, y67-692 (890x625, ratio 1.42, radius ~14); gradient runs LIGHT at top (#d3e7f9) to deep at bottom (#4179db), mid #7ab7f2; soft diagonal light beams fan from top centre | 625 tall = 976 @1440 (WEAK)
OBS-019-003 | hero | measured | VERIFIED | Headline 2 lines white, M cap 32 px (y220-252) => ~46 px font, line pitch 57 (LH ~1.25), width 652 (73% of panel); medium weight, normal-to-tight tracking | cap=32, lh=57, w=652; ~71 px @1440 (WEAK)
OBS-019-004 | hero | measured | VERIFIED | White headline sits on bg #b4d7f5 / #9fccf4 => contrast 1.5:1 and 1.7:1; fails even the 3:1 large-text floor. Eyebrow chip text #bad2e3 is 1.5:1 on the glow | cr=1.5-1.7
OBS-019-005 | hero | observed | VERIFIED | Line 2 ends "with [logo disc] Gabrun": the brand mark is set inline as a word-sized glyph in the headline | disc ~50 px
OBS-019-006 | hero | observed | VERIFIED | Email capture = frosted glass pill (~370x51) with a black glossy inner button "Get Started" carrying a cursor-in-ring icon; with the black "Menu" pill it is the only dark mass in the hero | pill ~370x51
OBS-019-007 | nav | observed | VERIFIED | Nav is minimal: logo disc + ghost-white "Gabrun" left (low contrast), single black "Menu" pill right; no link row | items=1
OBS-019-008 | hero | observed | VERIFIED | Three stacks of white glass UI cards sit at the bottom and are cropped by the panel edge; the lower card of each stack gets more translucent downward until it dissolves into the blue | cards cut at y692
OBS-019-009 | hero | observed | VERIFIED | Faint vertical grid lines behind the email pill and two ghost tilted card silhouettes at the left and right panel edges; both read at <10% contrast | decor only
OBS-019-010 | transition-1-2 | measured | VERIFIED | Gap hero bottom (692) to "Trusted by" heading (752) is 60 px; blue panel ends hard against white, no overlap | gap=60
OBS-019-011 | section-1 | measured | VERIFIED | "Trusted By More Than +10,000 Users": T cap 26 => ~37 px; "+10,000" in blue #1f5fd5; below, a row of frosted pill chips y836-874 with real third-party marks (PayPal, Notion, slack, loom, monday.com, afterpay) clipped at both edges | cap=26, row h=38
OBS-019-012 | section-1 | inferred | STRONG | The logo row is brand borrowing (placeholder marks of famous companies), not customer proof; the clipped ends imply a marquee | none
OBS-019-013 | section-2 | measured | VERIFIED | Every section opens with the same trio: eyebrow chip (icon + label, ~22 high) > H2 two lines, cap ~27-28, line pitch 48 (LH ~1.2) with ONE phrase in blue #2464d6 > grey 2-line body; repeated 4x ("Easy to Use", "Payment Faster", "Payment Secure", "Payment Speed") | h2 ~40 px; ~62 px @1440 (WEAK)
OBS-019-014 | global | measured | VERIFIED | Hierarchy is flat: hero headline cap 32 vs H2 cap 27-28 = 1.18x. The hero wins by colour field, not by size | ratio=1.18
OBS-019-015 | section-2 | observed | VERIFIED | Audience selector: segmented chip row (Start-ups / Freelancers / Enterprises) above a 3-card stack; the selected centre card is raised, blue-gradient filled with a light ray, and overlaps clipped white ghost cards at left and right | stack y1168-1468
OBS-019-016 | section-3 | observed | VERIFIED | Rewards section: H2 + 2-line grey body, then ONE large glass invoice card (~510x275) with card/bank toggles, number fields and a full-width blue "Pay Invoice" bar; hairline circuit-like connectors run from the card to the page edges | card y1752-2027
OBS-019-017 | section-4 | observed | VERIFIED | Security diagram: centred balance card with four floating avatar chips (3D avatars, $40,00 in red or green) joined by thin orthogonal lines; the red and green chips carry the same value, i.e. placeholder data | diagram y2326-2574
OBS-019-018 | section-5 | observed | VERIFIED | Only left-aligned section: H2 "Collect All Payments Within Minutes" left, tall payment card plus "Payment Successfully" toast card right, 4-chip benefit row bottom-left; every other section is centred | split ~45/55
OBS-019-019 | section-6 | measured | VERIFIED | Final CTA band x66-958, y3131-3434 (892x303, radius ~16) repeats hero DNA (rays, ghost cards, email pill) with "Start Accepting Payments in Just 4 Minutes"; gradient #b1d6f7 (top) to #62a8ef (mid) to #3795f0 (bottom), lighter and less deep than the hero's #4179db base | band 303 tall
OBS-019-020 | footer | observed | VERIFIED | Footer: 4 columns (blurb + big logo | Home | Company | Social), grey 12 px links, black circular social buttons, then a framed copyright pill; footer is a page-bottom plate inside the frame, not a full-bleed bar | links ~#838588
OBS-019-021 | global | measured | VERIFIED | Vertical gaps: hero to logo 60, logo to next chip 78, card stack to chip 68, invoice to chip 94, diagram to chip 83, collect to CTA 51 => 51-94 px (80-147 @1440, WEAK); even, medium, no big pauses | gap 51-94
OBS-019-022 | global | measured | STRONG | Body copy ~12 px at artboard (~19 @1440) in #84868a on #fefdff = 3.6:1; very small and light grey; invoice sub-labels #a9abad = 2.3:1 | cr=2.3-3.6
OBS-019-023 | global | measured | VERIFIED | Colour budget: blue-hue pixels (H190-235, S>30%) are 19% of the page frame but 56% of the hero panel; everything below the hero is near-white with blue only on one phrase per H2, icons and the selected card | 19% vs 56%
OBS-019-024 | global | measured | VERIFIED | One hue: accent #2464d6 (H218 S83 V84), dark ink #121212, page #fefdff; green and red appear only in micro status chips | 1 hue
OBS-019-025 | global | observed | VERIFIED | Surface recipe repeated everywhere: white tile, 1-2 px inner light stroke, second outer stroke, long soft blue-grey shadow, radius ~16-24; chips and pills use the same recipe at small scale | one recipe
OBS-019-026 | global | observed | VERIFIED | Copy is template residue: "Runway protects your money" inside a Gabrun page, "has a a passion", "Your purpose Plan", "Welcome back" micro labels at ~6 px; the same PayPal payment card is reused in hero and section 5 | placeholder
OBS-019-027 | global | observed | VERIFIED | There is no real product screenshot: all "product" is invented HTML-like cards with round numbers ($3,050.00, $99, 24K+); no testimonial, pricing, FAQ or integration section exists despite a plan card ($99 Developer) in the hero | no proof
OBS-019-028 | global | inferred | STRONG | Centre axis rules the page (hero, trust, H2s, diagrams); the single split section (OBS-019-018) is the relief valve | symmetry
OBS-019-029 | section-1 | inferred | WEAK | Chip marquee and the raised centre card suggest horizontal motion or tab switching; not provable from a still | motion clue
OBS-019-030 | global | measured | STRONG | Aspect: page 922 wide x ~3670 tall = 6 hero-heights; concept compresses a full landing narrative into 7 blocks | 7 blocks

### Critical read (about 220 words)

Gabrun is a controlled exercise in one material: white frosted glass floating over a blue field. It is memorable because the hero panel is saturated and everything after it exhales to near white, so the page has a clear peak and a clear release. The lower cards that melt into the blue at the hero edge are the best move on the page: depth by dissolve, and a natural invitation to scroll. The raised centre card repeats that depth idea inside the white body, so the language stays consistent.

It feels expensive from restraint: one hue, one surface recipe, even spacing, soft long shadows, generous radii. It is also generic in exactly that way. Every block could belong to any fintech; the invented numbers and borrowed logos prove nothing, and the copy contains leftover names and typos. The hierarchy is too flat (hero headline only 1.18x an H2), the white headline is 1.5 to 1.7:1 on its sky, and body grey sits around 3.6:1, so the airy look is bought with legibility. The ghost nav (white wordmark at near-zero contrast, one "Menu" pill) is trend-driven.

Removable without harm: grid lines, ghost tilted cards, circuit connectors, the eyebrow chips on at least two sections, one of the two PayPal card instances. Essential: the blue hero to white release, the dissolving card stack, the single-hue discipline.

---

## REF-020 Gabrun perspective mockup (1152 x 2048, 2 tiles)

### Observation log

OBS-020-001 | global | measured | VERIFIED | Canvas is pure white #ffffff; the REF-019 artboard is rotated about -0.8 to -0.9 degrees (left edge x259 at y20 to x231 at y2040; top edge y4 at x270 to y14 at x920), artboard width 671 px at top and bottom = 0.655x of REF-019; a pure rotation, no keystone | scale 0.655
OBS-020-002 | global | observed | VERIFIED | Grey canvas #d8dcde and frame geometry match REF-019 (#d8dce0), so this is the same export dropped into a mockup, not a re-design | same file lineage
OBS-020-003 | global | measured | VERIFIED | Content covers hero down to the "Collect All Payments" chip row (REF-019 y~3040); the final CTA band, the footer and the rest of the canvas are absent; the image cuts mid-section at y2048 | cut at ~81% of design
OBS-020-004 | global | observed | VERIFIED | Resampling blur: body copy, chips, card micro labels are unreadable at 0.655x with rotation; only H1/H2 (cap ~21 px) and blue fills survive | legible: headings only
OBS-020-005 | hero | observed | VERIFIED | Hero panel keeps proportions and gradient; headline still reads, but the eyebrow chip, logo wordmark and email placeholder vanish into the blue | contrast loss
OBS-020-006 | section-2 | observed | VERIFIED | The raised blue "Freelancers" card still reads clearly at this scale while its grey neighbours dissolve; selection state survives downscale because it is a value jump | survives
OBS-020-007 | global | observed | STRONG | Presentation style: white void, no vignette, slight tilt = "paper on desk" Behance habit; REF-030 shows the same design on a grey vignette and REF-019 on flat grey: three presentation skins | 3 skins
OBS-020-008 | global | measured | VERIFIED | Blue-hue share of the visible artboard is small (hero only) so at thumbnail size the page reads white with one blue slab on top | blue ~ 1/6
OBS-020-009 | transition-1-2 | observed | VERIFIED | Cut edge at the bottom leaves an invoice-card top half and a "Payment Successfully" card bottom visible: implied continuation, no end state | cliffhanger
OBS-020-010 | global | observed | VERIFIED | No browser chrome and no device frame; only the white page card with rounded corners (radius ~15 at this scale) | no chrome
OBS-020-011 | global | inferred | STRONG | Mock rotation and downsample are the only changes; any claim about spacing must be read from REF-019 | no new data
OBS-020-012 | global | observed | VERIFIED | Left and right artboard edges both shift left by 28 px over 2020 px while the width stays 671 px: rotation only, no perspective keystone despite the file name | rotation only

### Critical read (about 120 words)

REF-020 adds nothing to the design that REF-019 does not already hold; it adds presentation context. The tilt and white void are a pitch device that makes a flat export feel like an object. Its value for the research is negative evidence: at 0.655x the page loses every micro detail (chips, labels, body copy) and survives only through headings and large value jumps. That tells us which parts of Gabrun carry the identity (blue slab, raised centre card, big black headings) and which are texture. It also cuts the CTA and footer, so anyone judging the design from this image alone would miss the closing band. Treat it as a thumbnail test, not a layout source.

---

## REF-030 Gabrun hero (1200 x 900)

### Observation log

OBS-030-001 | global | measured | VERIFIED | 4:3 Dribbble shot: canvas vertical gradient #d9dde0 (top) to #a8b6c2 (bottom); white frame x60-1140, y66-834 (1080x768, radius ~26); hero panel x78-1122, y84-816 (1044x732, radius ~16) | frame inset 18
OBS-030-002 | hero | measured | VERIFIED | Panel ratio 1.426 equals REF-019 (1.424); scale vs REF-019 is 1.173x, so this is the same hero at higher resolution | scale 1.173
OBS-030-003 | hero | measured | VERIFIED | Headline M cap 37 px (y264-301), 2 lines, pitch 67, width 763 (73% of panel); white, medium weight | cap=37, lh=67
OBS-030-004 | hero | measured | VERIFIED | Gradient samples: top #dbebfa, y130-170 #b7d7f5, y380-420 #89c1f5, y520-560 #4992eb; deepest blue sits behind the cards | light-to-deep
OBS-030-005 | hero | measured | VERIFIED | Eyebrow chip 172x30 at y204-234, brand lockup 112x42 at x102-214, Menu pill 98x43 at x1000-1098 (black) | chip 30 high
OBS-030-006 | hero | measured | VERIFIED | Email pill 448x80 (x382-830, y410-490) = 43% of panel width; inner black button holds a cursor-in-ring icon and "Get Started" | pill h=80
OBS-030-007 | hero | observed | VERIFIED | Card stacks start at y~535 (centre) and y~590 (sides) and are cut at the panel bottom y816: only the top ~55% of each stack is shown, bottom edges fade to translucent | cut at panel edge
OBS-030-008 | hero | observed | VERIFIED | Light beams fan from the top centre (#dbebfa band at y86-100) onto the headline area; they lighten the exact zone the white headline sits on | rays behind H1
OBS-030-009 | hero | observed | VERIFIED | Vertical grid hairlines (~135 px pitch) are visible behind the email pill and fade by y~500 | grid decor
OBS-030-010 | hero | observed | VERIFIED | Ghost tilted card silhouettes at x78-250 and x960-1122 sit at ~10% contrast, framing the email pill diagonally | frame device
OBS-030-011 | hero | observed | VERIFIED | Micro UI copy readable here and not in REF-019/020: "Welcome back John Clayton", "+10k", "Your purpose Plan Developer $99/Years", "5 Users, Dedicated Support", "Payment Method" | adds legibility
OBS-030-012 | hero | observed | VERIFIED | Centre card (x430-770 = 340 wide, 33% of panel) is white and taller than the side stacks; the eye path ends on its "$3,050.00" figure | focal card
OBS-030-013 | global | inferred | STRONG | 4:3 shot hides everything below the fold; no scroll or second-section information | concept limit
OBS-030-014 | hero | measured | VERIFIED | Headline sits on #b7d7f5-#9fccf4 => white-on-sky 1.5-1.7:1 (same as REF-019) | cr=1.5-1.7

### Critical read (about 130 words)

REF-030 is the cleanest view of the Gabrun hero and the most useful for studying proportions: panel ratio 1.43, headline 73% of panel width, email pill 43% of panel width, three card stacks cropped at the base. Its added information is resolution (micro labels, the glass pill's double stroke, grid and beam textures) and presentation skin (vignetted grey canvas, white frame with a larger radius than the panel). What it hides is the same as every Dribbble shot: no scroll, no responsive proof, no states. The hero reads as a poster, not a page, because the nav carries no links and the first screen offers one input and no proof. Strong: the three-stack crop at the bottom. Weak: the white headline.

---

## REF-021 UIXSHUVO travel concept (1152 x 2048, 2 tiles)

### Observation log

OBS-021-001 | global | measured | VERIFIED | Neutral grey #808080 letterbox (viewer artifact, not design) around a lavender frame #e5e9f1 (x83-1069); white page x132-1020 (888 wide); page ends at y2010 with no footer | page 888 wide
OBS-021-002 | nav | measured | VERIFIED | Nav y106-135: logo left, four tiny uppercase links centred (About, Tour, Package, Contact), black pill "Book Trip" right | items=4
OBS-021-003 | hero | measured | VERIFIED | Sky photo panel x151-1020, y155-600 (869x445, ratio 1.95, radius ~28 at left); right inset is 0 (bleeds to the page edge) against a 19 px left inset | asymmetric bleed
OBS-021-004 | hero | observed | VERIFIED | A photographic airliner cut-out breaks the panel on the upper right (wing to the page edge), and a white "Know More" tab with concave corners is carved into the bottom right with 3 circular thumbnails | plane + notch
OBS-021-005 | hero | measured | VERIFIED | Headline 3 lines, E cap 31 px (y290-321) => ~44 px; pitch 49 (LH ~1.1); width 278 (31% of the page), left column; heavy geometric sans, black; ~72 px @1440 (WEAK) | cap=31, lh=49
OBS-021-006 | hero | observed | VERIFIED | Left rail stepper 1-2-3 (circle + vertical line) beside the headline and an 8 px uppercase eyebrow "ELEVATE YOUR TRAVEL JOURNEY" | pager
OBS-021-007 | hero | measured | VERIFIED | CTAs: blue pill "Book A Trip Now" #368cf7 (~138x36) plus a white circular play button; blue is the only chroma outside the sky | cta h=36
OBS-021-008 | hero | measured | VERIFIED | Sky behind headline #cbe1ed (H195-205, S12-21); black headline reaches 12.9:1; this sky is desaturated and the dark-on-light logic differs from the white-on-blue group | cr=12.9
OBS-021-009 | section-1 | observed | VERIFIED | Partner row y652-677: a "Follow" social pill left, four greyed third-party logos (airbnb, Booking.com, trivago, Expedia) right | gap hero->row 51
OBS-021-010 | section-2 | measured | VERIFIED | "Popular Destination" H2 (~26 px) with prev/next arrows (dark active) over three photo cards (234x136, radius ~20), each with title "Forest Wild Life" (same string x3), pin, blue rating pill "4.7" | 3 cards
OBS-021-011 | section-3 | observed | VERIFIED | "Journey To The Skies Made Simple!" then 3 step cards where the centre card is blue #2a85fd and taller than the pale flanks, with a circular aerial photo clipped into its corner | same device as REF-019
OBS-021-012 | section-4 | observed | VERIFIED | Promo block: portrait photo (child on a beach) + ALL CAPS heavy headline "UNLEASH WANDERLUST WITH SKYWINGS" (cap 31) with tiny copy interleaved on both sides, "20% OFF" and "Book A Flight Now" on a cloud-textured pill | second type voice
OBS-021-013 | global | observed | VERIFIED | Name mismatch: nav wordmark "UIXSHUVO" versus body copy "SkyWings"; designer handle over template copy | 2 brands
OBS-021-014 | global | measured | VERIFIED | Section gaps 51 / 85 / 77 / 84 px at 888 wide (about 125-137 @1440, WEAK) | gap 77-85
OBS-021-015 | global | observed | VERIFIED | Palette: white page, photo blues, one UI blue #2a85fd-#368cf7, ink #1a1a1a; photography replaces UI as the "product" | photo = proof
OBS-021-016 | global | inferred | STRONG | Concept hides: no footer, no pricing, no mobile layout, no states for slider, ratings or tabs | limits

### Critical read (about 200 words)

UIXSHUVO is the one design here that earns its sky: a photographic airliner pierces the hero panel and the page edge, and the headline sits in a calm, desaturated cloud with 12.9:1 contrast. The plane gives a real diagonal that pulls the eye from the headline to the upper right and out of the page, and the carved "Know More" tab is a clever way to attach a secondary CTA and thumbnails to the image rather than float them. The raised blue centre card in the steps row is the same device as Gabrun's raised card: a selected state shown as height.

Beyond the hero it is competent but template-like: three identical "Forest Wild Life" cards, a stock beach photo, an ALL CAPS promo block that switches type voice, a brand-name mismatch. The partner row of greyed travel marks is borrowed credibility. What carries identity: plane cut-out breaking the frame, the notch tab, one blue. What could go: the left stepper (no function in a still), the follow-social pill, the second headline voice. Weak: tiny 8 px copy, and the hero relies on one stock photo whose licence and responsive crop are unknown (the plane crop would need to change on narrow screens).

---

## REF-022 WorkOS Atlas hero capture (1853 x 990)

### Observation log

OBS-022-001 | global | measured | VERIFIED | Live viewport capture 1853x990 with a 1 px window border at the left edge (#4a3e47); DPR 1 is STRONG; not full-page, so everything below y990 is unseen | viewport ~1851x990
OBS-022-002 | global | measured | VERIFIED | Content container 1200: logo starts x327, "Sign in" pill ends x1527; grid container 1136 wide (x359-1495) is slightly narrower | container=1200
OBS-022-003 | nav | measured | VERIFIED | Nav: logo 126x24, five items (Products v, Docs, Customers, Resources v, Pricing) and an outlined "Sign in" pill (~86x36); transparent over the page gradient | items=5+1
OBS-022-004 | hero | measured | VERIFIED | Eyebrow "WorkOS Atlas" grey (~18 px) at y159-176, centred | cap~14
OBS-022-005 | hero | measured | VERIFIED | Headline 2 lines #010101, V cap 46 px (y207-253) => ~66 px font; pitch 63 (LH ~0.95); x643-1208 (565 wide, 30% of viewport, 47% of container); bold, very tight tracking; contrast 18.9:1 | cap=46, lh=63
OBS-022-006 | hero | measured | VERIFIED | Sub 2 lines pitch 29, grey #727272 (~22 px), width 507; contrast 4.3:1 on #f0f1f2 | lh=29
OBS-022-007 | hero | measured | VERIFIED | CTAs: black pill "Request early access" 175x44 and pale-grey pill "Watch the keynote" 179x44 with play icon, 13 px apart; both full-radius; neutral colours | h=44
OBS-022-008 | hero | measured | VERIFIED | Page gradient top to bottom: #fcfcfc, #f6f5f4 (y200), #eff0f2 (y400), #e6eaf2 (y560), #dce1f1 (y700), #cad5ef (y985): warm-neutral white turns periwinkle (H222 S15) | vertical wash
OBS-022-009 | hero | observed | VERIFIED | Product visual: a bordered grid of frosted app-icon tiles (74 px, soft shadow, hairline cell dividers), 10 columns, centre 2x2 "Atlas" tile; grid top at y625, 3 rows visible at the fold | grid 1136 wide
OBS-022-010 | hero | observed | VERIFIED | State difference vs REF-002 (A1): here the Atlas tile is a saturated navy gradient (#c7c1c4 top to #3e5183 bottom) with a white glyph, a green outline runs around the grid, and a green "Private network only" check pill sits on it at y572-620 with a green stem; REF-002 shows a pale ghost tile and no outline | state: secured
OBS-022-011 | hero | observed | VERIFIED | Icon set differs from REF-002: here box, test tube and two wireframe keyline tiles with small round badges; REF-002 shows money bag, speech bubble, bell, building, target, chart, phone; empty cells are at different positions | icons swap
OBS-022-012 | hero | measured | STRONG | Fluid headline, fixed layout: headline width 565 vs 584 in REF-002 (ratio 0.967 = 1853/1920) while logo (126), button width (175) and container (1200) are identical in both; type scales with the viewport, UI does not | vw-scaled type
OBS-022-013 | fold | measured | VERIFIED | Grid occupies y625-990 = 37% of the viewport; fold cuts row 4 in half so the grid visibly continues | fold in product
OBS-022-014 | hero | measured | VERIFIED | Vertical steps: eyebrow to headline 29, headline to sub 24, sub to CTAs 33, CTAs to green pill 93; the big pause is between CTAs and visual, above the eyebrow is 159 | rhythm
OBS-022-015 | hero | inferred | STRONG | Differences in state, icons and a green perimeter that appears only here indicate a timed or event-driven hero animation (icons swap, tile activates, security state turns on); the captured moment is one frame | motion clue
OBS-022-016 | hero | observed | VERIFIED | Colour is spent only on the state change: black CTA, grey secondary, then the one green moment; no brand accent colour elsewhere | 1 green

### Critical read (about 190 words)

This capture adds the story REF-002 hides: the hero is a sequence. Icons swap, the central tile activates from ghost to deep navy, and a green boundary plus "Private network only" pill appears. That is the headline made visible, "Secure everything", with the product acting out a security state rather than showing a dashboard. It is also why the page feels expensive: black ink at 18.9:1, an 18 px eyebrow, a headline set tight and large, neutral CTAs, and a wash that moves from warm white to cool periwinkle only as the grid approaches. All colour budget goes to one event.

Fluid headline over fixed 1200 px layout is a sound pairing: copy tracks the window, UI stays crisp. Weak or generic: emoji-style tiles are a decorative fallback for real product screens, the sub copy is mid-grey at 4.3:1, and the two neutral CTAs have almost the same weight (black vs light grey) so the secondary reads as a pill, not an alternative. Removable: the eyebrow and the grid hairlines. Essential: the grid-as-OS metaphor, the state change, the headline tightness. Motion cannot be verified from this still.

---

## REF-023 ContextCon voting page capture (1847 x 977)

### Observation log

OBS-023-001 | global | measured | VERIFIED | Live capture 1847x977, flat page bg #f7f7f7 (neutral warm white); a 1 px window edge at x0; DPR 1 STRONG | bg #f7f7f7
OBS-023-002 | nav | measured | VERIFIED | Floating black pill (~505x56, #111) at the top centre with a heavy soft shadow: blocky white wordmark reading CONTEXT / CON, links Speakers, Sponsors, Live (grey-white, bold ~15 px), "Log in", and an orange "Vote" pill (#e94307, 84x48) | items=4+CTA
OBS-023-003 | hero | measured | VERIFIED | Urgency chip "Voting closes in 7d 12h 02m 08s": outlined white pill 247x36 at y140-176 | countdown
OBS-023-004 | hero | measured | VERIFIED | Headline 2 lines #111, W cap 52 px (y204-256) => ~74 px; pitch 67 (LH ~0.9); x639-1214 (575 wide, 31% of viewport); extra-bold, tight tracking; contrast 17.6:1 | cap=52, lh=67
OBS-023-005 | hero | measured | VERIFIED | Body 3 lines #6b6b6b (~20 px), pitch 28 (LH 1.4), width 465; contrast 5.0:1; copy explains the event in one sentence plus ask | lh=28
OBS-023-006 | hero | measured | VERIFIED | CTA orange pill #ed4508 241x56 "Vote for your city ->", repeating the nav "Vote" colour; the only saturated hue besides the blue globe | h=56
OBS-023-007 | hero | observed | VERIFIED | Live proof under the CTA: "4,760 votes" (orange dot), "6 here now" (blue dot), six overlapped avatars and "just voted" in 13 px grey; 40 px below the button | proof <= 70 px from CTA
OBS-023-008 | hero | measured | VERIFIED | A map globe rises from the bottom edge: top y637 at x923, chord 1297 px at y975, so radius ~790 and diameter ~1580 (86% of the viewport width); only the top 35% of it (340 px) is visible at the fold | r~790
OBS-023-009 | hero | observed | VERIFIED | Globe styling: ocean #92d5fc/#7cd0fe, land #c4e9c5, rim halo #edf5fe, tiny caps place labels (Svalbard, Russia, Kazakhstan, Alaska, Yukon, British Columbia), one orange pin at (1450,858) that echoes the CTA hue | pin = CTA hue
OBS-023-010 | hero | measured | VERIFIED | Vertical stack steps ~30 px (chip to H 28, H to body 34, body to CTA 32, CTA to stats 28, avatars to globe 32) after a 140 px top pause: one dense centred column, then the globe | even steps
OBS-023-011 | hero | observed | STRONG | The eye path is: headline, orange CTA (centred x923), globe; the dark nav pill balances the orange pill diagonally | 3 steps
OBS-023-012 | hero | inferred | WEAK | Live counters, "6 here now" and a pin on the globe imply realtime data and possibly an interactive globe; cannot be proven from a still | motion clue
OBS-023-013 | global | measured | STRONG | Colour distribution: ~70% neutral #f7f7f7 and black, ~6.5% blue-hue (globe, only partly in frame), orange in 3 small spots; saturation arrives from the globe and CTA only | 6.5% blue
OBS-023-014 | global | observed | VERIFIED | The dark nav pill is the only dark mass; it anchors the top while the globe anchors the bottom, a pole pair on a light neutral page | poles
OBS-023-015 | global | inferred | STRONG | Identity: wordmark reads CONTEXT/CON (observed), so site = ContextCon, a creative-tech conference; page purpose is a city vote | event

### Critical read (about 190 words)

This is the clearest conversion hero in the batch: one question in a heavy 74 px headline, one orange button, live numbers 40 px below it, then a giant globe that doubles as the product. The orange appears three times (nav, button, map pin) and nowhere else, so the colour tells the reader what to press. The headline is tighter than most (LH 0.9) and extra bold, which gives it authority without needing a bigger size, and 17.6:1 contrast makes it effortless.

What makes it feel premium is how little is on it: a flat #f7f7f7, one black pill, one orange pill, a globe that is cropped like a horizon. The globe is the visual hook and the structural device: it fills the bottom third, proves "where" without a screenshot, and its cut edge is the fold cue. Weak: the globe is a stock-map look (pale Mercator-style labels) rather than a branded object, the avatar stack contains initials and generic photos, and the wordmark is hard to read in the nav at 20 px. Removable: the countdown chip if the CTA carries urgency elsewhere. Essential: one-orange discipline, live proof at 40 px from the CTA, the horizon globe.

---

## REF-024 CentryAI hero (1600 x 1184)

### Observation log

OBS-024-001 | global | measured | VERIFIED | Lavender-grey canvas #d8dce7; frame x80-1520 = exactly 1440 wide, y80-1104 = 1024 tall; inner page #f7f7f7 from x88 (8 px frame border), radius ~14. A 1440x1024 artboard, so px here are 1:1 for a 1440 frame (concept, WEAK for real viewport) | 1440x1024
OBS-024-002 | nav | measured | VERIFIED | Floating white pill (~844x58) at x378-1222, soft shadow; shield logo + "CentryAI", links Features v, How it works, Pricing, FAQ, moon toggle, "Log in", and a blue gradient "Download app" pill (#57a8fc to #3482fe, 180x54) inside the pill | items=6+CTA
OBS-024-003 | hero | measured | VERIFIED | Headline 2 lines #07070a, F cap 47 px (y275-322) => ~67 px; pitch 68 (LH ~1.0); x441-1159 (718 wide, 50% of the frame); word spaces visibly collapsed (tight tracking); contrast 18.9:1 | cap=47, lh=68
OBS-024-004 | hero | measured | VERIFIED | Sub 2 lines #525356 (~22 px), pitch 28, width 614; contrast 7.2:1 | lh=28
OBS-024-005 | hero | measured | VERIFIED | Store buttons: black "GET IT ON Google Play" 192x64 and light "Coming soon on the App Store" 174x64, then "7-day free trial · No bank account needed" at 13 px; risk reversal sits directly under the CTA | microcopy 15 px below
OBS-024-006 | hero | measured | VERIFIED | Phone (x640-960, 320 wide) rises from the bottom and is cut by the frame at y1104; only the top ~464 px show, ending inside a "Netflix $15.49/mo" card | phone cut mid-card
OBS-024-007 | hero | observed | VERIFIED | Phone UI: a dotted radial gauge "$86.94 spent this month" with an orange-peach arc, chips "9 active / 3 zombies", a magenta-pink gradient subscription card; dark screen is the only dark mass (#292d3b) on a light page | dark vs light
OBS-024-008 | hero | observed | VERIFIED | 3D app-icon stickers overlap the phone corners: a saturated Netflix tile tilted at the top left and a greyed HBO tile with an x badge at the top right (cancelled state) | story in 2 tiles
OBS-024-009 | hero | observed | VERIFIED | A pile of pale, low-opacity 3D tiles (N, Spotify, Prime, Duolingo owl, boat glyph) fills the bottom left and right, dissolving at the frame edge: the "zombie subscriptions" pile | decor + story
OBS-024-010 | hero | measured | VERIFIED | Behind the phone two soft glows: blue #ced9f0 at left (~S14), peach #f4ede5 at right, and a blue wash #e3ebfb in the page's top-right corner; all under 15% saturation | glows
OBS-024-011 | hero | measured | VERIFIED | Vertical steps: nav to headline 107, headline to sub 23, sub to buttons ~38, buttons to microcopy 9, microcopy to the phone tile top ~36; copy block y274-602 is ~330 px tall, phone takes the remaining ~40% | compact
OBS-024-012 | fold | measured | VERIFIED | Hero is ~1016 px tall inside the 1024 frame; fold lands inside the phone, which is clipped; the stats section follows (REF-025) | hero ~1016
OBS-024-013 | hero | observed | STRONG | Device chrome (dynamic island, 9:41 status bar) shows a static marketing mock in dark mode; the site itself is light | dark in light
OBS-024-014 | hero | observed | VERIFIED | The only brand blue on the page is the nav CTA; product colours (orange, pink, brand logos) live inside the phone and tiles | chroma in UI only

### Critical read (about 220 words)

CentryAI sells a boring problem with a funny, precise image. The headline is a question plus a three-word answer at 18.9:1, set at line-height 1.0 with collapsed word spaces, and the phone beneath it shows the exact thing: a dial of spend, a Netflix card, a greyed and crossed-out HBO tile. The pile of faded tiles at the bottom turns "forgotten subscriptions" into a visible heap, so the image itself says zombie. That is a rare case where a decorative band carries the argument.

Expensive cues: neutral #f7f7f7 page, near-black ink, one blue CTA, product colour contained inside the phone, soft glows under 15% saturation, a floating pill nav. The dark phone on a light page makes it the single focal point and the clipped bottom edge says "there is more". Weak and trend: the pill nav with a theme toggle, store badges with a "coming soon" half, and generic 3D tile stickers (the trend of rounded app-tile renders). The pile is also low value: it is greyed, partly illegible and at risk of looking like dirt. Removable: the moon icon in the nav, one of the two glows. Essential: dark phone vs light page, the cancelled HBO tile, the zombie pile, the tight headline.

---

## REF-025 CentryAI portrait crop, hero to "How it works" (728 x 1200)

### Observation log

OBS-025-001 | global | measured | VERIFIED | Canvas #d9dde7; page frame x60-668 (608 px) so scale is 0.422 of the 1440 artboard (headline F cap 20 vs 47 in REF-024 = 0.426); page bg #f6f6f6 | scale 0.422
OBS-025-002 | hero | measured | VERIFIED | Hero block y60-497 (437 px = ~1036 @1440) is REF-024 reduced; no new hero information | same hero
OBS-025-003 | transition-1-2 | measured | VERIFIED | Hero bottom to the next eyebrow is 39 px (~92 @1440); the hero tiles pile fades into the same #f6f6f6 with no divider | gap~92
OBS-025-004 | section-1 | measured | VERIFIED | "By the numbers" eyebrow + H2 "Small leaks. Big savings." centred, cap ~14.5 => ~49 px @1440 (WEAK), i.e. ~0.7x of the hero headline | ratio 0.7
OBS-025-005 | section-1 | measured | VERIFIED | Stats are one wide white surface x95-634, y603-752 (539x149; ~1277x353 @1440) split into 4 columns by hairlines: label (bold black) + grey sub + numeral + micro chips | 4 stats
OBS-025-006 | section-1 | observed | VERIFIED | Numerals "90+", "$47", "18", "0" are large light-weight black (~90 px @1440, WEAK); suffix "+" and prefix "$" are set grey so the digit leads | unit de-emphasis
OBS-025-007 | section-1 | observed | VERIFIED | Each stat ends with a small proof chip row: stacked service tiles +86, red "Zombie spend" + "up 12% this year", language chips EN ES FR DE +14, green "Email-only scan" | micro proof
OBS-025-008 | section-1 | observed | VERIFIED | The fourth stat is "0 bank accounts required - We read receipts. Never your bank": a risk-reversal claim presented as a metric | zero as proof
OBS-025-009 | section-1 | observed | VERIFIED | Card tint: peach glow at its top-right corner and blue glow at the bottom-left, the same two hues as the hero glows | continuity
OBS-025-010 | transition-1-2 | measured | VERIFIED | Stats card bottom (752) to next eyebrow (841) is 89-95 px = ~215-225 @1440 (WEAK): large, airy pause | gap~220
OBS-025-011 | section-2 | observed | VERIFIED | "How it works" eyebrow + H2 "Up and running in 3 minutes." (2 lines) + 2-line grey body, centred | centred
OBS-025-012 | section-2 | observed | VERIFIED | Three cards behave as a stepper: card 1 expanded (white, 276 px, progress dashes at its top: one dark, two grey) with a mini "Connect your inbox" UI, cards 2 and 3 collapsed to ~125 px with huge ghost numerals "2" and "3" | accordion
OBS-025-013 | global | measured | VERIFIED | Page #f6f6f6 vs white surfaces: separation by 1-2 L-points of value plus a very soft shadow, no borders | paper on paper
OBS-025-014 | global | inferred | STRONG | Crop ends inside section 2; no CTA band or footer shown | partial

### Critical read (about 160 words)

The portrait crop shows that CentryAI continues its hero logic down the page: neutral paper, white surfaces, product colour only in chips and tiles, and big pauses of about 220 px at 1440 between sections. The stats row is the best idea here: four numbers, each answered by a small piece of proof, and the fourth is a zero that works as a trust signal ("0 bank accounts required"). Setting the "+" and "$" in grey so the digits lead is a small, expensive typographic decision.

Weak: stats and stepper are low-contrast surfaces (white on #f6f6f6), so without the shadow the cards would barely register; the section H2 is only 0.7x the hero H1, which is fine, but the eyebrows are so small (~8 px at 0.42x, ~19 px @1440 WEAK) that they read as noise. The stepper with collapsed ghost numerals is a motion promise a still cannot confirm. Removable: tinted corner glow on the stats card. Essential: stat plus proof chip pairing, the zero stat.

---

## REF-026 CentryAI portrait crop, how it works to feature sections (728 x 1200)

### Observation log

OBS-026-001 | global | observed | VERIFIED | Crop starts at the "Up and running in 3 minutes." H2 (overlaps REF-025) and continues through a feature carousel and an "AI inbox scanner" section; it is not only a "how it works" crop (inventory correction) | extends to alt feature
OBS-026-002 | section-2 | measured | VERIFIED | Stepper row y224-486 (262 px = ~620 @1440): card 1 x96-372 expanded with a "Connect your inbox" mini UI above a blue radial glow, cards 2 and 3 collapsed (x370-495, x500-625) | 3 cards
OBS-026-003 | section-2 | measured | VERIFIED | Ghost numeral "2" x385-490, y348-470 (105x122 at 0.422 = ~250x290 @1440, WEAK), hairline weight in very light grey with a blue glow at its base; "3" repeats | numeral 290 tall
OBS-026-004 | section-3 | observed | VERIFIED | Header switches to asymmetric: left-aligned eyebrow "What CentryAI does" and H2 "Find it. Score it. Cut it." (3 short sentences), with a small grey descriptor at the right ("Four tools, one job: stop paying for things you don't use.") | breaks the centred pattern
OBS-026-005 | section-3 | observed | VERIFIED | Horizontal card carousel: Inbox scanner, Zombie detector, Spending dashboard; the third card is clipped by the page edge at x668 as a scroll affordance; each card = white vignette on top + bold title + grey description | carousel cut
OBS-026-006 | section-3 | observed | VERIFIED | Vignettes use colour: green-to-red "Zombie score 99" gauge, red "$12.99/mo" chip, grey bar chart with "$86.94", app tiles with blue check badges; page chrome stays neutral | colour inside UI
OBS-026-007 | section-4 | observed | VERIFIED | Alternating feature: left text block (eyebrow, H2 "You forgot you had them. Your inbox didn't." 2 lines at LH ~1.0, body, 4 check-list lines with black filled checks) and right a large white card with an Inbox UI mid-scan | text left, UI right
OBS-026-008 | section-4 | observed | VERIFIED | The Inbox mock is a frozen mid-scan: rows fade in opacity down the list, a blue scan line with a "Reading 3 of 5" pill, and a toast "2 receipts so far - Scanning 1,284 emails" | state of an animation
OBS-026-009 | section-4 | observed | VERIFIED | Tabs above the text "01 Inbox scanner / 02 Zombie alert" with an underline progress bar | tabbed feature
OBS-026-010 | section-4 | measured | VERIFIED | H2 lines at y987-1006 and 1008-1023: pitch 21 at 0.422 = ~50 px @1440 for a ~50 px font (LH ~1.0); same tight setting as the hero | LH~1.0
OBS-026-011 | global | measured | VERIFIED | Section gaps card row to next eyebrow 90 and carousel to next 92 (= ~213-218 @1440, WEAK); the same ~220 px pause as in REF-025 | gap~215
OBS-026-012 | global | observed | VERIFIED | Cards have almost no visible border and a near-invisible shadow; blue and peach radial glows sit inside cards (top or bottom) rather than as page-level gradients | glow inside card
OBS-026-013 | global | inferred | STRONG | Mid-page structure revealed: hero > stats > stepper > feature carousel > alternating tab feature; the hero's one-screen concept is supported by 4 more narrative beats | narrative
OBS-026-014 | section-4 | inferred | WEAK | Tab underline progress, scan line and opacity ramp suggest autoplay or scroll-driven states; stills cannot prove it | motion clue

### Critical read (about 190 words)

The mid-page crop is the best evidence that the hero is not a one-off. The same neutral paper, tight 1.0 line-height and white surfaces carry through; colour appears only inside product vignettes (gauge, chips, scan line). The Inbox scanner card is a good example of showing a process in one frame: rows fade down the list, a scan line sits at "Reading 3 of 5", a toast counts "2 receipts so far". It proves the claim ("it reads your inbox") without a paragraph.

The asymmetric header for "Find it. Score it. Cut it." with a descriptor pushed right is a sensible break from the centred headings; it avoids three identical centred sections in a row. Weak: surfaces rely on 1-2 L-points of difference, so the page can look washed out; the stepper's ghost numerals are huge but nearly invisible (#e8e8e8 range), a decorative cost; the clipped third carousel card is an affordance that a static concept cannot defend on touch devices. Removable: the 01/02 tab strip above the Inbox section if the section stands alone. Essential: process-in-one-frame vignettes, spacing of ~220 px at 1440, colour confined to UI.

---

## REF-027 Windows XP fan concept (828 x 589)

### Observation log

OBS-027-001 | global | measured | VERIFIED | 828x589 low-resolution social crop, text blurred; sky gradient #6495fe (top) to #8cb0ff (near the hill), H221 S61-45 V100: a periwinkle-leaning blue, bluer-violet than the pure blues of REF-028/029/031 | H221
OBS-027-002 | hero | observed | VERIFIED | The wallpaper is the hero: a photographic sky with soft white clouds at both edges and a green hill covering the bottom ~18% (hill crest ~y482-495 at left sloping down to y572 at right); hill #648130-#719620 | wallpaper = hero
OBS-027-003 | nav | measured | VERIFIED | Left wordmark "Windows XP" with flag glyph (x40-123); right text links Pricing, Blog, Careers and a green glossy "Get Started" pill (#43923e, 83x23) with a flag glyph | items=3+CTA
OBS-027-004 | hero | measured | VERIFIED | Eyebrow glass pill "Read about our launch ->" 130x23 at y135-158 | chip
OBS-027-005 | hero | measured | WEAK | Headline "A new kind of bliss" one line white with a pale cyan glow, A cap 37 (y182-219) => ~53 px at 828 (~92 @1440), width 301 (36% of the canvas); white on #82a9fe = 2.3:1 | cap=37
OBS-027-006 | hero | observed | VERIFIED | Body 2 lines, white ~11 px, ~2.4:1 on #7da6fe; the clouds behind it vary, so legibility varies line by line | 2.4:1
OBS-027-007 | hero | observed | VERIFIED | The XP-era glossy green pill appears twice (nav and under the body) in the same #43923e family; a bevelled gloss button inside an otherwise contemporary glass-and-pill template | retro skin on modern bones
OBS-027-008 | hero | observed | VERIFIED | Product visual: a translucent white-outlined glass window (x110-718, y349-589+, radius ~20) containing desktop icons (My Documents, My Computer, My Network, Recycling Bin) and a mouse cursor: the OS is shown as a desktop within the page | OS inside a frame
OBS-027-009 | hero | observed | STRONG | The hill's slope runs down to the right and into the glass window's right edge, giving a gentle diagonal from the headline to the lower right | diagonal
OBS-027-010 | hero | observed | VERIFIED | Colour total: sky blue, grass green, white, the green CTA; the whole palette is one image | 3 colours
OBS-027-011 | hero | inferred | STRONG | Fan concept using real XP wallpaper and icons; nostalgia is the content; it hides any actual product or responsive behaviour | no real product
OBS-027-012 | hero | measured | VERIFIED | Fold: glass window cut by the bottom edge at y589 mid-icon-column (the 5th icon half visible) | fold mid-icons
OBS-027-013 | hero | observed | VERIFIED | Sub-pixel copy is period-accurate ("Internet Explorer 6, new Windows Media Player"); tone is deadpan-modern | copy as joke

### Critical read (about 140 words)

The strongest point is conceptual: the product shot and the background are the same image, so the page costs one asset and delivers an instant emotional hit. A nostalgic wallpaper only needs a glass window, a cursor and four icons to say "operating system". The glossy green pill is wonderfully specific. The composition is calm: centred headline, wallpaper diagonal, window.

What fails: contrast at 2.3 to 2.4:1 on a moving sky, body text at ~11 px, and the headline relies on a cyan glow to survive. It is a one-note joke with no real structure behind it; the window is a frame for icons, not a feature. It is also a good example of why "sky + white text + glass pill" reads as a template: the XP skin works because it is a strong identity layered on a common layout. Remove: nav links (no hierarchy). Keep: wallpaper-as-hero, glossy button, glass window.

---

## REF-028 flowpay concept (736 x 920)

### Observation log

OBS-028-001 | global | measured | VERIFIED | Flat canvas #82c2ff; white page x68-668 (600 wide); hero panel x74-662, y48-378 (588x330, 16:9) radius ~12, inset 6 px from the page edge | inset card
OBS-028-002 | hero | measured | VERIFIED | Gradient: azure #0f90fc (top) to #3db0fd (y150) with photographic cumulus banks in both lower corners; centre stays clear; blue-hue pixels are 71% of the hero panel but only 27% of the page | 71% vs 27%
OBS-028-003 | nav | observed | VERIFIED | Translucent pill nav (4 links: Send, Receive, How it works, Pricing) centred at x280-455; logo "flowpay" at left, white "Try flowpay +" pill at right | pill nav
OBS-028-004 | hero | measured | WEAK | Headline "Your business. / In full flow." white, Y cap 27 => ~39 px at 600 (~93 @1440), width 258 (44% of the panel), tight tracking, medium weight | cap=27
OBS-028-005 | hero | observed | VERIFIED | Sub 2 short lines in white at ~8 px; the second line is a 4-word imperative: "Keep moving forward" | small
OBS-028-006 | hero | observed | VERIFIED | CTAs: dark teal-black pill "Start a transfer" (#325761) and translucent glass pill "See how it flows"; one filled, one ghost | primary + ghost
OBS-028-007 | hero | observed | VERIFIED | Three white cards fan at the bottom centre (rotations about -10, 0, +8 degrees) over the cloud bank at y255-350: "+EUR 8,250.00", "5,000.00 / 5,400.00", "EUR 42,890.00" with a green line chart | card fan
OBS-028-008 | section-1 | measured | VERIFIED | Logo row y408-424: five text wordmarks (STUDIO NORTH, forma., acme, NORTHSTAR, olive) in dark grey on white (fictional brands) | row h=16
OBS-028-009 | section-2 | measured | VERIFIED | H2 "Money should move as fast as your business." 2 lines, ink #092229 (deep teal-navy), the phrase "your business." in blue #156abd; ink is not pure black | teal ink
OBS-028-010 | section-3 | observed | VERIFIED | Three pastel-tinted cards (#f2f8fe blue, #eff8f5 mint, #f0f5fb pale blue), each with a rotated white mini-UI card, title, 2-line grey copy and an underlined text link | tint per card
OBS-028-011 | section-4 | observed | VERIFIED | A large pale panel starts at the artboard bottom: "A lot more headspace." with "headspace" in blue; dark teal button | cropped
OBS-028-012 | global | measured | VERIFIED | Gaps: hero bottom (378) to logo row 30, logo row to H2 ~50, H2 block to cards ~22 at 600 wide: rhythm ~30-50 px = ~72-120 @1440 (WEAK) | gaps 22-50
OBS-028-013 | hero | measured | VERIFIED | White headline on #008eff = 3.3:1 (best of the white-on-sky group because the blue is deeper); sub text on #00a0ff = 2.8:1 | cr=3.3/2.8
OBS-028-014 | global | observed | VERIFIED | The sky fills only the hero; below it the page is white with tinted blue-grey and mint panels: atmosphere is a hero event, not a page theme | hero-only sky
OBS-028-015 | global | inferred | STRONG | Concept hides: second fold, mobile hero, hover states; the card fan and cloud are static art | limits

### Critical read (about 190 words)

flowpay shows the most disciplined use of the sky in the set. The deepest, most saturated blue (#0f90fc) is confined to a 16:9 panel inset 6 px inside the white page, so the page reads white with a blue window; the cloud banks sit in the corners and leave the centre for a tight, two-line headline; the card fan overlaps the cloud bank and gives depth by occlusion. Below, the page is airy white with a dark teal ink (#092229) instead of black and tiny blue accents on one phrase per H2. That teal-ink and pastel-tint choice feels more considered than the pure black of Gabrun or Paywize.

It is still generic: fictional logos, euro figures, card fan, "your business, in full flow" is a tagline of any bank. The headline contrast (3.3:1) only just clears large-text minimum; the sub at ~8 px in this artboard (about 19 @1440 WEAK) is smaller than its contrast supports. Removable: the logo row (fictional brands) and the third tinted card. Essential: the inset panel, deep blue peak, corner clouds, teal ink, one-phrase accent.

---

## REF-029 Capsule concept (1199 x 666, identical copy ignored)

### Observation log

OBS-029-001 | global | measured | VERIFIED | Full-bleed hero 1199x666 (1.8:1) with no frame; sky gradient #046ad2 (top) to #3e9fe8 (y400) to #168dd9 (bottom); photoreal cumulus banks mirror each other at left and right edges, 88% blue-hue pixels | 88% blue
OBS-029-002 | nav | measured | VERIFIED | Translucent glass pill x393-807, y10-61 (414x51): logo (two overlapping translucent circles) + "Capsule", Pricing, Company v, Help v, "Log in" chip | items=3+login
OBS-029-003 | hero | measured | VERIFIED | Headline 3 lines white, P cap 56 (y111-167) => ~80 px (~96 @1440, WEAK); pitch 74 (LH ~0.93); width 463 (39% of the canvas); thin-to-regular weight | cap=56, lh=74
OBS-029-004 | hero | measured | VERIFIED | Line tint steps down: L1 #fefeff (4.2:1 on #087ddd), L2 #eafbfe, L3 left #bfe8fe (2.0:1 on #52a9ea): the third line fades into the cloud colour | fade L1->L3
OBS-029-005 | hero | observed | VERIFIED | Four tilted cards (3 white, 1 black) fan below the headline at y285-455 and overlap line 3: a white manage-your-flights card (-6 deg), a Norway date card (behind), a front black "USA 25 Days WE1786" card, a "New Jersey to California" card (+5 deg) | overlap line 3
OBS-029-006 | hero | observed | VERIFIED | Card UI is real enough to read: "Add your stuff" black button, flights with times 5:23pm / 8:43pm, "Check it live" button; product = tickets and trips | content
OBS-029-007 | hero | measured | VERIFIED | Sub 3 lines centred (x440-760, 320 wide) in pale cyan #d6feff on cloud #1a77b2; reads only because cloud shadow is dark | ~4.5:1 on dark cloud
OBS-029-008 | hero | measured | VERIFIED | One CTA: white pill "Download for IOS" with an Apple glyph (188x46) at y584-630, the last element in the frame | white pill
OBS-029-009 | hero | observed | VERIFIED | Order breaks the usual stack: headline, cards (product), sub, CTA; the product sits between the headline and the sub copy | product mid-stack
OBS-029-010 | hero | observed | STRONG | The clouds are symmetric and form a clear central lane for copy; the mirrored shapes suggest a generated or composited asset | text lane
OBS-029-011 | hero | measured | VERIFIED | Spacing: top to headline 111 (17% of height), headline overlaps the cards, cards to sub ~20, sub to CTA ~24: compact lower half | even
OBS-029-012 | hero | measured | VERIFIED | Colour: H203-210, S73-98, V82-91; only white and one black card; white is the accent (headline, cards, CTA) | white = accent
OBS-029-013 | global | inferred | STRONG | Concept hides: proof, features, mobile hero and states; there is no logo row or testimonial | limits
OBS-029-014 | hero | inferred | STRONG | Sky as travel metaphor: itinerary app plus clouds; same as REF-021, REF-027 and REF-032 where the sky carries meaning | meaningful sky

### Critical read (about 190 words)

Capsule is the best typographic hero of the sky set: a large, thin, tightly-leaded 3-line headline in white whose third line dissolves into the clouds, with cards overlapping its base. That fade and overlap gives real depth: the type is in the air, the product is in front of it. A single white download pill ends the stack. The cards use black once, in the front card, which makes the product legible against a field of blue and white.

Weak: the third line is the one that should be read (documents), yet it has the lowest contrast (2.0:1); the cloud banks are near-mirrored and read as generated; the sub copy relies on a dark cloud shadow for contrast; and the whole page is one screen, so there is no second fold. Removable: the Company and Help dropdowns, the "Log in" chip. Essential: the headline fade, occlusion by cards, white-as-accent, central text lane. It is the clearest example in the batch of depth created by type opacity and overlap rather than by shadows.

---

## REF-031 Paywize concept (735 x 523)

### Observation log

OBS-031-001 | global | measured | VERIFIED | White margin 19 px, panel x19-712, y20-503 (693x483) radius ~22; gradient top #015acc (H214 S100) to y200 #077fe8 to bottom #55b9f0 (H201 S65): deep to light, vertical; 91% blue-hue pixels | 91% blue
OBS-031-002 | nav | observed | VERIFIED | Inline bar (not floating): black rounded-square logo with a white navigation-arrow glyph + "Paywize", links Products v, Solutions v, Resources v, Pricing, then a glass "Log in" and a black "Sign up" | items=4+2
OBS-031-003 | hero | measured | VERIFIED | Announcement badge "Paywize raises $1M in pre-seed" glass pill 153x24 at y176-200 | news hook
OBS-031-004 | hero | measured | WEAK | Headline "Make Better Payments Fast and Secure" 2 lines centred white, light weight, M cap ~20-22 => ~29-31 px (~60 @1440), pitch 40 (LH ~1.3), width 424 (61% of the panel) | cap~21
OBS-031-005 | hero | measured | VERIFIED | Email field: white pill 248x35 (x240-488, y309-344) with a black inner "Sign up" button (58x27); placeholder grey | white pill
OBS-031-006 | hero | observed | VERIFIED | Four illustrated, anime-style clouds with hard lumpy edges and ragged streaked undersides: big right (x450-712, y85-225), left (x20-215, y245-310), bottom right (x480-650, y405-445), small far right | illustrated sky
OBS-031-007 | hero | observed | VERIFIED | Faint square grid lines (~70 px) on the lower sky (#29a0ef on #1f97ed) | grid overlay
OBS-031-008 | hero | measured | VERIFIED | Bottom 35% of the panel (y350-503) is empty sky: no visual below the CTA | empty
OBS-031-009 | hero | measured | VERIFIED | White headline on #1286e9 = 3.7:1; the best contrast of the white-on-blue heroes after REF-028 | cr=3.7
OBS-031-010 | hero | observed | VERIFIED | Template lineage: headline structure and email-pill hero mirror Gabrun ("Make Your Business Payment Fast and Secure" vs "Make Better Payments Fast and Secure") | shared brief
OBS-031-011 | global | observed | VERIFIED | Black is the only second colour (logo, Sign up); white and black on blue is a hard two-colour contrast with no tint | b/w + blue
OBS-031-012 | global | inferred | STRONG | Concept hides: product, proof, second fold; the hero is complete without them, which is its weakness | limits

### Critical read (about 150 words)

Paywize is the barest version of the sky formula: gradient, four clouds, a two-line light headline, a white email pill with a black button. Its good points are restraint and a clear action: the white pill is the highest-contrast object on the panel, and the funding badge gives a news reason to look. The anime-style clouds add personality and a human hand that stock photography does not.

Weak and generic: it has nothing under the CTA, the headline leading is loose (about 1.3) compared with the tight 0.9 to 1.05 of the better heroes, the "illustrated clouds + fintech" pairing has no logic (payments have no relation to anime clouds), and the near-copy of the Gabrun headline suggests a shared prompt rather than a point of view. Removable: nothing; it is already minimal, which is the problem. Essential: the white capture pill on deep blue, the empty sky as breathing room. Useful as a baseline that shows what the sky alone, without product, proof or a clear idea, delivers.

---

## REF-032 Railroad.ai concept (1200 x 776)

### Observation log

OBS-032-001 | global | measured | VERIFIED | Photo-composite of a train interior: three window panes; the central pane (x~230-960, y~32-612) hosts the hero; 34.6% of pixels are dark (luminance <90), 38% sky-blue | dark frame ~35%
OBS-032-002 | hero | observed | VERIFIED | Framed scene: the UI sits on the sky inside the window glass, with riveted metal frame (#83898f) around it and orange seat edges at far left and right (#4b2525, #823c2c) | window as frame
OBS-032-003 | hero | measured | VERIFIED | Landscape colours: sky #6ea7d1 (H205 S47) to horizon #c1d4dd, mountains #b6cedb, grass #70835e; a desaturated, photographic blue far from the pure UI blues of REF-028/029/031 | S47 vs S73-100
OBS-032-004 | nav | observed | VERIFIED | Translucent glass pill nav (How it works?, Pricing, Products, Blog) inside the window; logo (cloud glyph + "Railroad.ai") sits outside on the dark frame, "Get Started" white pill on the right pane | split nav
OBS-032-005 | hero | measured | VERIFIED | Badge "10K+ already subscribed" grey glass chip 158x22 at y200-222 | proof chip
OBS-032-006 | hero | measured | WEAK | Headline dark ink #030f17 2 lines, ascender-to-baseline 43 px => cap ~38 => ~55 px at 1200 (~66 @1440), pitch 58 (LH ~1.05), width 484 (40%), contrast 14.8:1; the letters "te" in "Distracted" are visibly paler, as if a glare crosses the text | cap~38
OBS-032-007 | hero | measured | VERIFIED | Sub 2 lines ~17 px in dark grey over sky and mountain noise, ~5.7:1; width 560 (47%) | 5.7:1
OBS-032-008 | hero | measured | VERIFIED | Email bar frosted glass x340-860, y452-496 (520x44) lying over the grass-and-mountain line; "Join Waitlist" white pill 102x37; the bar's right end carries horizontal smear artefacts | glass bar
OBS-032-009 | hero | measured | VERIFIED | Bottom 20% of the image (y615-776) is dark interior sill and seats: whitespace spent on a physical object, not on empty page | dark band
OBS-032-010 | hero | inferred | STRONG | The train is the idea: "Focus in a constantly distracted world" + a slow train window with one calm landscape; the image is the argument | meaning
OBS-032-011 | hero | inferred | WEAK | Image-model artefacts (smeared glass edge, warped rim) suggest an AI-generated or heavily composited scene; unverifiable | origin
OBS-032-012 | hero | observed | VERIFIED | Warm orange seats complement the sky blue at the extreme left and right edges only; they frame without competing | complement
OBS-032-013 | global | inferred | WEAK | Window view could be parallax or video; the still shows no trace | motion clue

### Critical read (about 190 words)

Railroad.ai is the outlier: the atmosphere is not a background but a physical place. The page is literally inside a train window, so the sky, the mountains and the dark metal frame form one photographed scene, and the UI floats on the glass. It is memorable and says "focus" without a word: calm landscape, moving train, a slow way to travel. Dark ink on a pale sky gives 14.8:1, so the headline stays legible in a way the white-on-blue heroes do not manage.

Expensive cues: a desaturated, real-world blue (S47), a framed composition, frosted glass for the bar and nav, one dark mass at the edges. Cheap cues: AI-style smearing at the CTA bar edge, the faded "te" in "Distracted", sub copy on a busy photo, and a nav that sits on the sky while the logo sits on the frame (two different surfaces). Removable: the "10K+ already subscribed" chip if the headline stands. Essential: the window frame as a composition, the dark ink, the calm horizon. It is also the highest-risk to implement: it needs a single high-quality photo, a safe text zone, and a mobile crop.

---

## REF-033 Monopol concept (1199 x 857)

### Observation log

OBS-033-001 | global | measured | VERIFIED | Full-bleed gradient: #49a8f4 (top) to #7ec6fd (y400) to #b4dffd (y600) to #f8fbff (bottom): saturation falls from S70 to S3 so the blue dissolves into the white page | 50% blue-hue pixels
OBS-033-002 | nav | measured | VERIFIED | Glossy black pill x172-1022, y21-75 (850x54) with a heavy soft shadow: blocky pixel-style logo in light blue, links Research, Features, Product, Community, Blog, then a dark "Sign in" pill and a light-glow "Join Beta" pill | dark on blue
OBS-033-003 | hero | measured | VERIFIED | Headline 2 lines white, T cap 41 (y197-238) => ~59 px (~70 @1440, WEAK), pitch 60 (LH ~1.02), width 660 (55% of the canvas); contrast on #5aaaed = 2.5:1 | cap=41, lh=60
OBS-033-004 | hero | measured | VERIFIED | Sub: one white line ~15 px, width 468, contrast 2.1:1 on #6ebcfa | 2.1:1
OBS-033-005 | hero | observed | VERIFIED | CTA pair: black "Apply for Beta" (#353535, 120x40) and a glass-white "How it works" (110x39) with a glow | primary + ghost
OBS-033-006 | hero | observed | VERIFIED | A ghost 3D glass block (die or domino with cylinder studs) sits tonal-lighter behind the headline and CTAs, ~10% contrast; depth without competing | ghost 3D
OBS-033-007 | hero | observed | VERIFIED | A bento of five white cards x180-1018 begins at y428 (50% down) and overlaps the hero's lower half: tall Zapier-style integration card (orange icon, toggle, Configure), Trackers Connected, "Focusing 42%", "10X Team's Productivity" with a dot pattern, Shortcut Keys bar | bento at fold
OBS-033-008 | hero | measured | VERIFIED | Numerals "42%" and "10X" have cap 47 (y578-625, y461-508), larger than the headline's cap 41 and in black on white (21:1); the numbers outshout the headline | scale clash
OBS-033-009 | hero | observed | VERIFIED | Cards: white, 1 px pale-blue border, radius ~20, soft glow shadow, padding ~20; the bento's outer edges nearly align with the nav's width (x180-1018 vs x172-1022, 8 px off) | near-aligned
OBS-033-010 | hero | observed | VERIFIED | Proof is one centred sentence under the bento: "More than 20,000 users already joined!" at y813 on near-white | proof last
OBS-033-011 | global | measured | VERIFIED | Colour: blue field, white cards, black nav and button, one orange icon (#f88727); the product UI carries the only warm accent | 1 orange
OBS-033-012 | hero | observed | STRONG | Copy flaws: "control track your tasks", "Your gateway to effortless automation connect..." run-ons; widgets (toggle, shortcut keys, big numbers) are productivity clichés | filler
OBS-033-013 | hero | inferred | STRONG | Static concept; no states, no scroll, no responsive proof | limits

### Critical read (about 190 words)

Monopol is the closest to a complete first screen in this batch: it has nav, headline, a primary and a ghost CTA, a bento that doubles as product proof, and a closing sentence of social proof, all in one 1199x857 frame. The vertical gradient that dissolves into white at the bottom is a good page-level device: the blue is spent where the headline sits and the product sits on near-white, so the bento's white cards need a border to separate. The ghost glass block adds depth without competing.

Weaknesses are clear: white headline at 2.5:1 and sub at 2.1:1; numerals at cap 47 outweigh the headline (cap 41), so the hierarchy fights itself; the bento has no dominant card; copy is filler with errors. The black glossy nav pill is the strongest object on the page and pulls the eye above the headline. Removable: the "Shortcut Keys" bar, the ghost block if it cannot be rendered cheaply. Essential: gradient-to-white handoff, bento overlapping the fold, one sentence of proof. It is a "product hero in a sky wrapper" and the weakest on writing.

---

# Batch cross-reference

## 1. Shared patterns

- Blue sky language in 7 of 11 designs (Gabrun REF-019/020/030, 027, 028, 029, 031, 032, 033 counted as 7 designs with REF-032 desaturated) plus REF-021 with a desaturated photographic sky. Hue is tightly clustered: H201-221 for every sampled sky (OBS-019-024, OBS-027-001, OBS-028-002, OBS-029-012, OBS-031-001, OBS-033-001, OBS-032-003). Saturation varies 47-100.
- Floating pill nav in 7 of 11 designs (REF-019, 023, 024, 028, 029, 032, 033): OBS-019-007, OBS-023-002, OBS-024-002, OBS-028-003, OBS-029-002, OBS-032-004, OBS-033-002.
- White card UI floating on the atmosphere, often fanned or cropped: OBS-019-008, OBS-028-007, OBS-029-005, OBS-033-007, OBS-024-009.
- Centred stack (eyebrow chip, headline, sub, one or two pills): all except REF-021 (left column + plane) and REF-026 section-3 (asymmetric header).
- Large tight headlines: LH 0.9-1.05 in REF-022, 023, 024, 029, 033 (OBS-022-005, OBS-023-004, OBS-024-003, OBS-029-003, OBS-033-003) versus 1.25-1.4 in REF-019 and REF-031 (OBS-019-003, OBS-031-004).
- Headline measure is narrow: 30-55% of the viewport in the lead heroes (OBS-022-005 30%, OBS-023-004 31%, OBS-021-005 31%, OBS-029-003 39%, OBS-032-006 40%, OBS-028-004 44%, OBS-024-003 50%, OBS-033-003 55%).
- Product or proof is cropped by the fold: OBS-019-008, OBS-024-006, OBS-023-008, OBS-022-013, OBS-030-007.
- Concept limits: none shows a second viewport at a different width; REF-025 and REF-026 are the only mid-page evidence.

## 2. Contrasts

| Axis | Group A | Group B |
|---|---|---|
| Headline colour | White on sky: 1.5-3.7:1 (OBS-019-004, OBS-027-005, OBS-028-013, OBS-029-004, OBS-031-009, OBS-033-003) | Dark ink on light: 12.9-18.9:1 (OBS-021-008, OBS-022-005, OBS-023-004, OBS-024-003, OBS-032-006) |
| Where saturation lives | Hero panel peaks, page releases to white (OBS-019-023 56% vs 19%; OBS-028-002 71% vs 27%) | Neutral page, colour inside product or one CTA (OBS-023-013, OBS-024-014, OBS-022-016) |
| What the visual is | Floating UI cards (OBS-019-008, OBS-028-007, OBS-033-007) | The place or object is the product (OBS-023-008 globe, OBS-027-008 desktop, OBS-032-001 train) |
| Sky meaning | Sky = metaphor: travel, bliss, focus (OBS-029-014, OBS-027-010, OBS-032-010, OBS-021-004) | Sky = mood on payments/productivity (OBS-019-024, OBS-031-010, OBS-033-001) |
| Nav | Floating pill, 7 of 11 | Inline or transparent bar (REF-021, 022, 031) |

## 3. Outliers

- REF-032 Railroad.ai: the page is inside a photographed scene (OBS-032-001/002); the only design with a physical frame and a dark mass at the edges.
- REF-023 ContextCon: no sky, one orange hue, a map globe as horizon (OBS-023-006, OBS-023-008).
- REF-022 WorkOS Atlas: neutral, state-driven hero where colour appears only for the security event (OBS-022-010, OBS-022-016).
- REF-027 Windows XP: the wallpaper is hero and product at once (OBS-027-002, OBS-027-008).
- REF-031 Paywize shares the headline template and email-pill hero with REF-019 (OBS-031-010): treat the pair as one lineage, not two data points.

## 4. Atmospheric-sky dissection

Evidence base: the sky group is REF-019/030/020, 021, 027, 028, 029, 031, 032, 033. Blue-hue pixel share: REF-019 19% of the page and 56% of the hero (OBS-019-023); REF-028 27% / 71% (OBS-028-002); REF-029 88% (OBS-029-001); REF-031 91% (OBS-031-001); REF-027 80% (OBS-027-001); REF-033 50% (OBS-033-001); REF-032 16% (desaturated, OBS-032-003); REF-021 hero 5% (grey-blue, S12-21, OBS-021-008).

### Transferable principles (evidence for)

1. Depth through an image plane. A background plane (sky, photo, wallpaper, window) with UI in front gives parallax-like depth without 3D tooling. Occlusion beats shadow: cards overlap line 3 of the Capsule headline (OBS-029-004/005) and a cloud bank in flowpay (OBS-028-007); Gabrun's lower cards dissolve into the blue (OBS-019-008). 
2. One dominant hue, tonal range only. Every sampled sky stays within H201-221 (OBS-019-024, OBS-028-002, OBS-029-012, OBS-033-001) and moves in value, from #d3e7f9 to #4179db inside a single hero. Second colours are rare and functional: black CTA, one orange icon (OBS-033-011), green status chips (OBS-019-024).
3. White surfaces on atmosphere. White cards and pills read as the highest-contrast objects, so they carry the action: the Paywize email pill (OBS-031-005), the Capsule download pill (OBS-029-008), the Gabrun centre card (OBS-030-012). White is the accent in OBS-029-012.
4. Edge-loaded atmosphere, clear text lane. Cloud banks, hills and frames sit at the edges and leave the centre calm: OBS-029-010, OBS-028-002, OBS-031-006, OBS-032-002. Transferable as "texture to the periphery, copy lane clear".
5. Saturate the peak, release below. The hero is the colour climax and the rest of the page goes near-white: OBS-019-023, OBS-028-014, OBS-033-001 (blue to #f8fbff).
6. Atmosphere as story when it has a reason. Travel (OBS-029-014), bliss wallpaper (OBS-027-010), train window for focus (OBS-032-010), plane crossing the frame (OBS-021-004). Here the sky replaces a product screenshot with a meaning.

### Trend / cliché (evidence against)

1. White headline on sky fails contrast: 1.5-3.7:1 in 5 of 8 sky designs (REF-019, 027, 028, 031, 033; 1.5:1 in Gabrun) and 4.2 falling to 2.0:1 down the three lines of REF-029; the dark-ink designs reach 12.9-18.9:1 (OBS-019-004, OBS-027-005, OBS-033-003 vs OBS-022-005, OBS-024-003). The look costs readability.
2. Floating glass pill nav: 7 of 11 designs (OBS-019-007, OBS-023-002, OBS-024-002, OBS-028-003, OBS-029-002, OBS-032-004, OBS-033-002).
3. Double-border white glass cards with invented numbers ($3,050.00, 42%, 10X, EUR 8,250): placeholder data that proves nothing (OBS-019-026/027, OBS-033-012, OBS-028-007).
4. Category-agnostic: the same sky wraps payments (REF-019, 028, 031), productivity (033), travel (021, 029), an OS (027) and focus (032). When one backdrop fits everything it signals a style, not a point of view; REF-031 and REF-019 even share a headline (OBS-031-010).
5. Generated or stock-looking cloud art: mirror-symmetric banks (OBS-029-010), anime-style streaks on a payments brand (OBS-031-006), image-model smearing (OBS-032-011).
6. Faint grid and light-beam overlays at <10% contrast (OBS-019-009, OBS-030-008, OBS-030-009, OBS-031-007): decoration with no job.
7. Thin white headline weights with glow (OBS-027-005, OBS-029-003) work only over clean sky; they do not survive a busy patch of cloud.

Counter-evidence that a sky is not required to feel expensive: REF-022, 023 and 024 reach the same premium level with a #f7f7f7-range page, near-black ink at 17.6-18.9:1 and one accent (OBS-022-016, OBS-023-006, OBS-024-014).

## 5. Candidate principles

Each is labelled and cites OBS IDs.

1. [universal] Headline contrast first. Set the hero H1 at 4.5:1 or better against its actual background; if white text goes on a gradient, darken the zone behind it rather than keep the airy bg. Evidence: 1.5-3.7:1 failures (OBS-019-004, OBS-027-005, OBS-033-003, OBS-028-013) vs 12.9-18.9:1 successes (OBS-021-008, OBS-022-005, OBS-023-004, OBS-024-003).
2. [universal] Tight headline leading at display size. LH 0.9-1.05 with a narrow measure (30-55% of the viewport width) looks expensive and keeps two lines compact; LH 1.3-1.4 looks template-like. OBS-022-005, OBS-023-004, OBS-024-003, OBS-029-003, OBS-033-003 vs OBS-031-004, OBS-019-003.
3. [universal] One action colour, repeated. The same hue marks nav CTA, hero CTA and one accent in the visual; nothing else saturated. OBS-023-006, OBS-023-009, OBS-024-014, OBS-022-016.
4. [universal] Crop the product at the fold. A visual that is cut by the viewport or frame signals continuation and avoids a hard end: OBS-019-008, OBS-024-006, OBS-023-008, OBS-022-013, OBS-030-007.
5. [universal] Proof sits within one thumb of the CTA. Risk reversal or live counts directly below the button: OBS-024-005 (15 px), OBS-023-007 (40 px), OBS-019-011 (hero to trust 60 px).
6. [contextual] Spend the saturation on the hero, release below. A single colour peak then near-white sections; best when the product is bright. OBS-019-023, OBS-028-002, OBS-028-014, OBS-033-001.
7. [contextual] Depth by occlusion: cards overlap the headline base or the image plane, and a text line can fade into the atmosphere. OBS-029-004, OBS-029-005, OBS-028-007, OBS-019-008.
8. [contextual] Make the atmosphere carry the story when there is no product UI: framed window, wallpaper, plane crossing the frame, horizon globe. OBS-032-002, OBS-027-008, OBS-021-004, OBS-023-008. Requires a licensed, art-directed image and a safe text zone.
9. [contextual] Show a process in one frame: frozen mid-state UI (scan line, fading rows, toast) or a state change (ghost tile becomes active with a green perimeter). OBS-026-008, OBS-022-010, OBS-022-015. Motion is inferred, not observed.
10. [contextual] A raised centre card in a trio shows selection as elevation, with flanks clipped or pale. OBS-019-015, OBS-021-011, OBS-020-006 (survives at 0.655x).
11. [contextual] Stats with attached proof chips, including a risk-reversal zero ("0 bank accounts"). OBS-025-005, OBS-025-007, OBS-025-008.
12. [brand-specific] Inline brand glyph in the headline ("with [logo] Gabrun") and ghost numerals in a collapsed stepper (OBS-019-005, OBS-026-003): distinctive but not transferable without the brand.
13. [brand-specific] Dark phone on a light page plus a greyed cancelled tile and a pile of faded tiles: a literal visual of "zombie subscriptions" (OBS-024-007, OBS-024-008, OBS-024-009).
14. [trend] Floating pill nav with blur, in 7 of 11 designs; treat it as a default to question, not a decision (OBS-019-007, OBS-023-002, OBS-029-002, OBS-033-002).
15. [trend] White frosted cards with invented round numbers over blue gradients and faint grids (OBS-019-025/026/027, OBS-033-012, OBS-031-007): this is the cliché layer; what remains once it is removed is the atmosphere principle in section 4.

Layout facts for the skill (WEAK, concepts): section pauses of ~80-150 px @1440 in Gabrun (OBS-019-021) and ~215-225 px in CentryAI (OBS-025-010, OBS-026-011); both read as premium, the larger pause is airier and demands fewer sections per screen. The fluid-headline/fixed-container split (OBS-022-012) is a live-capture fact with two measurements.

## 6. Inventory corrections (also recorded in YAML)

- REF-023: site is ContextCon (wordmark reads CONTEXT / CON), STRONG; was "unknown".
- REF-025 / REF-026: tiles exist (2 each); REF-026 spans how-it-works, a feature carousel and an alternating "AI inbox scanner" section, not only "how it works"; REF-025 spans hero, stats and the start of how-it-works.
- REF-029: the " (1)" copy is byte-identical (verified with cmp).
- REF-021: nav wordmark UIXSHUVO, copy brand "SkyWings".
- REF-022: viewport capture 1853x990 (not full page); differs from REF-002 in animation state, icon set and headline width (fluid type).
- REF-024: frame is exactly 1440x1024, so its px are 1:1 for a 1440 frame.
