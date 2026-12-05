# Visual excellence rubric

A diagnostic instrument, not a badge. Score each dimension 0–5 from the captured page and the code, write the evidence beside the score, and never average your way to approval.

## Scale

| Score | Meaning |
|---|---|
| 0 | Missing or broken |
| 1 | Actively harms the page |
| 2 | Weak: noticeable problems a user would feel |
| 3 | Competent but generic: correct, interchangeable with hundreds of pages |
| 4 | Distinctive and well executed: intentional, specific to this brand, few flaws |
| 5 | Exceptional: memorable, crafted in the details, could sit beside the reference corpus |

2 and 4 sit between the anchors below. **3 is not a pass for the core design dimensions** (marked ★): competent-but-generic is the failure this system exists to prevent.

## Dimensions and anchors

| # | Dimension | 1 | 3 | 5 |
|---|---|---|---|---|
| 1 ★ | Visual identity & originality | Template look; nothing could not be swapped for another brand | Coherent but interchangeable: palette, type and layout seen everywhere | A recognizable art direction you could identify from a cropped section; one or more signature moves owned by this brand |
| 2 ★ | Hero quality | No clear focal point; headline, visual and buttons compete; or the product is unexplained | Clear headline + CTA + visual in a standard arrangement; fold handled but unremarkable | One dominant focal point, deliberate fold, product understood in 5 s, an image you remember after closing the tab |
| 3 ★ | Typography | Default or mismatched faces, poor line breaks, cramped or loose leading, no scale | Sensible pairing and scale; some awkward breaks, untuned tracking at display sizes | Type carries the voice: tuned tracking/leading per size, intentional line breaks, a clear scale, a second voice used sparingly and well |
| 4 ★ | Composition & hierarchy | Eye path unclear; equal weight everywhere; misalignment | Hierarchy readable; layouts symmetric and predictable; alignment mostly consistent | Every view has a dominant element and a clear 1-2-3 eye path; tension and balance are deliberate; alignment axes hold across sections |
| 5 | Color & surfaces | Arbitrary colours, muddy gradients, inconsistent radii/shadows | Safe palette, consistent but flat; surfaces generic (same card everywhere) | Colour spent deliberately in bounded places; light, depth and material are physically convincing; one surface language |
| 6 | Layout & spacing | Inconsistent gaps, cramped sections, broken grid | Consistent spacing scale; rhythm uniform (every section the same height and density) | Spacing system plus intentional rhythm changes (dense ↔ airy), one deliberate grid break, edges and gutters exact |
| 7 ★ | Asset quality & art direction | Placeholder, stock cliché, blobs, fake 3D, broken crops | Clean but generic assets (stock-like UI cards, icon grids) | Assets are specific to the product, high fidelity, consistently lit and styled; they carry the identity |
| 8 | Section storytelling | Random section stack; repeated card grids; no arc | Logical order (problem → features → proof → CTA) told with the same anatomy every time | A narrative with escalation and variety; each section has a distinct job and form; the ending lands |
| 9 | Motion & interaction | Janky, distracting, or blocks content; no states | Basic hovers/fades applied uniformly | Motion explains or delights at chosen moments; consistent timing system; crisp press/hover/focus; reduced-motion honoured |
| 10 | Responsive refinement | Overflow, broken layout, unreadable on mobile | Works on mobile by stacking; identity diluted | Mobile is composed, not collapsed: re-prioritized content, retuned type, the signature survives |
| 11 | Engineering quality | Console errors, dead CTAs, missing assets, unmaintainable code | Works; some duplication, magic numbers, heavy dependencies | Semantic, tokenized, componentized; smallest dependencies that achieve the result; no errors |
| 12 | Accessibility & performance | Fails contrast/keyboard; heavy, slow, layout shift | Meets basics (alt, contrast on body, focus visible); weight acceptable | Full keyboard + visible focus, contrast everywhere incl. over images, reduced motion/transparency, fast first view, budgets met |
| 13 ★ | Messaging & conversion clarity | Unclear what it is, who it is for, or what to do | Clear but generic copy ("powerful", "seamless"), CTA present | Specific, believable, brand-voiced copy; a clear action hierarchy (one primary, any secondary visibly lesser) repeated at the right moments; proof where doubt arises |

