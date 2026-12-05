# COMPLETION REPORT — <project> — build <n> (QA-007)

> Written by the builder for the independent reviewer. Claims to verify, not evidence. Every claim names the command or file that proves it.

`READY FOR INDEPENDENT REVIEW`

- **Mode:** BUILD | REFINE (locked identity: <keep-list or "none">)
- **Entry:** <file or URL> · **How to run it:** <static file | `npm run dev` on port N | build + preview command>
- **Direction:** docs/landing/DESIGN-DIRECTION.md (archetype · chosen concept · signature in one line)
- **Plan:** docs/landing/IMPLEMENTATION-PLAN.md · **Self-critique:** docs/landing/SELF-CRITIQUE.md

## QA runs (paths under .landing-qa/)
| Run | Command | FLAGS line (verbatim) |
|---|---|---|
| default | `python <skill dir>/scripts/capture.py <entry> .landing-qa/self-<n> --viewports desktop,tablet,mobile` | |
| reduced motion | `… --reduced-motion --viewports desktop,mobile` | |
| no JS | `… --no-js --viewports desktop --frames ""` | |
| snippets | `… --frames "" --eval <skill dir>/review/qa-snippets.js` | key fields: |
| dark / forced colours (if shipped) | `… --dark` / `… --forced-colors` | |

## FLAGS fixed or justified
| Flag | Fixed how (file:line) / why it stays |
|---|---|

## Assets and dependencies
| Asset or library | Source / licence (provenance record) | Weight | Fidelity vs. intent (F1–F4) |
|---|---|---|---|

## Known limitations and NOT VERIFIED
<what could not be done or checked, and why — stated plainly>
