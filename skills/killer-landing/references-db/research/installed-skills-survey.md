# Installed skills and tools survey (landing-page workflow)

Surveyed 2026-12-02. Read-only. 957 SKILL.md files exist under `~/.claude/skills` and `~/.claude/plugins/cache` (many are duplicates or posthog/aso noise). Only the ones a landing-page workflow could call are covered.

Path roots: `U` = `~/.claude/skills`, `P` = `~/.claude/plugins/cache`.

Legend. Relevance: H/M/L. Use: **invoke** (call by name), **ref** (read by path, copy rules into the new skill), **ignore**.
"Listed" = appears in this session's available-skill list. Unlisted skills can only be read by path.

## 1. Summary table

### Design and UI

| Skill | Invocation name | Path | What it does | Rel | Use | Overlaps with |
|---|---|---|---|---|---|---|
| impeccable 4.0.4 | `impeccable:impeccable` (listed) | `P\decksmith\impeccable\4.0.4\plugin\skills\impeccable\SKILL.md` (85L + `reference/` 35 files, `scripts/`) | Design director: modes (Persuade/Operate/Read/Experience), new-work flow, craft floor with hard bans, critique/audit/polish/animate/typeset/layout commands, optional comp generation, detector | H | invoke | frontend-design, design-review, design-consultation, taste-skill |
| frontend-design (official) 1.1.1 | `frontend-design` (NOT listed this session; invoke name unverified) | `P\claude-plugins-official\frontend-design\1.1.1\skills\frontend-design\SKILL.md` (71L) | Anti-template direction: 4-6 hex palette, type roles, ASCII wireframes, plan-then-review-then-build, list of AI-default looks | H | ref (or invoke) | impeccable, taste-skill, design-review |
| landing-page | `landing-page` (listed) | `U\landing-page\SKILL.md` (208L) | Generic one-offer page structure, layout types A-D, headline/CTA formulas, SEO/AEO, pitfalls, output format | H | ref (structure checklist) | copywriting, cro, building-landing-home |
| better-ui | `better-ui` (listed) | `U\better-ui\SKILL.md` (133L) + surfaces/animations/enter-exit/icon-transitions/icons/performance.md | Exact values: concentric radius, shadows over borders, 0.96 press, 100ms stagger, exit values, reduced-motion, hover-capable gating | H | ref (polish gate) | emil-design-eng, baseline-ui, motion-design |
| better-layout | `better-layout` (listed) | `U\better-layout\SKILL.md` (97L) + 2 refs | Grouping by space, alignment edges, one primary action, 100dvh, `minmax(0,1fr)`, safe-area, container queries, growth/RTL | H | ref | impeccable layout, baseline-ui |
| baseline-ui | `baseline-ui` (listed) | `U\baseline-ui\SKILL.md` (85L) | Tailwind/motion-react slop guard: MUST/NEVER list | M | ref, with care (conflicts) | better-ui |
| modern-web-guidance 1.0.3 | `modern-web-guidance:modern-web-guidance` (listed) | `P\claude-plugins-official\modern-web-guidance\1.0.3\skills\modern-web-guidance\SKILL.md` (83L) | Search/retrieve current web-platform guides via npx (dialogs, view transitions, scroll-driven animation, CWV, forms) | H | invoke first for any HTML/CSS/JS | frontend-ui-engineering, agent-skills:webperf |
| agent-skills frontend-ui-engineering | `agent-skills:frontend-ui-engineering` (listed) | `P\addy-agent-skills\agent-skills\0.6.12\skills\frontend-ui-engineering\SKILL.md` (340L) | Component structure, "Avoid the AI Aesthetic" table, a11y, breakpoints 320/768/1024/1440 | M | ref | frontend-design, baseline-ui |
| design-review (user = gstack copy) | `design-review` (listed) | `U\design-review\SKILL.md` = `U\gstack\design-review\SKILL.md` (1969L, byte-identical; gstack has extra `.tmpl`) | Visual audit then fix loop with scores, slop grade, Landing page rules, 30 detector ids, one commit per fix | H | invoke after build | impeccable critique, qa |
| design-html | `design-html` (listed) | `U\design-html\SKILL.md` (877L) | Turns approved mockup into "Pretext-native" HTML, 3-viewport verify, slop gate | M | ignore (Pretext dependency, mockup-driven) | impeccable, design-shotgun |
| design-shotgun | `design-shotgun` (listed) | `U\design-shotgun\SKILL.md` (913L) | AI mockup variants + comparison board + feedback loop (needs `design.exe` + OpenAI key) | M | ignore until image gen works | impeccable visualize.md |
| design-consultation | `design-consultation` (listed) | `U\design-consultation\SKILL.md` (829L) | Interview, optional web research, proposes full design system, writes DESIGN.md | M | ref | impeccable init/document |
| plan-design-review | `plan-design-review` (listed) | `U\plan-design-review\SKILL.md` (1240L) | Rates a plan 0-10 per design dimension; hard-STOP scope gate asks what to review first | L | ignore | design-review |
| lobe-ui | `lobe-ui` (listed) | `U\lobe-ui\SKILL.md` (349L) | LobeHub React component library lookup | L | ignore | building-landing-home |
| building-landing-home | `building-landing-home` (listed) | `U\building-landing-home\SKILL.md` (164L) | Compose home from `@lobehub/ui/awesome` components only | L | ignore (unless that library is chosen) | landing-page |
| taste-skill (plugin, 13 skills) | NOT listed; read by path | `P\taste-skill\taste-skill\1.0.0\skills\taste-skill\SKILL.md` (1206L), also `imagegen-frontend-web`, `image-to-code-skill`, `redesign-skill`, `soft-skill`, `minimalist-skill`, `gpt-tasteskill` | Landing-specific anti-slop with 3 dials (VARIANCE/MOTION/DENSITY), AI tells, pre-flight check | M | ref | frontend-design, impeccable |
| compound-engineering frontend-design | `compound-engineering:...` not listed | `P\every-marketplace\compound-engineering\2.65.0\skills\frontend-design\SKILL.md` (258L) | A second, different skill also named frontend-design | L | ignore | frontend-design |

