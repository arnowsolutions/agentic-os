# AI Design Intel — December 30, 2026

Sources scanned: X (3 `site:x.com` phrasings via web_search; most hits were Nov–early-Dec threads, one in-window post — OneAster, 25 Dec — was verified by extracting the status URL directly), Reddit (JSON API blocked on all six subs — HTTP 403/HTML "Blocked", datacenter IP; the HTML hot pages then returned no permalinks either; fell back to web_search `site:reddit.com/r/<sub>`, which returned r/graphic_design threads with no usable dates, and the Designer Fund "AI in Design Report 2026" which is from June — neither carried a verifiable in-window craft find, so no Reddit item today), HN (hnrss newest + HN Algolia search_by_date, 7-day window), GitHub API (repos created after 2026-12-23; core + topic searches: ai+design, generative-art, design-tools, typography, figma, image-generation, motion-design, poster, logo), Google News RSS. Note: `/workspace/last30days-pro/last30days.py` does not exist on this box, so that aggregator step ran as its three constituent sources. November–December items that resurfaced on HN this week but were published outside the window were dropped, not re-covered: the Bureau Brut "brutator" font-testing machine (published 12 Nov, 46 pts on HN 29 Dec) and Dither. Previously covered and not re-judged: Smart Fonts (25 Dec, Skip), design-dna (25 Dec, Watch), STAGES Lens Lab (27 Dec), Creative Bloq's "What 2026 got wrong" (24 Dec). Candidates considered: 31. Passed the bar: 8.

## Executive Summary
| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Bleed | Tool | 👀 Watch it | A full design tool in one 3.4 MB browser tab with 157 design rules that police the agent's work — the most serious open challenge to Figma in a year |
| Pig (Pigma) | Workflow | 👀 Watch it | A design is an HTML file in your git repo; you and the agent draw on the same canvas at real size |
| ui-motion | Tool / Skill | 👀 Watch it | An agent skill that storyboards, animates, scores and then measures its own film before you see it |
| ideogram-deforum | Tool / Technique | 👀 Watch it | Deforum's camera schedules and prompt travel rebuilt on Ideogram 4.6 with seamless loops — control, not slot-machine |
| OneAster's card brief (X) | Prompt | 👀 Watch it | A prompt written like a real art-direction brief: named hexes, percentages, an "avoid" list, motion principles |
| throwshade | Tool | 👀 Watch it | Measures the true box-shadow and radius of any card in a screenshot — "it measures, it does not guess" |
| Bakers bemoan impossible AI cake designs (The Guardian) | Idea | ✅ Adopt it | The clearest real-world bill for AI slop yet: 90% of one baker's references are now physically impossible |
| Stylokit Icons | Tool | ❌ Skip it | 7,644 icons on a 24 px grid is a volume argument, not a design argument |

---

### Bleed
**Link:** https://github.com/R44VC0RP/bleed — site: https://bleed.build · editor: https://bleed.build/app?sample=showcase · created **29 December 2026**, 322★ within a day, MIT; desktop alpha builds for macOS/Windows/Linux

**Type:** Tool

**What it is:** A full design tool that runs in the browser — layout (auto layout, CSS Grid, components, variable modes, pen, live booleans, Morph prototypes), photo editing, 14 live GPU shader fills (plus your own WGSL with sliders), and a Code mode that hands back CSS/HTML/Tailwind/React/SwiftUI or W3C DTCG tokens. Files open `.fig`, `.psd`, `.svg` and export layered PSD, SVG, PDF and PNG; nothing is stored on their servers and there is no account.

**What's good about it:** The editor is 3.4 MiB compressed and WebGPU-rendered, so it loads like a page, not like an app. It opens `.fig` — the point where most "Figma killers" die — and searches 4,437 font families "by feeling". The genuinely new part is the agent layer: an MCP endpoint (`https://bleed.build/mcp` or `bleed mcp` locally) with 83 document tools, 7 project tools and 325 RPC commands, time-boxed read/comment/edit access, per-layer numbered renders so the agent can see what it made, one-click undo of an entire agent turn — and **157 design rules that check an agent's work and never apply to people**. That last clause is the design-director idea of the year: the machine gets a linter for taste, the human does not.