Dimension 13 is judged on four sub-criteria, each noted in the finding text: **A. clarity** (what, for whom, why now — readable in 5 s), **B. specificity** (nouns, numbers, mechanism a competitor could not sign), **C. action architecture** (primary vs secondary weight, CTA cadence down the page, the ending), **D. proof integrity** (every claim traceable to supplied facts). Any invented fact — customer, number, rating, award, quote — presented as real caps dimension 13 at 2 and is a HIGH finding. Editorial or manifesto pages may defer the CTA; they still need one unmistakable action by the end.

★ = core design dimension.

## Verdict thresholds (scores are necessary, never sufficient)

- **REJECTED** if any of: an unresolved CRITICAL or HIGH finding; any dimension ≤ 2; any ★ dimension ≤ 3; a MUST rule FAIL without an accepted exception; the design direction not meaningfully achieved.
- **APPROVED WITH DOCUMENTED LIMITATIONS** only when every threshold above is met for everything that could be inspected, and the remaining gaps are genuine limitations: a verification tool that does not exist in the environment, or an asset that cannot be obtained, with the best feasible alternative built and the gap stated to the user. A known defect (broken mobile layout, missing focus states) is never a limitation.
- **APPROVED** when all thresholds are met, every ★ dimension is ≥ 4, no MEDIUM finding remains that the reviewer judges cheap to fix, and nothing material is NOT VERIFIED.
- Anything else is **REJECTED (fix first)**. No threshold above trips, but approval is blocked by an open MEDIUM that the reviewer judges cheap to fix, or by a regression a correction introduced. Name exactly those items. The next round fixes only them, and the re-review checks only them plus regressions. It is not an approval, and the open items are not limitations. (Added in 1.1.0: a benchmark reviewer reached this state and found no verdict for it.)
- A high average never compensates for a failed hero, weak typography, generic imagery or repetitive sections. Visual polish never compensates for broken function, and vice versa.

## REFINE mode and locked identities

When the user keeps an existing identity (BRAND-001, BRAND-007), the thresholds above still apply to the result, but the ★ "Visual identity & originality" score measures **elevation within the locked tokens** — a sharper signature, more coherence, better craft — not distance from the anti-default list. Traits on the keep-list (e.g. a warm paper field and a serif the brand already owns) are never findings by themselves (ANTI-001 defers to BRAND-001). The report compares every dimension with the baseline review: a dimension that got worse is a finding; the work is approved only if the weakest baseline dimensions improved.

## Taste criteria (judged in the taste critique, defined operationally)

| Criterion | It is present when… | Test |
|---|---|---|
| Sophistication | Decisions are subtle and layered (tuned tracking, optical alignment, restrained palette) rather than loud | Zoom to 200 %: do details hold up? |
| Originality | At least one move is not a stock pattern of the genre | Name the template this resembles; if you can name it exactly, originality is low |
| Distinctiveness | A cropped section is attributable to this brand | Cover the logo; is it still this brand? |
| Visual coherence | One type system, one surface language, one motion language, one colour logic top to bottom | List the radii, shadows, accent colours used; more than the system defines = incoherence |
| Art direction | Imagery, type and colour share a point of view (light, era, material, mood) | Can you state the art direction in one sentence that every asset obeys? |
| Restraint | Everything present earns its place; nothing decorative competes with the message | Remove one element per section: does anything improve? |
| Craftsmanship | Edges, alignments, crops, states and transitions are exact | Inspect 10 random details at 100 %: count defects |
| Attention to detail | Small things are finished: line breaks, icon alignment, hover/focus, empty states, footer | Read the page bottom-up; the last third gets the same care as the hero |
| Emotional impact | The page makes the reader feel the intended thing (calm, excitement, trust, delight) | State the intended feeling from the direction doc; does the hero deliver it in 5 s? |
| Brand appropriateness | The aesthetic fits the product, audience and price point | Would the target customer trust this with their money/data? |

Write the taste critique in plain language: what is excellent, what is average, what is generic (name the template), and the one or two changes that would make it exceptional.