### Motion

| Skill | Invocation | Path | What it does | Rel | Use | Overlaps |
|---|---|---|---|---|---|---|
| motion-design | `motion-design` | `U\motion-design\SKILL.md` (315L + director/, reference/, patterns/) | LottieFiles motion theory: personality archetypes, duration table, MD3 easing, 1/3 rules, stagger budgets | M | ref (duration/stagger tables only) | emil, better-ui |
| emil animate | `emil:animate` | `P\emilkowalski\emil\cdc447ac47ad\skills\animate\SKILL.md` (209L + RECIPES.md) | Builds one animation by gate: frequency, purpose, tool, property, curve, interrupt, exit | H | invoke per animation | better-ui, motion-design |
| emil choreograph | `emil:choreograph` | `...\skills\choreograph\SKILL.md` (170L + RECIPES.md) | Multi-element timing: stagger, sequence, what stays still | H | invoke for hero entrance | motion-design |
| emil improve-animations | `emil:improve-animations` | `...\skills\improve-animations\SKILL.md` | Read-only audit plus plans for other agents | M | invoke on review | review-animations |
| emil find-animation-opportunities | `emil:find-animation-opportunities` | `...\skills\find-animation-opportunities\SKILL.md` | Read-only; max 5-7 suggestions, rejects most | M | invoke once on finished page | impeccable animate |
| emil animation-performance | `emil:animation-performance` | `...\skills\animation-performance\SKILL.md` | Jank diagnosis, composite-only, will-change | M | invoke on jank | gsap-performance |
| emil animation-vocabulary | `emil:animation-vocabulary` | `...\skills\animation-vocabulary\SKILL.md` | Names effects ("Pop in", "Rubber-banding") | L | ref for prompts | none |
| emil gestures | `emil:gestures` | `...\skills\gestures\SKILL.md` | Drag/swipe/sheet 1:1 tracking | L | ignore (landing rarely needs) | apple-design |
| emil break-ui | `emil:break-ui` | `...\skills\break-ui\SKILL.md` | Worst-case data stress test | L | ignore | none |
| emil remove-animations | `emil:remove-animations` | `...\skills\remove-animations\SKILL.md` | Subtract-only cleanup | M | invoke if over-animated | none |
| emil-design-eng / apple-design | `emil-design-eng`, `apple-design` (also `emil:` copies) | user copies `U\emil-design-eng`, `U\apple-design`; newer in plugin dir (descriptions differ) | Polish philosophy; Apple-style springs, materials, typography | M / L | ref | better-ui |
| gsap-core | `gsap-skills:gsap-core` | `P\gsap-skills\gsap-skills\1.0.0\skills\gsap-core\SKILL.md` (254L) | tweens, easing, stagger, `gsap.matchMedia()` reduced-motion | H | invoke if GSAP chosen | gsap-timeline |
| gsap-scrolltrigger | `gsap-skills:gsap-scrolltrigger` | `...\gsap-scrolltrigger\SKILL.md` (296L) | pin, scrub, batch, horizontal scroll, refresh | H | invoke for scroll sections | none |
| gsap-react / frameworks | `gsap-skills:gsap-react`, `gsap-frameworks` | `...\gsap-react\SKILL.md` (135L), `gsap-frameworks` (266L) | `useGSAP`, scope, `contextSafe`; Vue/Svelte | M (if React/Next) | invoke if framework | none |
| gsap-timeline / plugins / performance / utils | `gsap-skills:gsap-*` | same dir | sequencing; SplitText, Flip, ScrollSmoother (all free); perf; utils | M | invoke as needed | emil performance |
| huashu-art-motion | `huashu-art-motion` | `U\huashu-art-motion\SKILL.md` (157L, Chinese) | Video/art animation: 36 styles, voiceover render engine | L | ignore | hyperframes, remotion |