**Pros:**
- Real typographic and grid plumbing (auto layout, CSS Grid, variable modes, DTCG token export) rather than prompt-and-pray
- Agent permissions are scoped and revocable; the agent's output is checked by written rules, not vibes
- Print-adjacent exports (layered PSD, PDF) plus WGSL shaders mean one file can carry a poster and a screen
- Local-first: files live in browser storage, a folder of plain text you can diff and commit, or a `.bleed` file

**Cons:**
- One day old. 322 stars in 24 hours is curiosity, not proof; the desktop build is explicitly "early alpha"
- ~88% of the repo is a 285k-line custom language ("Blood") compiled to WebAssembly. A one-person stack that novel is a maintenance risk and a hiring dead end
- 157 agent rules are authored by the same person who authored the tool — no independent evidence they catch what a creative director would catch
- Shader and photo modes are glossy-demo territory; the risk of the default shader being the next Mesh Gradient slop is real

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Strip away the novelty and Bleed is making one argument Shareef should take seriously: as agents touch the design file, the file needs written taste inside it. On the Urology Unified Platform — premium dark, single accent, Inter, SVG icons, screens extended by agents — the failure mode is never "no design", it is an agent quietly breaking the rule the designer never wrote down. A tool that ships 157 such rules and lets you undo an agent's whole turn is the closest thing yet to the guardrail this system needs. But a 24-hour-old alpha written in a bespoke language is not something to move a production design system onto. The honest move is one hour: open bleed.build blank, import the platform's icon set and a screen, export the DTCG token file, and read `skills/bleed-design/SKILL.md` to steal the rule list — even if the tool goes nowhere, that list is reusable.

---

### Pig (Pigma)
**Link:** https://github.com/forktheseguys/pig — created **28 December 2026**, 18★, MIT, TypeScript; plugin for Pi Roam 1.10+

**Type:** Workflow

**What it is:** A "mini Figma in Pi" — a plugin that puts a canvas beside the chat so a person and an agent sketch screens together. A design is not a proprietary document: it is HTML in your project's `designs/` folder, so git sees every change and there is no save button.

**What's good about it:** It is built for the argument that actually happens in a studio — the back-and-forth. "Make Pro stand out": you change the price, the agent changes the card, both edits stay, undo takes the agent's back, redo brings it again; if you both edit at once it says so and keeps yours as an undo state. It also solves a specific, real craft problem: **compare at real size** — show an icon at 16, 24, 32 and 64 px on dark and on white, which is exactly how icon weight gets judged and exactly what a zoomed-in canvas hides. Copy is reviewed on the canvas, the agent reads what you left, then builds `designs/Pricing.html` from the same boxes and colours.

**Pros:**
- Design lives as diffable HTML in the repo — reviewable in a pull request, no export step, no drift between design and production code
- The 16/24/32/64 px icon check is the single most useful craft affordance in the whole repo
- Honest concurrency handling (conflict notice, undo history) instead of silently clobbering the human
- Deliberately small scope: "for ideas, before code" — it does not pretend to replace the design tool

**Cons:**
- Locked to a Pi Roam plugin ecosystem most designers and most of Shareef's agents do not run
- 18★ and a single author; README screenshots are better than the tool's likely ceiling — a sketch canvas, not a system
- HTML-as-design means no components, tokens or variants: fine for one page, useless for the Unified Platform
- No mention of type control beyond colour and boxes; typography is where mockups usually go generic

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Pig is the smallest possible answer to a big question: if the design file is just HTML in the repo, an agent can never be working from a stale copy. That is precisely the Multi-Session hazard this operation has already been bitten by — parallel edits reverting each other because the artifact and the source of truth were different objects. For the Sub-I welcome materials or a quick Sub-I page idea, a canvas that saves straight into `designs/` and can be diffed is genuinely attractive. For the platform itself it is the wrong tool: the Urology UI needs the token and component vocabulary it already has, not a sketch pad. Keep it in the drawer marked "fast, disposable page ideas", and steal the real-size icon check for the SVG icon review.

