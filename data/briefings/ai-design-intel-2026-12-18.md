# AI Design Intel — December 18, 2026

Sources scanned: X (**available, index stale** — three `site:x.com` phrasings; every status ID checked against the snowflake epoch. The only in-window posts surfaced were the Elyx launch thread from @elyxdesign and @emanuelsa, both **17 Dec, 4:35–4:42 PM UTC**, and those are item 2 — so X confirmed a find rather than supplying one; @csaba_kissi's OJO 2.0 thread decodes to 10 Dec and is out of window). Reddit (**all six subs blocked** — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion`, `FigmaDesign` each returned an HTML body rather than JSON to one polite request; the `web_search` fallback returned only standing career/doom threads, none in-window, no items). HN (**Algolia `search_by_date` with a hard `created_at_i > 1796600000` (7 Dec) filter across fourteen queries** — `AI design`, `generative design`, `typography`, `font`, `design tool`, `branding`, `figma`, `logo`, `motion design`, `design agent`, `ui design ai`, `design system ai`, `origami studio`; ~300 titles read). GitHub (**REST `created:>2026-12-11` on `ai design`, `generative-art`, `design-tools`, `typography`, `figma`, `image-generation`; the `design-tools` and `typography` topics remain almost entirely counterfeit installers — "Autodesk Fusion 2026", "Siemens Solid Edge 2024", "FontForge", "Glyphs", all 180★+, discarded on sight**). Google News (**five RSS queries filtered to 12–18 Dec: `AI design tool`, `graphic design AI`, `brand identity AI`, `typography font design`, `design studio AI workflow`**). Plus direct reads: world.hey.com/kostac, the Guardian interactive, elyx.design launch post, 9to5Mac, origami.design, GitHub READMEs. Note: `last30days.py` is still not present at `/workspace/last30days-pro/` — HN and GitHub were queried directly instead. Candidates considered: **70** after stripping stale, counterfeit, sponsored and already-judged. Passed the bar: **7**.

**Previously judged and deliberately not re-run:** Slop Bench, RepoCard, Awesome Tested Design Skills (Stringers), TasteLab, non-slop-components, Adobe's generative-AI off switch, Figma Sites closing, the Figma agent nine-updates post, Readout, Starforge, Unlimited SVG Bench, Artista, Kettle's Yard at 70, banana3-3d-poster, Mixfont, the kumailht cafe-logo experiment — all from 16–17 Dec, all unchanged.

## Executive Summary

| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Spot the Slop — A UI Designer's Guide to Fixing AI Defaults | Idea (essay) | ✅ Adopt it | Seven named AI tells, each with an under-an-hour fix — and the real fix is a pause, not a prompt |
| Elyx 1.0 | Tool | 👀 Watch it | Sketch's co-founders put design in plain text in your repo, with a free CLI any agent can read |
| Origami Studio, open source | Tool | 👀 Watch it | Meta released the engine and renderer of its interaction-prototyping tool under Apache 2.0 |
| Signs of the times — Guardian on AI takeaway posters | Idea (criticism) | 👀 Watch it | Names the brushstroke-poster genre and shows the bill: a market that overpromised had to refund every booking |
| TypeRoof | Tool | 👀 Watch it | Font Bureau's browser lab for proofing and animating variable fonts — real craft, still a lab |
| Turtleneck | Tool | ❌ Skip it | Four design-review skills shipped in a week; this one descends from a skill that measured worse than nothing |
| Craft Flow | Tool | ❌ Skip it | 385★ in four days, and the feature list is the 2026 template: 3D explode, 8K alpha, naked-eye parallax |

---

### Spot the Slop — A UI Designer's Guide to Fixing AI Defaults

**Link:** [world.hey.com/kostac — "Spot the Slop: A UI Designer's Guide to Fixing AI Defaults"](https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c) · posted **18 December 2026**, 2pt on HN · signed "~ Kosta"

**Type:** Idea (essay / working checklist)

**What it is:** A working UI designer's account of how he spots AI slop in about three seconds, followed by seven specific tells — typography with no opinion, the purple-to-blue gradient, headlines that could belong to anyone, uniform radius and padding everywhere, missing states, motion that is absent or identical, and every control visible at once — each with a one-line, same-day fix.

**What's good about it:** This is the most specific writing on slop published in weeks, and it is specific in the right way: it describes *moves*, not moods. It also supplies the mechanism rather than the moral — a language model predicts the most probable next thing, the probable thing is the average of ten thousand dashboards, and "model collapse" research describes exactly this tail-loss. The fixes are craft fixes, not bans: rename your colours for what they *do* instead of what they look like; break the uniform radius on purpose so the primary thing is actually primary; write the empty state, the loading state and the error in human language. The strongest page is the last one — the checklist treats symptoms, and the cause is that nobody paused between generating and shipping. He says he has shipped slop himself, then describes his actual loop: build a piece, stop, look at it, click through it on a bad connection and a small screen, put it in front of someone who isn't you and watch without saying "no, click over there" — the urge to correct them is the data. It even names precedents with precision: Linear's modified face, Stripe's bespoke serif against a clean sans, Vercel's commissioned Geist, Notion's function-named palette, and Stripe's exact sentence ("Financial infrastructure for the internet").

**Pros:**
- Every one of the seven tells comes with a fix you can do in under an hour, in plain declarative sentences — no tool to install, no prompt to buy.
- The "missing states" section names the failure that never appears in a screenshot and always appears in use: AI nails the happy path because a demo always has data.
- It supplies a usable interview question — does this look like it came from somewhere, does it have a voice, would you notice if it disappeared — that works on a slide, a poster or a screen.
- The closing argument reframes the whole genre: looping until the tests pass optimises the part that was already fast; the bottleneck is the moment of judgment.

**Cons:**
- There is no evidence in it — it is one designer's eye. Slop Bench (yesterday's brief) measured the same territory with 1,100 pages; this piece does not engage with that data.
- "Inter, therefore no decision" is a cheap heuristic. Inter is what Shareef's platform uses, deliberately, and the essay's own logic says the test is whether someone chose it, not which font it is.
- Items four and seven — uniform everything, and everything visible at once — are the same hierarchy problem described twice.
- "Rewriting every line in a real person's voice" is good advice with no method attached; for a hospital residency program the voice is constrained by compliance, not by a founder's candour.

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** For Shareef this is a one-page audit he can run on the Urology Unified Platform tonight, and it applies with unusual precision because the platform already avoids the louder tells — it is dark, it has one accent, it uses SVG icons, it does not do purple gradients. What is left when the loud tells are gone are exactly the three he should be hunting: **missing states** (an empty assignments table, a failed eval sync, a reimb submission with no rows), **motion** (one easing every time, or nothing moving at all on state change), and **everything visible at once** (the platform's density is a virtue on a working screen and a liability on a first screen — progressive disclosure is the fix, not fewer features). The Inter question deserves its own answer rather than a change: keep it, but be able to say why in one sentence, because a stated decision is the difference between a choice and a default. On the Big Reef Chapter Player the "uniform radius, uniform padding" tell is the live risk — a polished light theme flattens fastest when every card is the same height. And on the social and Sub-I creative, the headline test is the cheapest win: rewrite three lines until a resident would say them out loud. Then adopt the last page, not the checklist: one deliberate pause per screen, before it ships.

---

### Elyx 1.0

**Link:** [Elyx launch post — "Design should live where your product gets made"](https://elyx.design/updates/launch) (**17 December 2026**) · [elyx.design](https://elyx.design/) · [9to5Mac — "Sketch co-founders launch Elyx, a free Mac app for designing with AI"](https://9to5mac.com/2026/12/17/elyx-for-mac-sketch-creators/) (17 Dec) · launch thread @elyxdesign, **17 Dec 4:35 PM UTC**

**Type:** Tool

**What it is:** A design editor out of beta today from Sketch co-founders Pieter Omvlee and Emanuel Sá. Its document format is a plain-text `.elyx` file — frames, imports, components, tokens, overrides, `oklch()` colours — that diffs in Git and sits next to your source code; a free CLI (`elyx`) and free agent skills let Claude Code, Codex or any harness read, write, lint, inspect and render the design, even with the app closed.

**What's good about it:** The diagnosis is the best part, and it is correct: designers open Figma for a canvas but no longer use the editor — they steer an agent, and the agent squeezes in and out through a narrow, rate-limited MCP straw into a cloud silo. Elyx's answer borrows the one thing software engineering has that design doesn't: plain text, a local file system, Git, and a toolchain the agent can verify itself with. The practical consequence is real — a scoped request ("Make this stand out more" with the selection attached, Command-J) writes a diffable change to a file you own, and the design and the code share a review process. Importing live React components means the design can be anchored to what is actually shipped rather than a hand-drawn approximation. The AI uses the ChatGPT or Claude subscription you already pay for; the editor and CLI are free on macOS, Windows and Linux; Pro is where parallel agents in one document live.

**Pros:**
- Design becomes a versioned artifact in the repo — `git diff` on a design, reviewable in the same PR as the code, no MCP rate limits.
- Any agent, any harness, via a free CLI: overnight explorations, drift fixes, tweaks from a phone.
- The format is small and readable (`import "./tokens.elyx" as tokens`, stack layout, oklch fills, corner-radius tokens), which makes a design system legible to both a person and a model.
- No vendor lock-in claim is backed by an open text format and a free CLI rather than an API tier.

**Cons:**
- A new DSL is a new thing to learn and maintain: your design system becomes `.elyx` while the production truth is React and CSS, and the two now need reconciling.
- Version 1.0, launched today: multi-agent work is paywalled behind Pro, and none of the launch claims have a track record.
- The Mac app wants Apple silicon and macOS Tahoe 26; the team's earlier tool (Sketch) was Mac-first and slid from the industry default.
- It is a design *authoring* tool — it has no craft brain: whatever typographic and colour discipline you bring, it will faithfully record.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The interesting thing is not the editor, it is the bet: that the design file should look like code and live in the same repo. That is exactly the situation on the Urology Unified Platform, where the design already lives in CSS tokens and components, and where the gap Shareef keeps closing by hand is the gap between what a screen was meant to look like and what shipped. If Elyx ever reads a token file and a React component tree in the direction the launch post describes, it becomes a genuine candidate — a design file an agent can open, lint and render is a better brief than a screenshot. Until then, borrow the idea without buying the format: one plain-text tokens file that both the stylesheet and any agent read, so a spacing or radius change has exactly one home. It sits behind last month's bigger question, too — whether the design is allowed to be code at all — and on that, the platform is already the answer.

---

### Origami Studio, open source

**Link:** [github.com/facebookincubator/origami-oss](https://github.com/facebookincubator/origami-oss) · created **16 December 2026**, pushed 16 Dec, **302★** (by 18 Dec) · Apache-2.0 · [origami.design](https://origami.design/) — "Origami Studio is now open source!"

**Type:** Tool

**What it is:** Meta published the full source of Origami Studio, the interaction design and prototyping tool it has used internally for over a decade: the macOS editor (Objective-C/Swift, AppKit), the Core Animation renderer, the cross-platform C++ engine with a patch-graph evaluator, and Origami Viewer, an iOS app that plays a prototype on a phone and mirrors the front document from Studio live over USB. `./build.sh --build` on an Apple-silicon Mac, Xcode only, ~1 GB of pinned dependencies, fifteen minutes.

**What's good about it:** Origami's model is the part worth studying even if you never install it. A prototype is a graph of gestures, logic and animation that the engine evaluates every frame and renders live — so an interaction is specified as a **curve**, a spring, a state transition, not as a sentence in a handoff note. The launch page still does the thing it did in 2014: import the frame from Figma, wire the interaction, record a video of the prototype for critique. Open-sourcing the Common-Axis renderer and the C++ engine means the graph can be inspected and extended, and the patch library is now a community surface rather than a Meta-only one. Apache 2.0, with a CLA and a code of conduct — the cautious, corporate version of open.

**Pros:**
- An interaction specified as physics (spring, easing, velocity) is repeatable and reviewable — the opposite of "add a fade".
- Figma import, prototype video recording and live iPhone mirroring in one place, genuinely useful for a design critique.
- The actual engine and renderer are in the repo, not just an SDK shim; the build is offline-ish and self-contained (pinned deps, no Homebrew, ad-hoc signing).
- A decade of Meta product work behind the model — interaction prototyping has a long pedigree here.

**Cons:**
- Mac only, Apple silicon only, Xcode only. Not a tool Shareef can use for HTML/CSS surfaces, and no web or Windows path.
- Build friction is real (1 GB of dependencies, CMake/Ninja/XcodeGen generation, generate-don't-edit the project).
- Origami has always been a designer niche; 302★ in two days is novelty traffic, not an ecosystem.
- Open-sourcing adds no new capability — the same app has been free on origami.design for years — and there is no AI angle at all, which is either its virtue or its irrelevance.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Treat this as a vocabulary find, not an install. The discipline that separates premium from template on motion is specifying a transition as a value you can argue about — duration, curve, what moves first, what never moves — and Origami is the one tool that makes that the document. The Big Reef Chapter Player is where that applies: it is a light, polished surface where a single spring on the chapter tab and one restrained reveal would read as authored, while a fade-in on every element would read as a template (Kosta's sixth tell, in a different accent colour). The platform's dark UI has the same opportunity on the one state change that matters — an eval sync completing, a reimb submission moving to review. Watch it for a web export path or a community patch library; in the meantime, read a tutorial and steal the schema.

---

### Signs of the times — Guardian interactive on AI takeaway posters

**Link:** [The Guardian, Art & Design — "Signs of the times: how AI tools are taking takeaway posters into the uncanny valley"](https://www.theguardian.com/artanddesign/ng-interactive/2026/dec/17/ai-tools-design-takeaways-fliers-posters-signs) · **17 December 2026** · illustration by Adam Hayes · interviews **Dr Lev Manovich** (CUNY)

**Type:** Idea (criticism)

**What it is:** A feature on the visual epidemic of the past six months — the new signs, flyers and menus in every high street with the same look: big brushstroke display type in white, yellow and red on black, with perfectly lit hyperreal photographs of burgers, pizzas and fireworks. It asks where the look came from and what it costs, and includes the Cornwall Christmas market that advertised an AI-imagined wonderland, delivered picnic tables and a plastic tree in a warehouse, and had to cancel all bookings and refund stallholders.

**What's good about it:** Manovich gives the correct answer and it is not "AI invented this": nothing in the flyers was invented by AI; this is the look of cheap food advertising, learnt from thousands of images over thirty years. The mechanism he supplies is the sharpest sentence in the piece — in the aesthetic-preference data behind Stable Diffusion, a score of five was commercial photography (people, products, white backgrounds) and six was kitsch and idealised worlds, so the model learned that the viewer's ideal is a slightly untruthful one. The article also makes the tell explicit: the images are *too* right, so good they signal no human made them, and the perfection is the giveaway. And it names the asymmetry: AI in film, TV and advertising is invisible precisely because it looks perfect — we only ever notice the bad work.

**Pros:**
- A fingerprint you can check a piece of creative against: brushstroke display face, black ground, warm white-yellow-red, hyperreal food, perfect light — six attributes, instantly testable.
- The Cornwall case is a hard commercial argument for the risks of imagery that overpromises: refunds, cancelled bookings, a local backlash.
- Historicises the panic (Photoshop in the 2000s, Clip Art and Word Art in the 1990s) without being nostalgic — the difference this time is ubiquity and zero cost, not capability.
- The illustration itself is a deliberate, garish joke; the piece demonstrates the argument it makes.

**Cons:**
- Diagnosis without a counter-example: not one image of what a good local poster looks like.
- The advice implied is "be original", which is not actionable for a kebab shop, and is not much more actionable for a marketing team.
- It has no view on where the line falls for legitimate AI-assisted work — the useful case is invisible, by its own argument.
- The strongest evidence (one Christmas market, one kebab shop, one quoted academic) is thin for a national trend claim.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** This is the article to send when someone asks why the residency program's creative looks the way it does. Shareef's marketing and social work sits a step away from this genre by design: the tell is not "AI" — it is a warm, high-saturation, black-ground, brushstroke look that promises an experience the building can't deliver, which for a residency program means a promise of what training *feels* like. On the Sub-I welcome materials the risk is literal: any image that idealises the hospital beyond what's there and faces the same trust problem at a smaller scale. The piece also quietly vindicates the Urology Unified Platform's restraint — a single accent on a dark ground with real states is the opposite move to decoration standing in for a colour system. Read it as a fingerprint list, and add one line to the marketing checklist: if the imagery is perfect, check what it promised.

---

### TypeRoof

**Link:** [app.typeroof.org](https://app.typeroof.org/) · [Wikipedia typesetting demo](https://app.typeroof.org/app/wikipedia/) · [github.com/FontBureau/TypeRoof](https://github.com/FontBureau/TypeRoof) · repo created 2023, pushed **16 December 2026** · Show HN **17 December 2026** · Apache-2.0 · 13★

**Type:** Tool

**What it is:** Free, browser-based type tooling from Font Bureau: a "shell" that hosts proofing and specimen layouts and a set of variable-font animation tools, built mostly in vanilla JavaScript on Vite. The Show HN points at a new demo that attempts to typeset Wikipedia's article on typography using real-world content, with the team inviting fixes at a forum.

**What's good about it:** The framing is right — a host for type tools rather than another editor — and the niche it occupies is genuinely under-served: variable-font axes treated as animation material, proofing layouts for a specimen, scale and setting tests. The Wikipedia demo is the honest kind of test case: real documents with footnotes, pull quotes, tables and mixed scripts are where typesetting breaks, and picking them over lorem ipsum is a statement of intent. Font Bureau's pedigree in type means the vocabulary underneath is real, and the README describes a shell with resource loading and state save/restore — the unglamorous plumbing that ad-hoc type tools always get wrong.

**Pros:**
- Free, open source and runs in a browser — no install, no licence, no Adobe account.
- Variable-font animation at the axis level: the one thing a studio typographer would use that Figma cannot do cleanly.
- A serious demo (real article, real complexity) and a public forum, so the gaps are acknowledged rather than hidden.
- Architected as a host for tools, so proofing, specimens and layout live in one state model.

**Cons:**
- It is a work in progress and the site says so — the Typography demo path returned a 404 today, only the Wikipedia landing loads.
- 13★, no onboarding, documentation oriented to developers running Vite locally.
- No path from a variable-font study to a production webfont or to Shareef's HTML/CSS; export claims are unstated.
- Unclear who maintains it — Font Bureau's involvement in 2026 is not stated in the README.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Typography is the cheapest place to buy distinctiveness on the surfaces Shareef controls and the hardest to fake: the residency print and social, the Sub-I welcome pack, a specimen for the program are all type-led, and a variable-font study is how you discover a display treatment that is yours instead of Inter's cousin. TypeRoof is the only new thing this week pointed at that, and the Wikipedia demo is the right kind of promise. But it is a lab, not a tool: half its routes 404 and there is no route from an axis study to a living webfont in the platform. Watch for a released export; in the meantime, the practical version of its lesson is simpler — commission or choose one display face with a reason, and test it at real document complexity rather than a hero line.

---

### Turtleneck

**Link:** [github.com/zooperfun/turtleneck](https://github.com/zooperfun/turtleneck) · created **13 December 2026**, pushed 16 Dec · **66★** · MIT · `npx skills add zooperfun/turtleneck` · version 0.1.0-alpha

**Type:** Tool (three agent skills for Claude Code / Codex)

**What it is:** Three skills that make an agent review a design before it ships: `turtleneck` for usability (flows, copy, accessibility, missing states), `turtleneck-ui` for visual polish (spacing, alignment, type, widths, states), and `turtleneck-deslop` for seeing what feels generic. It takes a Figma frame, a screenshot, a source file or a preview URL, returns numbered findings with a "Done when" condition, and ships small scripts for contrast ratios and browser measurement. The persona is a senior designer in a black turtleneck who "quotes Dieter Rams and despises Inter".

**What's good about it:** It is careful in the way a real review document is careful: measurements from a screenshot are labelled "estimated from pixels" and source-only reviews "layout not measured"; findings have a "What to keep" field so a reviewer doesn't flatten what's working; it credits the public guidance it draws on (Vercel Labs' web-interface-guidelines, Paul Bakaus's impeccable, Marie-Claire Dean's designer-skills) and is explicit that it collects no telemetry and that its accessibility checks are not a full WCAG audit. The "deslop" skill asks what earns its place rather than banning patterns, and marks its suggested direction as a `Decision:` for the author.

**Pros:**
- Every finding ends in a "Done when" check the agent can re-verify — the rare review format that is falsifiable.
- Measured rather than eyeballed: contrast and layout scripts run in one browser session at 390px and 1280px.
- Honest scope: no telemetry, no WCAG overclaim, credits and licences listed.
- Works from a preview URL as well as a screenshot, so it can walk a real flow.

**Cons:**
- The genre is now a pile-up: design-hillclimb (14 Dec), God's Eye in Design (17 Dec), design-pragmatizer, layoutlint — four design-review skills in seven days, and none of them published a test.
- It explicitly builds on impeccable, which Slop Bench ranked **#16 of 18** on Opus (14.1 against a 12.5 baseline of no skill) and which cost $141 for 25 pages.
- "Despises Inter" is a persona opinion, not a criterion — for a face the platform has chosen on purpose, that is noise.
- Alpha (0.1.0-alpha), 66★, no output of its own: it only argues with you.

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** It isn't slop — it is thoughtful — but it is redundant with evidence we already have. Yesterday's Slop Bench measured 18 of these skills on 1,100 pages and found six made Claude *worse* than installing nothing, while one sentence of plain prose beat thirteen of eighteen. A review skill built on the weakest tested family is a bet against the only data in the field. If Shareef wants the benefit, the actionable version costs nothing: put the "Done when" convention and two sentences of prose in the repo's `CLAUDE.md`, and ask for missing states by name. Read the `craft-checks` reference for the checklist; do not install three skills to get it.

---

### Craft Flow

**Link:** [github.com/ZSeven-W/craft-flow](https://github.com/ZSeven-W/craft-flow) · created **14 December 2026**, pushed 18 Dec · **385★** · MIT

**Type:** Tool

**What it is:** An "AI-native creative studio" plugin for Google Antigravity that spends your Google Flow credits on images and videos without an API key, then lets you edit the results: 4-layer RGBA separation with a 3D "explode" view, 8K alpha upscale, editable SVG `<text>`, a timeline, a "naked-eye 3D" parallax Flow Pack, and Lyria 4 music. It signs in through regular Chrome and can switch between up to ten Gmail accounts.

**What's good about it:** Two things are done properly and worth noting. First, it shows you the exact model, aspect ratio and credit quote before anything is spent, and queues and recovers work for seven days rather than resubmitting. Second, imported workflow packs are inspected with a SHA-256 audit modal and their `flow.json` and scripts are readable — a small but real nod to supply-chain hygiene. Locally editable SVG text and timeline trimming mean typography can be corrected after generation rather than accepted as rendered.

**Pros:**
- Credit-quote-first and a recover-without-resubmitting path — genuinely responsible about spend.
- Layered SVG editing and local timeline trimming: some of the output is art-directable.
- Workflow pack hashes and a source-audit modal are better hygiene than most plugin ecosystems.
- Local project state; no API key needed for the Flow path.

**Cons:**
- The marketed feature list is the 2026 template, verbatim: 3D explode, 8K alpha stickers, naked-eye 3D pop-out parallax, a paper boat sailing outside the frame. That is banana3-3d-poster with a UI.
- Driving a consumer web app through Chrome accessibility hooks, with multi-Gmail account switching, is fragile and the opposite of a studio's repeatable pipeline.
- A sprawling ~20-repo ecosystem, unsigned Windows helper, "preview" labels — surface area without a track record.
- "Ask AI to arrange shots" is a slot machine with more steps, not art direction.

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** Stars in four days measure distribution, not craft. Everything Craft Flow is proudest of — the exploding layers, the alpha-cutout sticker, the element breaking out of the frame — is the visual grammar this brief has been flagging as the default for a month: the floating subject over a product shot, the parallax poster that reads as a template in three seconds. For the residency's social creative or a client-style website, that look is the opposite of a school and a program that has to look real. Two mechanisms are worth stealing, and they are both about honesty: quote the cost before generating, and hash what you import.

---

## Slop Radar

- **The design-skill pile-up.** Four "review your UI" agent skills shipped in seven days — Turtleneck, God's Eye in Design, design-pragmatizer, layoutlint. Slop Bench measured 18 such skills and found six made Claude worse than nothing; at this volume, a new one is a signal of the genre, not of value.
- **"3D explode" as a headline feature.** RGBA layer separation, 8K alpha upscale, naked-eye 3D parallax: the same menu in every AI creative studio this month, and the same output as the poster template we skipped yesterday.
- **The brushstroke-poster look.** White-black with yellow and red, heavy brush display type, hyperreal food. It now has a Guardian feature, which means it has stopped being a style and become a genre — check creative against the six attributes before shipping.
- **"Inter means nobody chose."** This week's loudest slop guide says it, and it is a heuristic, not a law — but it does mean the platform's Inter needs a stated reason it can survive being asked about.

## Overall Assessment

The argument moved this week, and it moved the right way. Tools are being rebuilt around plain-text, versioned artifacts (Elyx's `.elyx`, Origami's engine in the open, TypeRoof treating type as data), while the only real *evidence* in the field — Slop Bench's 1,100 pages — said that a sentence of prose beat a stack of skills. The Guardian's takeaway-poster feature and Kosta's checklist are the same finding from two directions: the model averages, the average has a look, and the only thing that removes it is a person stopping to look. For Shareef, the highest-leverage move this week is not a tool. Take one screen of the Urology Unified Platform — the densest one — and run four of Kosta's seven tells over it: the empty state before data, the error when the sync fails, the loading state, and one delayed disclosure. Then write the two sentences that belong in `CLAUDE.md`. That is a bigger design lift than anything in a repo this week, and it costs an afternoon.