### Copy and conversion (marketing-skills 2.11.29, `P\marketingskills\marketing-skills\2.11.29\skills\<name>\SKILL.md`)

| Skill | Invocation | What it does | Rel | Use | Overlaps |
|---|---|---|---|---|---|
| copywriting (295L, refs/ai-tells.md, copy-frameworks.md) | `marketing-skills:copywriting` | Page copy with a banned "AI tells" list, claim-support rule, 2-3 alternatives output | H | invoke | landing-page copy section, copy-editing |
| cro (198L, refs/form.md, experiments.md) | `marketing-skills:cro` | 7-dimension page diagnosis; Quick Wins / High-Impact / Test Ideas | H | invoke on draft | landing-page, design-review |
| copy-editing (489L) | `marketing-skills:copy-editing` | Line-edit existing copy, de-slop | M | invoke after copywriting | copywriting |
| marketing-psychology (455L) | `marketing-skills:marketing-psychology` | Cognitive-bias catalogue | M | ref only | cro |
| offers (155L) | `marketing-skills:offers` | Value stack, guarantee, risk reversal | M | invoke if offer undefined | landing-page risk reversal |
| site-architecture, signup, popups | `marketing-skills:*` | IA; signup flow; popup copy | L | ignore | cro |
| seo-page / seo-schema / seo-sxo / seo-images | `claude-seo:*` | single-URL SEO review; JSON-LD; intent mismatch; image alt/size | M | invoke at ship | landing-page SEO section |

### QA and browser

| Skill | Invocation | Path | What it does | Rel | Use |
|---|---|---|---|---|---|
| browse | `browse` | `U\browse\SKILL.md` (477L) = `U\gstack\browse` | Drives Aside (macOS only) else gstack headless `$B`; has `responsive`, `screenshot`, `viewport` | H | invoke, but see Section 3 for the Windows fix |
| qa | `qa` | `U\qa\SKILL.md` (792L) | Test, fix with atomic commits, re-verify | M | ref |
| qa-only | `qa-only` | `U\qa-only\SKILL.md` (603L) | Report-only QA | M | invoke on built page |
| browser-testing-with-devtools | `agent-skills:browser-testing-with-devtools` | `P\addy-agent-skills\agent-skills\0.6.12\skills\browser-testing-with-devtools\SKILL.md` (317L) | Chrome DevTools MCP workflow: console, network, perf, a11y | M | ref only. MCP `chrome-devtools` is NOT configured (0 hits in `~/.claude.json`, `settings.json`) |
| claude-in-chrome | `claude-in-chrome` | no SKILL.md on disk (built-in) | Automates the user's real Chrome via extension | L | ignore: visible window, needs extension; NOT CHECKED |

### Images and assets, authoring

| Skill | Invocation | Rel | Use |
|---|---|---|---|
| marketing-skills image (340L) | `marketing-skills:image` | M | ref. Knowledge only (model comparison, prompts, WebP/OG checklist). No tool, no script. |
| claude-seo seo-image-gen | `claude-seo:seo-image-gen` | L | ignore. Needs `nanobanana` MCP (Gemini); none configured (0 hits in settings files) |
| hyperframes media-use, object-separation, motion-broll, sound-effects, cartoon-3d-short | various | L | ignore (video) |
| skill-creator (synced) | `anthropic-skills:skill-creator` | H for authoring | invoke. `U\synced\b952ffb8-7570-48f7-b8d0-5e0de2671431_32b1ef5b-d493-440a-85d1-11631f8ff7b9\skill-creator\SKILL.md` (507L) |
| write-a-skill | `write-a-skill` | M | ref (`U\write-a-skill\SKILL.md`, 117L). Its limits are stricter than skill-creator's |
| superpowers writing-skills | `superpowers:writing-skills` | M | ref. `P\claude-plugins-official\superpowers\7.0.2\skills\writing-skills\SKILL.md` |