---

### ui-motion
**Link:** https://github.com/norwelltw/ui-motion — demo: https://norwelltw.github.io/ui-motion/ — created **28 December 2026**, 8★, MIT; `npx skills add norwelltw/ui-motion`

**Type:** Tool / Skill

**What it is:** A skill that turns Claude Code or Codex into a motion-design studio. You ask in your own words for a film; the agent finds an idea, plans it shot by shot, animates in HTML, places every sound on the movement, renders an MP4 on your machine — then **measures its own film and fixes it** before you see it.

**What's good about it:** The two craft signals are rare and specific. First, sound is placed *on the movement*, not looped underneath — that is how editors actually work and almost no AI video tool does it. Second, the repo runs a **blind judging** section: films shown to viewers without attribution. That is the correct posture for a tool in a year of self-congratulatory demo reels — submit your output to a test you can lose. The opening film (the full stop dropping out of a line, turning to glass, lighting a sign, skipping on water, thousands of marbles writing the wordmark) is a single idea carried through transformations, not a montage of effects.

**Pros:**
- A self-measurement loop: the agent checks pacing, sync and legibility before delivery rather than after a complaint
- No video model, no After Effects — every move is code, so it is re-renderable, tweakable and free of generation drift
- Explicit "shot by shot" planning stage forces structure before rendering
- Blind-judged examples and a public demo page — evidence, not just claims

**Cons:**
- 8★, one day old, one author; the failure rate on real briefs is unknown
- HTML-rendered motion has a recognisable "web animation" register — hard to make it feel like film or print
- Long renders on a box with no GPU; Shareef's surfaces would run this on a host machine, not a laptop
- Skills in this genre all promise "plans and checks itself"; only use proves whether the self-critique is real or decorative

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Motion is where Shareef's work is most exposed to the generic look — a logo that fades in is indistinguishable from ten thousand others, and the Chapter Player and social creative both live or die on whether a transition means anything. This skill's value is not "AI makes video", it is the discipline it encodes: shot plan, sound on movement, then measure yourself. That maps onto the same standard the brief applies to stills — controlled, repeatable, deliberate. Honest caveat: HTML motion tends to look like a website animating, and after design-dna (25 Dec) and the code-drawn films of the last two weeks, this is the fourth agent-motion entry in a week. Treat it as a test on a single social cut — a 10-second Sub-I teaser, say — not as a pipeline.

---

### ideogram-deforum
**Link:** https://github.com/SyntaxDiffusion/ideogram-deforum — created **29 December 2026**, 17★, MIT, Python; needs an NVIDIA card with 24 GB

**Type:** Tool / Technique

**What it is:** Deforum's loop, painted by Ideogram 4.6. Real camera schedules for x, y, z, rotation and zoom in the old `0:(0), 30:(5*sin(t/10))` format, prompt travel that blends two prompts *inside the model* so ferns curl into fossils and crystals grow into coral, no stretching at the frame edges because uncovered area is invented by the model, and films that can end exactly where they began.

**What's good about it:** This is the opposite of the "video model spit out a clip" approach. You author a schedule, so a camera move is a document you can edit, version and re-run. The demo schedule does something genuinely designed: strength drops to almost nothing for one frame **on the beat**, so its visual jumps are *written down* rather than accidental — that is an edit decision, made in advance, which is exactly what a design director means by intentional motion. Seamless loops plus `--resume` make it a production technique rather than a toy: you can fly a section, keep it, and continue.

**Pros:**
- Deterministic, readable camera and prompt schedules — a repeatable instrument, not a roll of the dice
- Prompt travel blends inside the model, so one subject becomes another without a crossfade
- Seamless loops and resumable flights make iteration and partial re-renders practical
- Colour and detail reportedly survive hundreds of frames "as long as you keep flying" — the usual drift problem is addressed

