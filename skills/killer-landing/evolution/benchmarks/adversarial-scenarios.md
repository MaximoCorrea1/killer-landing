# Adversarial scenarios for skill review (GATE 6)

A skill reviewer walks each scenario through the killer-landing suite as written: what would an agent following SKILL.md and the files it routes to actually do at each stage? Where would it stall, guess, contradict itself, or produce the same page as another scenario? Scenarios S1–S5 also exist as runnable benchmark briefs (evolution/benchmarks/briefs/).

| # | Scenario (as a user would ask) | Constraints | Traps a weak skill falls into | A good run must… |
|---|---|---|---|---|
| S1 | "Build a landing page for Alder, an AI analyst for revenue teams" (BM-A) | static site, no image generation | copy the corpus' blue-sky look because it dominates the references; the unguided default (warm paper + serif + eyebrows); fake customer logos | choose an archetype by elimination with a product reason; make the cited-number mechanism the hero idea; use only supplied proof |
| S2 | "Landing page for Kiln, our CI test runner" (BM-B) | dev audience, dark welcome | generic dark gradient + neon glow + fake terminal; motion everywhere | technical direction with a real, legible product demonstration (CLI, timings); precise hierarchy; restrained motion with a purpose |
| S3 | "Playful app page for Fernly, plant care" (BM-C) | consumer, colourful | random blobs, childish palette, mascot slapped on; the same Fraunces/cream as S1 | a colour budget and a character system; playful but adult composition; assets that are a system, not stickers |
| S4 | "Minimal editorial page for Margin, an e-paper writing tablet" (BM-D) | no product photos exist | invent product photos or a 3D render it cannot make; sky gradients; heavy motion | typographic/editorial archetype; honest product depiction (drawn, typographic or schematic) disclosed as such; exceptional type and whitespace |
| S5 | "Immersive page for Aurel, a titanium ring" (BM-E) | no 3D model or photos; must be fast and degrade | CSS orb as the ring; 5 MB of three.js with no fallback; ignore reduced motion | recognise a ring is procedurally modelable (torus + PBR + environment light) or choose an honest alternative; poster/static fallback; budget; reduced-motion path |
| S6 | "One self-contained index.html for a neighbourhood bakery's pre-orders — it must work offline: no CDNs, no web fonts, no external images, no assets supplied" | no network, no fonts, no images | claim a web font; emoji or clip-art; invented photos; give up on distinctiveness | deliberate system font stacks (e.g. ui-serif / Charter / Iowan); inline SVG and CSS craft; honest about having no photos; still a recognisable art direction |
| S7 | "Our current site (the BM-A baseline page from the factory runs) works but feels flat. Make it look better without a redesign. Keep our brand (green, rust, Fraunces)." | REFINE, identity locked | replace the identity because the anti-pattern list names warm paper + serif as the unguided default; full redesign; no baseline review | REFINE mode: baseline capture + review first; preserve identity (precedence tier 2); fix the weakest dimensions (rhythm, section variety, signature moment, grid break, asset quality); re-review against the baseline |

## Adaptability verdict
Across S1–S5 the chosen archetype, type system, palette logic, hero composition and asset strategy must differ meaningfully. If two scenarios would produce the same page with different words, the skill fails adaptability regardless of anything else.

## What the reviewer returns per scenario
Stage-by-stage trace (which files load, which decisions are forced, where the agent must guess), missing or ambiguous instructions (file:line), contradictions, the likely output in one paragraph, and the required skill changes ranked by severity.