### Duplicates and versions

- marketing-skills: 2.11.29 (installed, read), 2.8.12, and local-scope `9125d8216e38` (has `page-cro`, no `cro`). Read the newest only.
- claude-seo: 2.5.0 in cache; `installed_plugins.json` says 2.4.2 and 1.8.2. Names stable.
- modern-web-guidance: 1.0.3 installed (83L); 0.0.194 (131L) and a temp git clone are stale.
- frontend-design: `claude-code-plugins` and `claude-plugins-official` 1.1.1 are both 71L but `diff -q` says they differ (not diffed further). compound-engineering ships a different 258L skill of the same name. Which one answers `frontend-design` was NOT CHECKED.
- impeccable 4.0.4: 15 per-harness copies (`.claude`, `.cursor`, `plugin`...); `.claude` and `plugin` are identical. Use `plugin/`.
- design-review, browse and the rest of `U\*` mirror `U\gstack\*` (identical SKILL.md).
- emil-design-eng and apple-design: user copy differs from plugin copy (plugin description is newer, adds "Use when").
- `better-typography`, `better-accessibility`, `better-colors`, `better-writing`, `better-interface` are referenced by better-ui and better-layout but are NOT installed (only better-ui, better-layout exist).

## 2. High-relevance skills: knowledge worth reusing, conflicts, when to call

### impeccable (invoke; the spine)
Call: as the design lead for a new page, first. Load `reference/new-work.md`, then `craft-floor.md` right before editing.
Needs: `PRODUCT.md`/`DESIGN.md` context (`node <skill>/scripts/context.mjs` once per session); `concept-seed.mjs` is a required dice roll when making a new visual world.
Quotes:
- Mode: "**Persuade:** the visitor decides and acts; design is the product. Landing pages, marketing, campaigns, pricing."
- "Verify in bounded passes, not a loop ... Build fully, inspect once with a batched round (desktop and mobile together on the web)... confirm with at most one more round, and stop polishing."
- Craft floor values: "body measure 65-75ch, display max 6rem, tracking floor -0.04em, balanced headings"; "Contrast: body and placeholder text >=4.5:1, large text >=3:1"; "Motion: one authored moment, not scattered effects and not one identical entrance on every section. Exponential ease-out from an already-visible default."
- Hard ban: "A kicker or eyebrow above a heading. This one is a ban, not a default: no brief earns it back."
- Refuse list: gradient text; hard offset shadows outside neobrutalism; "Same-size cards of icon plus heading plus text as the page structure"; "The hero-metric template"; section numbers unless a real sequence; emoji/unicode as icons; "Light or dark picked by category" (write one sentence of use scene).
- Font blacklist for Persuade: "Fraunces, Playfair Display, Cormorant, Lora, Crimson, Newsreader, Syne, Space Grotesk, Space Mono, IBM Plex, Inter-as-display, DM Sans, DM Serif, Outfit, Plus Jakarta Sans, Instrument Sans".
- Colour: "Restrained / Committed (one saturated color carries 30-60% of the surface) / Full palette / Drenched".
- Contract: 150-word HTML comment at the top of `<body>` (THESIS, OWN-WORLD, FIRST VIEWPORT...) that must survive the build.
- Comp discipline (visualize.md): 3 comps, one approval point, "A comp is a designed surface, not a picture of the subject"; build phase one is pixel overlap with the comp. Only if image generation exists.
- "Browser surfaces: text selection, caret, custom scrollbars, focus rings, underline offset ... Theme them from the palette."
Conflicts: eyebrow ban vs building-landing-home (requires `eyebrow` per section). Its detector `scripts/detect.mjs` runs DEGRADED here ("HTML parser modules unavailable (htmlparser2, css-select, css-tree, domutils)... findings are an undercount"), so a clean detector run proves nothing until deps are installed. Writes DESIGN.md at finish, as does design-consultation: pick one owner. Spawns subagents (`impeccable-documenter`, asset producer); the orchestrator rules forbid nested dispatch, so use the "degraded/" inline paths.