**Cons:**
- 24 GB VRAM minimum (up to 18 GB used), ~30 GB disk, fp8 gated model on Hugging Face — a workstation ask Shareef does not currently have
- ~5 minutes for a few seconds on an RTX 4090; iteration is slow
- 17★ and brand new; the "doesn't smear" claim is from the author's own flights
- Surreal transformation reels (flowers → canyon → clock → space) are already the genre's default aesthetic — the tool makes it easy, which means everyone's film will look like this by February

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The reason to care is the schedule. Shareef's premium surfaces need motion that can be explained and defended — a camera that moves because the argument moves, not because the model felt like it. A prompt-travel schedule with a beat-synced break is the first AI video technique in weeks where the aesthetic decisions are legible in a file. But the compute floor is real and the aesthetic is already becoming a genre. Where it would fit: a 6-second loop for the Chapter Player's chapter transitions or a residency intro — authored and re-rendered rather than generated — if and when a 24 GB GPU is available. Not before.

---

### OneAster's Christmas card brief (X)
**Link:** https://x.com/oneasterai/status/2136456877630464249 — **25 December 2026**, GPT-6.3 Astra; account is a model-access vendor, so read it as a prompt template, not a portfolio piece

**Type:** Prompt

**What it is:** A complete 10-second 9:16 animation prompt circulated with the output. It reads like a studio brief: art-direction paragraph, a named hex palette (#F5EAD7 paper, #717933 tree, #E88DA8 ribbon…), composition percentages (tree 75–80% of canvas width, static front-facing camera, no zoom), a construction instruction (one continuous spiral line, ~7 expanding loops, negative space *between* loops, no dense foliage), an explicit "avoid" list, motion principles (anticipation, squash and stretch, follow-through, staggered timing, no frame-to-frame flicker, single shot), and a technical spec block (1080×1920, 30 fps, H.264, no audio).

**What's good about it:** The structure is the lesson and it is copyable today. Colour is specified by hex rather than "vibrant"; the tree is constrained by number of loops and width percentage rather than adjectives; "avoid photorealism, polished vector graphics, overly smooth digital illustrations" pre-empts the exact three things a model reaches for first; and the motion section is a written list of animation fundamentals rather than "make it smooth". "Stable hand-drawn textures without distracting frame-to-frame flickering" is the single most useful line — it names the tell that exposes all AI animation.

**Pros:**
- Constraints are numeric and named (hexes, percentages, loop count) — the strongest anti-slop device in prompting
- Separate negative block targeting the model's generic defaults, not just the subject
- Motion specified with real animation vocabulary, which transfers to any tool
- Technical spec block makes output reproducible and re-runnable

**Cons:**
- Vendor account, zero engagement on this post, seasonal subject — no evidence the workflow survives a non-festive brief
- Extremely long; at this length the model starts ignoring the middle — and the middle is decorative-element detail
- Fixed static camera and no audio make it a test case, not a film
- Prompt-only: nothing about typography, so the "handwritten lettering" is left entirely to the model — the exact area Shareef needs control over

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The brief's standard is art direction, and this is the first social prompt this week that is written like art direction: decisions in numbers, a stated palette, and a refusal list aimed at the model's defaults. Shareef's marketing and Sub-I creative are where generic AI shows worst — a poster with "vibrant colours" and "beautiful lighting" is slop by construction. Adapt the skeleton (palette as hexes, composition as percentages, negatives aimed at the medium, motion as principles, spec block) for the residency's social and Sub-I welcome art. Do not copy the subject, and do not reuse the aesthetic: crayon-vintage Christmas is a December one-off, and the same prompt shape in February with a different mood is the actual value.

---

### throwshade
**Link:** https://github.com/aijacob/throwshade — live: https://aijacob.github.io/throwshade/ — created **28 December 2026**, pushed 29 Dec, 3★, Apache-2.0, JavaScript; npm + CLI + agent skill

**Type:** Tool

**What it is:** Click a card in a screenshot and get the real CSS back: box-shadow offset, blur, spread, opacity, colour and layer count, plus border-radius, measured from the pixels — and named against Tailwind, Material UI or Bootstrap presets. Nothing is uploaded and nothing is guessed by a model.

**What's good about it:** It takes the correct position for an AI-era utility: "it measures, it does not guess." Close-up screenshots of premium UI live on the difference between a 6 px and a 24 px blur, or 8 px and 12 px radius, and a model asked to eyeball that gives you a plausible wrong answer every time. The agent-skill packaging means an agent rebuilding a screen from a reference can verify the elevation instead of inventing it, and the preset naming gives a shared vocabulary for critique.

**Pros:**
- Measurement beats estimate: real pixel data, reproducible output, no hallucinated shadow values
- Names Tailwind / MUI / Bootstrap equivalents — a shared vocabulary for review feedback
- Free web app, CLI and agent skill; local, no upload
- Small and legible enough to trust, unlike a large black-box tool

**Cons:**
- 3★, one author, and only shadows and radii — no colour, type, spacing or grid measurement
- Works off screenshots: compression, scaling and dark-mode compositing will shift the numbers
- On the Urology platform the shadows are tokens; this is a reference-matching aid, not a source of truth
- Preset naming is a web-framework lens, which is the opposite of an art-directed elevation system

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Elevation is one of the few places where slop is measurable: the tell of a template is five different shadow styles in one interface. If Shareef is matching the platform's dark surface against a screenshot from an old screen or a reference, this gets the real value in a second rather than the classic "looks about right". It belongs in the same drawer as the icon weight check: a craft instrument, not a design decision. Adopt only if someone has actually had to reconstruct a shadow by eye — until then, one line in the toolbox, not a workflow change.

---

### Bakers bemoan impossible AI cake designs (The Guardian)
**Link:** https://www.theguardian.com/food/2026/dec/28/bakers-bemoan-impossible-cake-designs-inspired-by-ai — **28 December 2026**

**Type:** Idea

**What it is:** Cake-makers report customers arriving with AI mockups that cannot be built: a Nutcracker music-box cake with 12 parts and a moving ballerina, for a $75 budget; a cake "glowing from within"; a customer suggesting you put a candle inside a hole when told the glow is impossible. One Melbourne baker says ninety per cent of her incoming references are now AI, "most of them unrealistic", and many bakers no longer accept AI images as inspiration at all. One describes overglazing a cake to look "literally wet" to match the AI render's hyper-gloss.

**What's good about it:** This is the clearest, most concrete accounting of the cost of AI slop yet — not an essay about taste, but named businesses, dollar figures and specific unbuildable requests. Charlotte Dodds of Cakes by Oscar supplies the design-director sentence of the day: "AI doesn't have to consider gravity, the weight of a cake, how icing behaves or whether the finished design is actually structurally possible." And the detail that a professional overglazed her work to match a *render's* default gloss is the whole slop story in one move: the machine's tell becomes the human's target.

**Pros:**
- Named subjects, real budgets, real quotes — evidence rather than hand-wringing
- Names the two structural failures of AI mockups: physical feasibility and default hyper-gloss
- Gives designers a vocabulary for the client conversation, not just a complaint
- Directly transferable: it is the same dynamic as a client arriving with an AI poster concept

**Cons:**
- Journalism about a trade, not design craft; nothing actionable in the tools
- A single-trade sample — bakeries may be unusually exposed because their medium is physical
- The Guardian's framing invites despair rather than a method
- No mention of what the bakers who adapted did differently beyond refusing

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** The lesson is a working practice, and it costs nothing: never hand a client an expectation you cannot build. Shareef sees this in two places — residents and faculty arriving with AI-generated logos and posters, and increasingly with reference images for the platform itself. The professional response the bakers landed on is exactly the right one: don't argue about whether it's AI, convert the reference into what the medium can actually do and price it. Concretely, this belongs in the Sub-I welcome materials and in marketing intake as a short, plainly-worded line about references and realistic scope — the design director's job is to protect the craft from an impossible brief, and the bakers just handed us the script in plain language.

---

### Stylokit Icons
**Link:** https://icons.stylokit.com/ — 7,644 icons, 47 categories, 24 px grid; Figma, Framer, React; one-time $29–$129; on HN **29 December 2026**

**Type:** Tool

**What it is:** A commercial icon library sold by volume — 7,644 "handcrafted" icons on a 24 px grid with 1/2/3 px strokes and a duotone variant, an in-browser stroke/corner editor, and React/Figma/Framer delivery.

**What's good about it:** The craft claims are the right ones: a single 24 px grid, three stroke weights compared side by side, duotone as a deliberate mode rather than an accident, and an editor that lets you download a custom icon with your own stroke width and corner treatment. The 1:1:1 spec (page shows 16, 24 and 32 px in context) is the honest way to judge an icon set.

**Pros:**
- One grid, three stroke weights, duotone — a consistent, testable system rather than a mood board
- In-context size previews at 16/24/32 px
- One-time pricing, no subscription
- Editable before download — not locked to a stock set

**Cons:**
- Icon quality is judged one by one; 7,644 is a coverage claim, and coverage sets optimise for presence, not for a house stroke
- A purchased set is the opposite of Shareef's existing SVG icon family — the Unified Platform already has a bespoke, consistent icon language
- Nothing here is AI-assisted or AI-designed; it is a stock library riding the "for AI workflows" label
- Mixing a second and third icon family into a single accent-colour UI is how a system starts to look assembled from parts

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** The Urology Unified Platform's icon language is already one of the few things in the system that is genuinely art-directed: single weight, single accent, consistent geometry. Introducing a 7,644-item pack would add a second, purchased idiom and erode that — and the giveaway is the sales argument itself, which is volume (count) rather than craft (one family, drawn to one rule). The one thing worth keeping is the test, not the library: render the existing SVG family at 16, 24 and 32 px on dark and on white and make sure each weight still reads. Stylokit is useful as a comparison sample, not as a source of assets.

---

## Slop Radar
- **"Handcrafted" as a volume claim**: 7,644 icons, 27,036 prompts, template counts in the thousands — a number of assets is now being sold as a promise of quality; it is the opposite of a system.
- **The AI default hyper-gloss**: a professional baker overglazed her own cake to match a render's shininess. If your reference's tell (gloss, glow, floating parts) is what you're reproducing, you've shipped the tell.
- **Impossible-brief references**: 90% of one baker's incoming references are unbuildable AI images at $75 budgets — the client pipeline is now generating briefs no medium can satisfy, and refusing politely is part of the job.
- **Prompt-as-essay**: the reproducible, defensible prompt is now a multi-section art-direction brief (palette hexes, percentages, avoid list, motion principles), while the engagement-bait format is still "10 insane prompts!!" — the gap between the two is the whole craft gap.
- **Surreal transformation reels**: flowers → canyon → clock → space is the default look of every prompt-travel/loop tool this month; the technique is being adopted faster than the taste.

## Overall Assessment
This holiday week's signal is not a new model — it is the design file itself being rebuilt around agents on the inside rather than at the end of a prompt. Bleed ships 157 design rules that constrain the agent and not the human, Pig makes the design file plain HTML in the repo, ui-motion measures its own film before anyone watches it, and ideogram-deforum writes camera moves as schedules. In parallel, the Guardian's bakers handed the industry its clearest bill for slop: unbuildable references, unrealistic budgets, and a professional matching a render's default gloss. The pattern is consistent — premium work is moving from "generate the artifact" to "write the constraints, then measure". The single highest-leverage move for Shareef this week, and it requires no new install: write down the platform's rules the way Bleed and Astryx do — one short, plain-language file listing accent colour, Inter, the icon weight, the shadow values and the five things agents get wrong — and test it against one fresh screen. Everything else (Bleed, Pig, ui-motion) becomes worth an hour only once that file exists, because every one of them is, at bottom, a mechanism for enforcing written taste.