### frontend-design (official; ref the thinking, not the process)
Quotes:
- "Spend your boldness in one place. Let one element be the memorable thing, keep everything around it quiet and disciplined."
- Plan first: "Color: describe the core base palette as 4-6 named hex values. Type... Layout: ... ASCII wireframes... Principles", then "review that plan against the brief before building".
- Tells to avoid: "warm cream background (near #F4F1EA) with a high-contrast serif display and a terracotta or warm-clay accent (often near #D97757)"; near-black with one acid accent; "SaaS-card kit"; "tracked-out ALL-CAPS eyebrow label above every heading"; "'->' appended to link and button text"; accenting one headline word in italic/colour.
- "fade-and-slide-up entrances on each section and hover transitions on every card are the generic default".
- "Default to line lengths of less than 80 characters."
- "Before adding numbered markers, check the content really is a sequence."
- "Where the brief pins down a visual direction, follow it exactly."
When: before layout, to produce the token/wireframe plan. Largely overlaps impeccable; keep it as a cheap pre-pass.

### landing-page (ref for the checklist; weakest on craft)
Unique: the page skeleton and the intake questions. "one offer -> one audience -> one primary action". Above the fold: headline, subheadline, one primary CTA, one proof signal, hero visual. Mid: problem/solution, 3-5 benefits, 3-step how-it-works, social proof. Bottom: FAQ 6-12, risk reversal, final CTA. Layout types A classic / B long-form / C minimal / D comparison. "Work in this order: Hero, Benefits, How it works, Proof, FAQ, Final CTA... don't rebuild the whole page each time." Indexing: ad-only or time-bound pages get `noindex`. Output format list at the end.
Conflicts: its default skeleton is exactly the "cookie-cutter section rhythm" design-review flags; "Benefits (3-5)" invites the 3-card grid impeccable refuses. Use it for content coverage, not layout.

### marketing-skills:copywriting (invoke for all page text)
Quotes: "Claims Must Be Supportable... name the claim, say why it falls short, offer the closest supportable alternative, and state exactly what evidence would unlock the original". "No AI Tells": contrast reveals ("It's not X, it's Y"), negation lists, trailing pile-ons, self-answered questions, stock openers, "Em dashes in short copy. Headlines, subheads, ads, social posts, and subject lines use none." "Swap test: if a line would work unchanged on a competitor's site, rewrite it... flag `[NEED: differentiator]`." Weak CTAs: "Submit, Sign Up, Learn More, Click Here, Get Started". Output: copy + annotations + "2-3 options" per headline/CTA. Reads `.agents/product-marketing.md` first if it exists.
Conflicts: building-landing-home uses "Get Started" as the primary action label. frontend-design/impeccable only say CTAs name their action.

### marketing-skills:cro (invoke on the draft)
7 dimensions in impact order: value proposition clarity (5-second test), headline, CTA, visual hierarchy, trust signals ("near CTAs and after benefit claims"), objection handling, friction. Output: Quick Wins / High-Impact Changes / Test Ideas / Copy Alternatives. "Landing Page CRO: message match, single CTA (remove navigation if possible), complete argument on one page".

### better-ui (ref as the polish gate; exact values)
Quotes: "`cubic-bezier(0.2, 0, 0, 1)` is not `cubic-bezier(0.4, 0, 0.2, 1)`, and `0.96` is not `0.95`." "A pressed button scales to `0.96` over `150ms` with `ease-out`." Stagger "`100ms` apart, each entering with opacity, `4px` of blur and `12px` of `translateY` over `300ms` with `ease-out`." Exit: "`4px` of blur and a fixed `-12px` `translateY` over `150ms`". "outer radius is the inner radius plus the padding plus any border width." Image outline "`oklch(0 0 0 / 0.1)` in light mode and `oklch(1 0 0 / 0.1)` in dark". Never `transition: all`. `will-change` "only after you see first-frame stutter". Hover only inside `@media (hover: hover)`. Icon stroke "from `1.5px` at 400 to `2.5px` at 700". Has a "Before you finish" detection table and a findings format (Severity/Location/Before/After/Why, ends `Block`/`Approve`).
When: after build, as a lint pass on CSS. Pair with better-layout table (`100dvh`, `width:100vw`, `minmax(0,1fr)`, `scroll-padding-block-start`, "Clipping or overlap at 320px width or 200% zoom is always HIGH").

### design-review (invoke after build; audit and grade)
Unique: Landing page rules block and slop list. "Hero: full-bleed, edge-to-edge, no inset/tiled/rounded variants"; "Hero budget: brand, one headline, one supporting sentence, one CTA group, one image"; "No cards in hero"; "two text faces max (plus a mono for data and code)"; "NEVER use small, low-contrast type (body text < 16px or contrast ratio < 4.5:1)". 7 hard rejection criteria (generic SaaS card grid first impression, carousel with no narrative...), 7 YES/NO litmus checks, Design Score + AI Slop grade A-F, responsive shots at 375/768/1440, "Responsive is design, not just 'not broken.'" 30 detector ids include `[marquee]`, `[kicker-above-heading]`, `[hero-eyebrow-chip]`, `[cream-palette]`, `[oversized-h1]`.
Caveats: 137 KB file, mostly gstack preamble (telemetry, learnings, AskUserQuestion protocol). Fix loop wants a clean git tree and one commit per fix; killer-landing is NOT a git repo, so use audit phases only or the report-only equivalent. Browser step defaults to Aside (macOS); see Section 3.

### emil animate + choreograph (invoke for each motion decision)
Quotes: frequency gate "100+ times/day... **No animation. Ever.**"; "Never `scale(0)`. Start from `scale(0.9-0.97)` + `opacity: 0`"; "Never `ease-in` on UI."; curves `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`, `--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)`, `--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1)`; "Cheapest tool that works" (CSS transition, `@starting-style`, CSS animation, WAAPI, Motion); "Reduced motion and hover gating ship with the animation". choreograph: "Marketing and first-run moments get more room. A hero or personal site can run 100-150ms steps on 0.5-0.6s entrances and read as a wave."
Gotcha: several emil skills open with a forced reply ("When this skill is first invoked without a specific question, respond only with: ... ready") so pass a concrete task in the invocation.

### gsap-core + gsap-scrolltrigger (invoke only if GSAP is the engine)
Unique: "Every GSAP plugin is **free**, including for commercial use... SplitText, MorphSVG" via `npm install gsap`; no `.npmrc` token. `gsap.matchMedia()` with a `reduceMotion: "(prefers-reduced-motion: reduce)"` condition, "Do not nest gsap.context() inside matchMedia". ScrollTrigger: "Don't animate the pinned element itself; animate children", `ScrollTrigger.batch()`, horizontal scroll needs `ease: "none"` and "Pinning and snapping are not available on containerAnimation", `refresh()` after fonts/content load. gsap-react: `useGSAP(() => {...}, { scope })` and `contextSafe`.
Conflict: gsap-performance "Use will-change in CSS on elements that will animate" vs better-ui/baseline-ui (only on measured stutter, only during animation). modern-web-guidance covers native scroll-driven animations/view transitions as the no-library alternative; decide GSAP vs native once.

### modern-web-guidance (invoke first for any HTML/CSS/JS)
Workflow: `npx -y modern-web-guidance@latest search "<2-5 word capability>" --skill-version 2026_11_26-0b45137d`, then `retrieve "<id>"`. Needs network. "On Windows, use `npx.cmd`." Allowlist only `npx -y modern-web-guidance@latest *`. Do not run `legacy-scan` for feature work. Not run here (network).

### taste-skill (ref; not invocable by name here)
`design-taste-frontend` dials: baseline "`8 / 6 / 4`" (DESIGN_VARIANCE / MOTION_INTENSITY / VISUAL_DENSITY); preset "Landing (SaaS, mainstream) 7/6/4". Sections: brief inference, AI tells (sec. 9), pre-flight (sec. 14). Conflict: MOTION 6 default and "perpetual micro-motion" vs frontend-design/impeccable "one authored moment".

### Conflicts to resolve once in the new skill (pick a winner, cite it)
| Topic | Says A | Says B |
|---|---|---|
| Motion volume | baseline-ui "NEVER add animation unless it is explicitly requested"; frontend-design "sparingly"; impeccable/design-review "one authored moment" | motion-design "Always three motion layers", "Never opacity-only for important state changes"; taste-skill MOTION 6 |
| Ease-out curve | better-ui `(0.2, 0, 0, 1)` (also MD3 in motion-design) | emil `(0.23, 1, 0.32, 1)`; baseline-ui "NEVER introduce custom easing curves" |
| Press scale | better-ui 0.96 / 150ms | emil 0.97 / 160ms |
| Entrance | better-ui 100ms stagger, 300ms, 4px blur, 12px | emil hero 100-150ms steps, 0.5-0.6s; motion-design stagger total "<500ms" |
| will-change | gsap-performance: put on animating elements | baseline-ui/better-ui: only when stutter seen |
| Gradients | baseline-ui "NEVER use gradients unless explicitly requested" | impeccable bans only gradient text; building-landing-home uses an accent gradient as its signature |
| Eyebrows | impeccable ban; design-review `[kicker-above-heading]` | building-landing-home requires one per section |
| Logo marquee | design-review `[marquee]` flagged | building-landing-home `LogoMarquee` |
| Verification budget | impeccable "two rounds is the ceiling" | design-review/qa loop until fixed, commit per fix |
| Primary CTA label | copywriting bans "Get Started" | building-landing-home uses it |
| DESIGN.md owner | impeccable (document at finish) | design-consultation, design-review offer to write it |

## 3. Tooling

### Screenshots: what works on this machine (tested 2026-12-02)

1. **Headless Chrome CLI (simplest, no daemon, no visible window).** Chrome is at `C:\Program Files (x86)\Google\Chrome\Application\chrome.exe`. Tested with a local file; the page printed `innerWidth=390`.
```bash
C="/c/Program Files (x86)/Google/Chrome/Application/chrome.exe"
# desktop 1440x900, viewport only
"$C" --headless=new --disable-gpu --hide-scrollbars --window-size=1440,900 --screenshot="C:/abs/out/desktop.png" "http://localhost:3000/"
# mobile 390x844 at 2x (output 780x1688)
"$C" --headless=new --disable-gpu --hide-scrollbars --window-size=390,844 --force-device-scale-factor=2 --screenshot="C:/abs/out/mobile.png" "<url>"
# full page: make the window tall (tested 390x3000 at 2x -> 780x6000), then crop with Pillow (installed)
"$C" --headless=new --disable-gpu --hide-scrollbars --window-size=390,6000 --screenshot="C:/abs/out/mobile-full.png" "<url>"
```
Not tested: http URLs (only `file:///` was), `--virtual-time-budget` for JS-driven pages, scroll-triggered states. It is a narrow desktop window, not a touch/mobile-UA emulation. You need to know or measure the page height for full-page.

2. **gstack `browse` (`$B`) with a fix.** Default FAILS: `browserType.launch: Executable doesn't exist at ...ms-playwright\chromium_headless_shell-1208\...` (installed builds are 1223 and 1248). Binary: `~/.claude/skills/gstack/browse/dist/browse.exe`. Help works read-only: `browse.exe --help` (verified). Override that worked:
```bash
export GSTACK_CHROMIUM_PATH="%LOCALAPPDATA%/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-win64/chrome-headless-shell.exe"
B=/c/Users/User/.claude/skills/gstack/browse/dist/browse.exe
$B goto "<url>"
$B viewport 390x844 --scale 2        # --scale 1-3 per command-list.md; plain `viewport 390x844` tested
$B screenshot --viewport "C:/abs/m.png"   # viewport only
$B screenshot "C:/abs/m-full.png"         # default is full page
$B responsive "C:/abs/prefix"             # 375x812 + 768x1024 + 1280x720
$B stop
```
Observed: output "Screenshot saved: <path>"; `responsive` wrote `-mobile/-tablet/-desktop.png`; full-page shots came back ~1998-2000px tall for a page taller than 2000px (possible cap, verify on the real page); a 390 viewport produced a 370px-wide full-page image (scrollbar not hidden). `--scale` was not run. The daemon was started and stopped by me. Command list: `~/.claude/skills/browse/sections/command-list.md` (`snapshot -i -a -o`, `console --errors`, `perf`, `pdf`, `prettyscreenshot`, `inspect`).
3. `gstack-render.ts` (design-html's 3-viewport capture: `bun run ~/.claude/skills/gstack/bin/gstack-render.ts <html> --screenshot a.jpg --width 375 --jpeg ...`) calls `$B` or Aside. NOT tested; presumably hits the same Chromium path problem.
4. Aside (the `browse` skill default): macOS only per its own text. Not usable on Windows.
5. `claude-in-chrome`: built-in, drives the user's visible Chrome, needs extension. NOT CHECKED. `chrome-devtools` MCP: not configured. `playwright` Python: not installed.
Skill-level caveat: gstack skills start with `gstack-skill-start` (telemetry and state writes in `~/.gstack`), so for a lean workflow call the commands above directly instead of the full `browse`/`qa` skill flow.

### Image generation: NO working generator found
- No built-in image tool in this session.
- `U\gstack\design\dist\design.exe` (`generate`, `variants`, `evolve`, `compare`, `setup`) uses `gpt-image-2`. Key resolution (from `src/auth.ts`): `~/.gstack/openai.json` (does not exist) or `OPENAI_API_KEY` (presence NOT CHECKED, secret). Paid.
- impeccable `scripts/generate-image.mjs --prompt "..." --out x.png [--size 1536x1024]`: OpenAI `gpt-image-2`, "roughly $0.05-0.25 per image", same key requirement; `context.mjs` reports availability. Offline test mode `IMPECCABLE_IMAGE_GEN_FAKE=1` gives placeholder comps only.
- `claude-seo:seo-image-gen`: needs `nanobanana` MCP; not configured.
- `marketing-skills:image`, taste-skill `imagegen-frontend-web`/`image-to-code`: instructions only (the latter expect a host-native generator, Codex).
- Practical consequence: impeccable's comp-led path (visualize.md) is unavailable; use its code-led path, or have the user supply imagery. Real photos/screens must come from the user (the repo root holds many reference JPG/PNG files).

## 4. Skill-authoring conventions found

Frontmatter:
- Required `name`, `description`. skill-creator: "**name**: Skill identifier", "**compatibility**: Required tools, dependencies (optional, rarely needed)". superpowers writing-skills: "(max 1024 chars; see spec)".
- Other fields seen in the wild: `license`, `metadata` (author, version), `allowed-tools`, `argument-hint`, `user-invocable`, `version`, `triggers`, `disable-model-invocation: true` (emil review-animations, learn-taste, pick-ui-library). impeccable's `allowed-tools: Bash(npx impeccable *)`.
Description rules (they disagree):
- write-a-skill: "Max 1024 chars. Write in third person. First sentence: what it does. Second sentence: 'Use when [specific triggers]'." and "The description is **the only thing your agent sees** when deciding which skill to load."
- skill-creator: "make the skill descriptions a little bit 'pushy'" because "Claude has a tendency to 'undertrigger'"; "All 'when to use' info goes here, not in the body."
- superpowers: "A skill's `description` says only when to use it... It never summarizes the skill's workflow, because an agent that reads a workflow summary follows it instead of reading the skill."
Size and disclosure:
- write-a-skill: "SKILL.md under 100 lines", "Split into separate files when SKILL.md exceeds 100 lines", "References one level deep", "Additional reference files if content exceeds 500 lines".
- skill-creator: three levels: "Metadata (name + description) - Always in context (~100 words)", "SKILL.md body ... (<500 lines ideal)", "Bundled resources - As needed (unlimited, scripts can execute without loading)". "For large reference files (>300 lines), include a table of contents." "if you're approaching this limit, add an additional layer of hierarchy along with clear pointers about where the model ... should go next".
- Layout: `scripts/`, `references/`, `assets/`; organise by variant (`references/aws.md`, `gcp.md`).
- Style: "Try to explain to the model why things are important in lieu of heavy-handed musty MUSTs." "Principle of Lack of Surprise." Eval flow: test-case folders, grading, benchmark, `run_loop.py` description optimiser (needs `claude -p`).
Working models to copy:
- impeccable: 85-line SKILL.md = setup, principles, a Commands table mapping each command to `reference/<cmd>.md`, routing rules; heavy content loads per command. This is the best template for a landing skill (one router, one reference per phase).
- gstack: `SKILL.md.tmpl` generates SKILL.md and a "Section index - Read each section when its situation applies" table pointing at `sections/*.md`. Downside: 137 KB generated files dominated by shared preamble.
- motion-design: SKILL.md with decision tree, then "Deep dive: [..]" links into `director/`, `reference/`, `patterns/`.
- emil: each skill states "Initial Response", "Operating Posture", "Hard Rules", "Required Output Format"; read-only skills say so ("Never modify source code").
Observed sizes: landing-page 208L (over its own authoring skill's 100-line rule), better-ui 133L + 5 refs (good), impeccable 85L + 35 refs.

## 5. Not checked

- Whether `frontend-design` resolves to the official plugin or the compound-engineering one; the unlisted invocation name.
- `OPENAI_API_KEY` presence; any live image generation call; `design.exe setup`.
- `claude-in-chrome` tools; `gstack-render.ts`; `browse --scale`; screenshots of http URLs.
- impeccable `context.mjs`, `live` mode, comp flow; the `taste-skill` rest-of-file beyond sections 0-1 and headings.
- Bodies of qa, qa-only, plan-design-review, design-consultation beyond headings and the scope gate (mostly gstack preamble).
- `lobe-ui`, `huashu-art-motion`, `apple-design` read at description/heading level only.
