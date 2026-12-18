# AI Design Intel — December 15, 2026

Sources scanned: X (**available, index stale** — two `site:x.com` phrasings plus keyword searches; every status ID was decoded against the snowflake epoch: @froessell **3 Feb**, @tkkong **18 Mar**, @ycombinator **7 Aug / 22 Oct**, @amasad **29 Jul**, @alex_barashkov **1 Oct**, @GoogleAI **18 Mar**, @AdamFard **24 Apr**. **Zero results inside the window**, fourth day running; X contributes vocabulary — "the most common AI design tells", "an AI agent that lives inside Figma" — not items). Reddit (**all six subs blocked** — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion`, `FigmaDesign` each returned **HTTP 403** and an identical 190 KB HTML challenge body to one polite request with a browser UA; the `web_search` fallback for r/UI_Design returned only old threads and the standing rule that AI-generated designs belong in the monthly megathread — no in-window items). HN (**`hnrss.org/newest` came back HTTP 200 this run but its index only reached back to June**, so Algolia `search_by_date` was used with a hard `created_at_i > 1765152000` (8 Dec) filter across six queries — `AI design`, `generative design`, `typography`, `font`, `design tool`, `branding`; ~150 stories read. No Slop UI resurfaced at 211 points and is already judged on 13 Dec). GitHub (**REST `created:>2026-12-08` on `ai design`, plus topic searches `typography`, `design-tools`, `generative-art` — `generative-art` returned nothing in-window; `design-tools` and `typography` remain more than half counterfeit installers — "Illustrator Rakalor", "After Effects Bebamar", "Cinema 4D 2027", "Proteus Design Suite" — discarded on sight**). Google News (**four RSS queries filtered to 8–15 Dec: `AI design tool`, `graphic design AI`, `brand identity AI`, `typography font design`**). Plus direct feeds checked: **Design Week, Creative Boom, Figma release notes, Awwwards SOTD**. Candidates considered: **60** after stripping stale, counterfeit, sponsored and already-judged. Passed the bar: **8**.

**Previously judged and deliberately not re-run:** design-hillclimb, Inkset, Sans AI, Yehor Herasymenko '26, Yogi Suria — One Thread, Fontsketch, Nature News & Views Style, Dentally rebrand (14 Dec); LLM UI Smells, Ramp "Solar System", Daniel Reeve, No Slop UI, Ethiack, Fine Acts, Griflan Labs, App Craft Pro, "The Content Architecture"'s cousin in genre (13 Dec); Riotters × Aevion, Color Schemer Desktop Studio, Twistly, OpenShanshui, Nothing Ear, 205TF Clarenville, OpenType → Unicode, Motion Skills (12 Dec); FLORA Ivy, Sibling Rivalry × Heisman, Sam Rose's harness, "What Makes Generated UI Good?", Creative Bloq handwriting-font piece (11 Dec); Nano Banana 3, Google's "AI in the AI Era" identity, Manual × The Social Hub, Slop Sans, moodboard-first (10 Dec); Canva Cora/Craft, JKR × New York Philharmonic, Wield (9 Dec).

**Screened and dropped:** **Ideogram rebrand by How&How** (Brand New reviewed 8 Jun 2026 — coverage resurfacing via Google News, six months old); **Koto × Faculty AI** (Creative Review, 12 Dec **2024**); **London Fire Brigade typeface** (Creative Review resurfacing 9 Dec; the exhibition ran September 2022); **Luciole Mono** (190 points on HN, but 28 Nov — 17 days out); **Obel Mono Masked** (5 Nov); **Radio Ga Ga** analog-dial AI radio (designboom, 28 Nov — a month old, lovely, out of window); **Figma adds GPT-6.3 Astra to Make** (14 Dec, Crypto Briefing — a model swap announced as design news, no craft); **"Booms & Shakes: 2026 wrapped"** (Creative Boom, 14 Dec — a year-in-review, useful for context, not an artifact); **Figma Community connectors** (14 Dec — plumbing); **NAPA / Renesas / TSMC "AI design"** items in Google News (industrial EDA and ship design, not visual design); **Creative Boom 2027 predictions** (7 Dec — already judged 8 Dec as a genre); **nineteen counterfeit-installer repos and five CoreGold/Nano Banana funnel repos**; **`AlphaFishu/Ninode`** (9★, 12 Dec — real app in a simulated phone beside your agent, promising, held for a later brief because three agent-visual-feedback tools arrived the same week and one was enough); **`riggssssss/prelude`** (1★, 14 Dec — a fifth design-system skill, no evidence yet).

## Executive Summary

| Find | Type | Verdict | One-line why |
|---|---|---|---|
| "Machines have no fear" — Mirek Nisenbaum, Base Design | Idea | ✅ Adopt it | Names the exact pre-AI habit that made design machine-like: using patterns as alibis, explaining every choice without admitting to making one |
| Basel city brand — Made Identity | Work | 👀 Watch it | A B shaped by the Rhine's bend, an existing local grotesque extended into Basler Sans, one strict grid — the pattern for deriving a mark from a verifiable fact |
| Figma — "Prototype with more creative control" | Tool | 👀 Watch it | Easing, timing and delay become variables and motion instances autoplay — motion tokens, finally, as a design decision |
| Ferrule | Tool / Technique | 👀 Watch it | Seven passes in a fixed order, computed contrast gates ("contrast is a gate, not a preference"), licence-verified font records, and a refusal list that reads like the platform's own |
| Monofy | Tool | 👀 Watch it | A working type designer's OFL-to-monospace converter that restores stroke weight and cuts the cell where the `n` fits — the checkable version of "give the mono a job" |
| Cherrypick | Tool | 👀 Watch it | The header from A, the pricing from B, the colours from C — instructions attached to exact crops, exported as one PNG an agent or a designer can act on |
| The Content Architecture — Edoardo Lunardi | Work / Tool | ❌ Skip it | A well-made Next.js kit that won SOTD on typography; "committed decisions" is a good argument, but a boilerplate that makes every buyer's site the same is the tasteful template farm |
| Soularsol — Manifest | Work | ❌ Skip it | Coherent and warm, but a palette, a serif and a sun-eye emblem are a moodboard, not a system — and nothing except the founder's line about "AI copycats" transfers |

---

### "Machines have no fear" — Mirek Nisenbaum, Base Design

**Link:** [Design Week — "Machines have no fear: Judgement and accountability remain ours"](https://www.designweek.co.uk/machines-have-no-fear-judgement-and-accountability-remain-ours/) · Opinion, **14 December 2026** · by **Mirek Nisenbaum**, partner at **Base Design**
**Type:** Idea

**What it is:** A short opinion piece arguing that AI has nothing at stake — it can describe an apple's chemistry and render a flawless one but has never tasted one — and that the actual shift is not machine-versus-human authorship but the return of judgement: who noticed a nuance the obvious answer missed, and who is accountable for choosing.

**What's good about it:** The central move is a diagnosis of *design* rather than of AI, and it is uncomfortable because it is true. *"We didn't stop making decisions; we learned to disguise them as inevitabilities. That is how creative work becomes machine-like. Not by using patterns – all creative work uses patterns – but by using patterns as alibis."* Then the sharpest sentence in the piece: *"When avoiding the wrong answer matters more than finding the right one, convention starts dressing up as judgement."* And the mechanism beneath it: *"much of what we called creative work was simply the production of competent work, performed slowly enough to look valuable. Judgement and execution arrived together, so we confused them. Now that the machine can handle more of the execution, the difference is becoming harder to invoice."* The description of the alibi in practice is instantly recognisable: *"Clean layouts and solid typography. A strategy containing all the correct nouns… None of it was bad – bad would almost have been interesting. It was competent, sensible and defensible. If challenged, we could explain every choice without admitting to making one. Users expected it, competitors did it, the data supported it – and everyone agreed."* The corrective is not a method but a question, and it is a good one: *"did anyone pick up on a nuance or feeling that the obvious answer missed?"* The closing image is the right register for what designed software should feel like: *"One thing gets louder; another disappears. The language changes; the giant type gets smaller. The project stops trying to impress other designers and starts doing its job."*

**Pros:**

- Distinguishes pattern-**use** from pattern-**as-alibi**, which is the cleanest definition of slop I have read this month — it indicts the reasoning, not the colour or the grid.
- Supplies a review question that any person can apply in ten seconds to any screen, deck or poster: *did anyone pick up on a nuance the obvious answer missed?*
- Correctly located the pre-AI origin of the problem (shared references, shared best practices, the same 2019 sites) rather than blaming models for inventing it — models, it says, "studied us and scaled it."
- The accountability point is the right one for a clinical setting: judgement and accountability "remain ours," which is also the sentence a faculty member needs to hear about an AI-assisted platform.
- Short, quotable, no jargon; usable almost verbatim in a design review or a client conversation.

**Cons:**

- **It is an essay, not a method.** It tells you what to value and nothing about how to produce it, check it, or train it. There is no rubric, no case, no before/after.
- The authority is autobiographical — *"Perhaps you once stood outside a museum wondering whether it was built for people like you"* — which is persuasive but does not scale to a team, a coordinator, or an agent.
- It sets up a bit of a strawman: "we all made interchangeable work" is a flattering confession that lets the writer be the exception, and it leaves no room for the ways AI genuinely helps (exploration, thumbnails, speed of trying six directions).
- Published as an opinion column in trade press with no disclosed brief or client outcome; the comfortable position is that judgement belongs to the person writing the column.
- "AI has nothing at stake" is true but easy; the harder question — what do you do when the client cannot tell the difference — is raised and not answered.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Adopt it as a **review standard**, not a technique, in the same way the Daniel Reeve piece became the standard for hand-made texture. "Patterns as alibis" is the exact test the **Urology Unified Platform** needs and has never had in writing, because the platform is *already* dark, single-accent, Inter and SVG-iconed — which means its house style is now available as an alibi too. A screen can pass every rule on the LLM UI Smells list and still be nobody's decision: the badge that is always true, the mono eyebrow, the count that repeats the number under it — each one is defensible (""we always show status"", ""the system uses mono for metadata"") and none of them admits to a choice. The move this week is small and free: add two questions to the top of the platform's review sheet — *what did we choose here that the obvious answer missed, and what was removed to make room for it* — and, for the **marketing and social creative**, the museum test (is this trying to impress other designers or doing its job). The **Chapter Player** and the **Sub-I welcome materials** are where the "one thing gets louder, another disappears" sentence should be checked: if nothing gets louder, the piece has no judgement in it, only tasteful production.

---

### Basel city brand — Made Identity

**Link:** [Creative Boom — "Made Identity brings the bend of the Rhine into Basel's beautiful new city brand"](https://www.creativeboom.com/news/made-identity-brings-the-bend-of-the-rhine-into-basels-new-city-brand/) · published **15 December 2026** by Tom May · launched **5 December 2026** · agency [Made Identity](https://www.made-identity.ch/), Zurich · type foundry collaborator **Optimo**
**Type:** Work

**What it is:** A unified brand for the city of Basel, bringing the tourist office, the canton's initiatives and dozens of other city organisations under one identity: a wordmark whose **B** is shaped by the bend the Rhine makes as it curves through the city, that curve reused as a secondary device (a ribbon of repeated wordmarks, a red stylised B on street displays), a **strict grid that leaves a lot of room for photography**, and **Basler Sans** — Optimo's Basel Grotesk extended with the character of the B.

**What's good about it:** Three decisions are doing real work. **First, the motif is a verifiable property of the place, not a civic cliché.** No shield, no basilisk, no "dynamic swoosh of progress" — the B's top edge is the river's actual bend, and the write-up's test of it is the right one: *"obvious once you know what you're looking at, but subtle enough to avoid feeling clunky."* **Second, one curve becomes a system.** It is not a logo flourish: the bend reappears as a ribbon of repeating wordmarks in campaign assets, as the red shape of a street-side display, as the licence to make a rounded form out of type. **Third, the typeface is an extension rather than a new commission** — Optimo's Basel Grotesk given the B's character, so the city keeps a local grotesque with a lineage and gains one distinguishing letterform. That is cheaper than commissioning a face and more defensible than buying a default. The context does the rest: Basel is the **Basel School** (Armin Hofmann, Emil Ruder), and the creative director frames it as *"a homage in several layers"* — *"We weave the unmistakable DNA of the Basel School and Swiss Style together with the Rhine as the city's lifeline and the historic colours that shape its cityscape."* The design history is local, which is the only way a reference is a reference and not a costume. The campaign copy also avoids the abstraction trap: *"Entdecke deine Lieblingsecke"* (discover your favourite corner), *"Eine Stadt zum Verlaufen"* (a city to get lost in) — plain, human sentences over unlit photographs of the Münster, a café table with tea and cake.

**Pros:**

- The mark derives from a fact you can point to on a map — the method every institutional identity should start with, and the opposite of a generated symbol.
- One curve reused as mark, device and display shape: the cheapest form of system coherence there is.
- Basler Sans continues an existing local typeface instead of adding another bespoke face — recognition preserved, licence simpler, character gained in one place.
- A lot of white space and a strict grid, with plain slogans over real photography — discipline in the layout, warmth in the language.
- It solves the **multi-entity problem**: a dozen city logos speaking in a dozen voices collapses into one system, which is exactly the problem a hospital department has with its programmes (Sub-I, recruitment, Grand Rounds, alumni).

**Cons:**

- **The B flourish lives only in the wordmark.** At favicon size, on a letterhead, or in a partner logo lock-up it will either vanish or read as a wobble, and nothing in the coverage says how it survives below display size.
- The system leans on commissioned photography. Strip the images and what remains is a grotesque, a curve and a grid — good, but not distinctive on its own.
- The coverage is trade-press friendly, not critical: *"who can disagree with that, because no one can own the river"* and *"I reckon they've done an excellent job"*. Rollout across the multiple city offices, cost and adoption are not discussed.
- **"A homage in several layers" of Swiss Style is a risk, not a triumph.** Basel School is a reference anyone can buy; the identity's distinctiveness rests almost entirely on the river curve. Without it, this is a very good generic Swiss civic brand.
- Colour is described loosely (neutral plus "historic colours", a green accent) and the palette's job is unclear from the write-up — my read is the copy and images, not the site itself.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** This is the most useful reference of the week for **premium client-style websites** and for any residency or Sub-I identity work, because it models the correct sequence: find one verifiable fact about the institution, make it the mark's single distinguishing detail, extend an existing typeface rather than buying a new one, and let a strict grid and real photography carry the rest. For Shareef that fact does not have to be a river — it can be the shape of the OR block, the street the hospital is on, the number of residents in a cohort, the literal curve of a ureter — the test is that it is **true and checkable**, which is what makes it a decision rather than an alibi. The **"extend, don't commission"** lesson is the operational one: if the program already prints in a good grotesque, give it one distinguishing letterform instead of adding a fifth family to the deck. Watch rather than adopt because the proof here is a marketing hire's read of a launch that is ten days old, the small-size behaviour of the B is unknown, and the system is a civic-scale rollout with a photography budget — the principle transfers, the production does not.

---

### Figma — "Prototype with more creative control"

**Link:** [Figma release notes — 10 December 2026](https://www.figma.com/release-notes/) · [help centre: Make interactions with AI](https://help.figma.com/hc/en-us/articles/24004778051479-Make-interactions-with-AI)
**Type:** Tool

**What it is:** Figma Design's 10 December release: **easing and timing variables for prototypes** (apply a motion variable to an interaction to control duration, easing and delay); **autoplay and looping** for motion instances so they play and repeat without a manual trigger; the Figma agent can build connectors between frames, edit existing wired prototypes and create interactive component sets; and external agents (Codex, Cursor and others) can create, read and edit wired prototypes **through Figma's MCP**, with interactions translated into code for a codebase.

**What's good about it:** The important part is not the agent and not the autoplay — it is that **duration, easing and delay become variables.** That is the difference between a motion *look* and a motion *decision*: until now an easing curve was a value set on one interaction, invisible, unnameable and impossible to review, which is how a product ends up with nine different decelerations and no one able to say which is the house curve. A variable is named, can be argued about, and can be reused — the same move Ramp made when it gave Plex Mono the job of reporting what the machine just did. Second: **autoplay and looping** mean a motion instance can be inspected as it will actually run rather than clicked through frame by frame, which kills the "click to see the animation" demo where half the timing errors never surface. Third: the **MCP route** means the prototype's interactions are readable by the same agents that write the code — a decision recorded in the prototype can now travel to the build instead of being re-invented there.

**Pros:**

- Timing and easing as **named variables** is motion tokenisation done at the right layer: reviewable, reusable, arguable.
- Autoplay/looping makes the prototype honest about the loop — the state a user will actually see, not a click-through performance.
- Agent + MCP can build and edit wired prototypes and hand interactions to code, which narrows the spec-to-implementation drift that eats motion craft.
- Ships on all plans as part of Figma Design — nothing to adopt, no new service.

**Cons:**

- **Figma-native.** If the platform and the Chapter Player are built in code, this feature can only inform them — someone has to translate it into CSS custom properties by hand. The direct payoff depends on a Figma prototype existing.
- Variables control values, not principles. An interactive component can now be wired with bad motion faster and more consistently, which is the standard trap of tooling.
- External agents editing prototype wiring through MCP can silently change a flow; the review burden moves onto the review that nobody does. Nothing in the release notes addresses diffing or approval for agent edits.
- No mention of reduced-motion or performance: an autoplaying loop is perpetual motion on screen, and the reduced-motion question does not disappear because the artefact is a prototype.
- Feature-list release with four bullets and a video; no published example of the variables being used, so the craft argument is mine, not Figma's.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Watch the release, adopt the idea. The platform's motion runs through CSS transitions scattered across components; the discipline this release points at is three named tokens — a fast enter, a standard move, a slow settle, each with a stated duration and curve — defined once and used everywhere. That is what makes the **Urology Unified Platform**'s interactions feel authored rather than assembled, and it costs nothing to do in CSS this week without touching Figma. It matters more on the **Chapter Player**, which has a light theme and chapter transitions: a single curve applied to every chapter change is the difference between a player and a slideshow. But the verdict is Watch because Shareef's surfaces live in code and this is a prototyping feature; the value is the *vocabulary* (name your easing), not the product. If a Figma prototype is ever used for a client website, the autoplay/looping half immediately becomes the honest way to present motion in a review deck.

---

### Ferrule

**Link:** [github.com/izynu/Ferrule](https://github.com/izynu/Ferrule) · [izynu.github.io/Ferrule](https://izynu.github.io/Ferrule/) · created **10 December 2026**, pushed **12 December** · MIT · **2★**, 0 forks · Python, no API key · by **Zynu** and **Shraddha**
**Type:** Tool (agent skill) / Technique

**What it is:** One agent skill that activates on interface work and runs **seven passes in a fixed order** — Direction, Composition, Color, Type, Surface, Motion, Evidence — each backed by a deterministic standard-library tool: 31 style directions with "the context each one harms", OKLCH colour ramps with computed contrast gates, 165 font records carrying licence and source with 66 curated pairs, a motion purpose test, and a claim ledger of verified / inferred / unverified.

**What's good about it:** The arguments are the right arguments, and two of them are things a design director would say out loud. **"Contrast is a gate, not a preference"** — with the case that should worry Shareef most: *"Muted gray on a dark card reads as 'premium' until it is measured at 2.9:1."* That is the exact failure mode of a premium dark single-accent system, and it is invisible to review by eye. **The fixed order is defended, not assumed:** each pass "removes a class of mistakes the next one cannot recover from" — direction before composition before colour before surface — which is the sequence an art director actually works in and the one agents skip when they start at a palette. The **type records** carry licence and source and are filtered by script and licence, with fallback metrics to prevent layout shift — so the font claim in a deliverable can be audited, which is the thing that gets you in trouble on a hospital or university project. The **motion pass** is a purpose test before any keyframe, transform and opacity only, with a real reduced-motion path. The **refusal list** is the most concrete of any such list so far: purple or violet gradients standing in for a decision; pill-shaped buttons as default geometry; emoji as interface icons; fake reviews and "trusted by" rows; vague hero copy; **scroll hijacking, parallax on text, custom cursors, delayed entrances**; AI-generated stock presented as product screenshots; placeholder body copy shipped. And its bookkeeping is honest: the counts on the site are generated from the files and the build fails if they disagree; the audit flags the mechanical rules and says plainly that "the rest are review rules in the skill." One more thing worth crediting — a commit on 12 December fixes its own competitive analysis to record that **impeccable is ahead of Ferrule, not behind**, and another records that the repo's own audit caught em dashes in its roadmap. A rule-set that polices itself is rare.

**Pros:**

- Contrast computed rather than eyeballed, with the dark-card grey case named — the single most likely defect in the platform's UI.
- Fixed-order passes with a stated reason for the order; depth adapts ("a two-line spacing fix gets a two-minute pass").
- Font shortlist carries licence, source and fallback metrics; you cannot recommend a typeface you cannot license.
- Refusal list is specific and matches the year's slop vocabulary, including motion tells (scroll hijack, parallax on text, custom cursors).
- Small skill file with references loaded per pass; four deterministic tools, standard library only, same input same output, can run in CI.

**Cons:**

- **Two stars, zero forks, five days old**, one author who also maintains the five supporting repos it credits (Fontlore, Ochrelle, Weftline, Chromary, Arguo). This is a personal toolchain, not a community-tested one.
- It is the **third design-engineering agent skill in a week** (design-hillclimb, Inkset, No Slop UI). Its claim to be different is evidence and refusals; nothing published yet shows it producing a better screen than a careful brief would.
- Seven passes and eight references is a lot of prose for an agent to hold; the spec is long enough that a model will drop the middle. It competes with your own rules for context.
- **Nothing about content or editorial direction** — tone, what to say, what the page is for. Like all of this genre it produces a clean surface, not an idea, and it cannot tell you the page should not exist.
- The "context each one harms" list for 31 styles is the most interesting idea in the repo, and it is the least documented.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Ferrule is the closest match yet to what the **Urology Unified Platform** actually needs: a computed contrast gate for muted greys on a dark ground, one material and one radius logic, and a refusal list that reads almost like the platform's own rulebook (no pills as default, no emoji icons, no delayed entrances). But the verdict is Watch because it is five days old, two stars, and the third member of a crowded genre — and because design-hillclimb, adopted yesterday, is already the mechanism. The sensible move is to take **two checks and one page**: run the contrast gate over every muted text pair in the dark UI, and read the "31 directions, and the context each one harms" page before the next residency marketing piece — a list of when a style is *wrong* is more useful for a program than another list of styles that are right. Do not install a second skill this week; rules compete for the same context and the platform already has an `AGENTS.md`.

---

### Monofy

**Link:** [github.com/sursly/monofy](https://github.com/sursly/monofy) · [live tool](https://sursly.github.io/monofy/) · created **10 December 2026**, pushed **11 December** · MIT · **2★** · by **Ty Finck** (type design at Etcetera Type Co), 34 public repos
**Type:** Tool

**What it is:** A browser tool that turns a proportional **OFL** font into a monospaced family: every glyph gets one advance width and is centred, wide glyphs are squeezed with proportional stroke-weight restoration, narrow letters (`i`, `j`, `l`, `r`, `I`) get flat serif bars merged into their outlines, italics are squeezed upright and slanted back to the measured angle — and the output is a zip of `.otf` files with `OFL.txt` and a `FONTLOG.txt`. Nothing is uploaded.

**What's good about it:** The defaults are the product, and they are the defaults of someone who has drawn type. **The cell width starts where the `n` fits, not at the average glyph** — with the reason stated: *"condensed fonts often have an `n` wider than their average glyph, and squeezing the most common letters makes text dark and crowded."* **Stroke weight is restored by measuring each stroke of the original outline and moving it sideways** (default 75%), because squeezing thins vertical stems most, diagonals less, horizontal bars not at all — and the preview tints squeezed glyphs amber and overflowing glyphs red so you can see the compromise instead of discovering it in a terminal. **The italic angle is measured from the stems of `l`, `n` and `H`** *"because the declared angle in the font is often rounded."* The licence handling is the part every "convert a font" hack skips: it reads name IDs 13 and 14, accepts only SIL OFL, blocks other licences and variable fonts, reads Reserved Font Names from `OFL.txt` and the copyright notice and refuses a name that contains them, keeps the original copyright with a "Monospaced derivative" line, and writes a FONTLOG. And the limitations are listed without being asked to be: flat rectangular serif bars, wide glyphs keeping narrow counters, lost GPOS mark positioning, hinting dropped, OTF/CFF output always.

**Pros:**

- Real typographic judgement in the defaults: cell from the `n`, per-stroke weight restoration, italic angle measured rather than trusted.
- Licence compliance built in — OFL field check, Reserved Font Name enforcement, FONTLOG, derivative naming — which is what makes the output shippable on a university or hospital project.
- Fully local, no install, no account; MIT tool, OFL output.
- Honest limitations section and a README that explains the trade rather than selling the result.
- Authored by a working type designer, which is the only credential that matters for a tool like this.

**Cons:**

- **Variable fonts are blocked** and static instances are required, so a variable source such as Inter needs instancing first; one family at a time.
- Monospacing by squeezing is a compromise, not a drawing: wide glyphs (`m`, `w`, `M`, `W`) keep tight counters or overflow, and the result is a derivative rather than a mono designed on a grid — the README says as much.
- Two days, two stars, one author; hinting is not kept and the output is CFF, so rendering at 11–12 px on Windows terminals is unproven.
- Kerning and GPOS are removed by design (correct for mono) but stacked accents will fall back to default positions — a problem for any accented faculty name in a mono table.
- No test of the output in a real editing environment; the tool shows the specimen, not the paragraph.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** This is the missing half of the "give the mono a job" argument the platform has been running since Ramp: if the interface needs a second, data-only voice that still belongs to Inter, the choice is either a drawn companion or a derived one, and Monofy is the first tool that does the derived one with a type designer's checks. The practical caution is real — Inter is variable and would need static instances, the output is squeezed rather than drawn, and reserved-name status is exactly what the tool will adjudicate — so watch, and if the platform's mono is to change, treat this as the way to **test the idea in an afternoon** rather than as the way to ship a typeface: build one specimen, set a column of lab values and audit timestamps in it at 12 px, and see if the numbers align without manual kerning. It also connects to the Sans AI lesson two days ago — a new tool earns its place by inheriting the typesetting behaviour of the one it replaces before it gets to look like anything.

---

### Cherrypick

**Link:** [github.com/tolgahanbora/cherrypick](https://github.com/tolgahanbora/cherrypick) · live at [cherrypick.tolgahanbora.com](https://cherrypick.tolgahanbora.com) · created **11 December 2026**, pushed **13 December** · MIT · **11★** · JavaScript, ~794 KB, local-first
**Type:** Tool

**What it is:** A browser board where you import screenshots, drag a rectangle around the parts you like — *"the header from A, the pricing from B, the colours from C"* — attach an instruction to each pick ("keep this spacing", "use this card layout"), and export **one annotated PNG** containing the crops, their source names and numbers, and your notes. State persists in the browser; no account; the export is meant to be pasted into Claude, ChatGPT, Cursor or sent to a designer.

**What's good about it:** It fixes the actual bottleneck of AI-assisted design, which is not generation but **briefing**. A prompt that says "make it feel premium" loses; a screenshot with no annotation loses; but a crop of a real header with the sentence *"keep this spacing"* pinned beside it is a direction, and the agent or designer can see exactly which pixels the sentence is about. The design of the artefact is right: each pick carries its source, a number, and the instruction, so a board of six picks reads as an ordered argument rather than a collage of admiration. It runs locally, with keyboard-entered crop coordinates for precision, and — importantly — it works on **other people's** screenshots, which is how references actually get collected. MIT, 794 KB, nothing uploaded, no sign-up.

**Pros:**

- The instruction sits beside the exact crop it refers to: the difference between "more premium" and "this gap, not that one".
- One exported PNG is a shareable artefact for a coordinator, a developer, or an agent — no link that expires, no tool account.
- Local-first with persistence; keyboard crop coordinates; sample board and onboarding so the first use is obvious.
- 11 stars in four days with a demo GIF and a real onboarding flow — the fastest growth of any design tool in this week's GitHub scan.

**Cons:**

- **It is a compositor, not an art direction.** A board of six borrowed details is how Frankenstein screens get specified, and nothing in the tool warns you that the header from A will not survive with the palette from C.
- Four days old, one developer, no tests mentioned; the feature list (backup, undo, reorder, onboarding) landed in the first 48 hours, which is launch speed, not maturity.
- It overlaps the **moodboard-first** idea already judged on 10 December — this is the sharper mechanic for the same idea, not a new idea.
- The crops are pixels only: no colour sampling, no typeface identification, so an agent still guesses hexes and font names — the board can carry a wrong guess with great precision.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** For **marketing and social creative** and for **premium client-style websites**, the place this earns its keep is when Shareef has to brief someone else — a designer, a coordinator, an agent — and the reference is a real piece of work rather than an adjective. The board is the missing middle between a mood board (too vague) and a Figma file (too much work for a direction): *this* header, *these* colours, *keep* this spacing. It is **not** for the **Urology Unified Platform**, where the design system is already codified and the risk is importing someone else's decisions into a system that has its own; the platform's problem is not a lack of references. Watch rather than adopt because it is four days old and because the tool has no opinion about whether the six things you picked belong together — the composition is still yours, which is the correct division of labour but also the honest limit.

---

### The Content Architecture — Edoardo Lunardi

**Link:** [Awwwards SOTD, 15 December 2026](https://www.awwwards.com/sites/the-content-architecture) · live at [contentarchitecture.dev](https://www.contentarchitecture.dev/) · score **7.46** · two-colour palette `#F1EEE7` cream and `#232323` near-black · Next.js, Sanity
**Type:** Work / Tool (a paid starter kit)

**What it is:** A paid, "agent-ready" starter kit for Next.js and Astro — a content architecture for Sanity with a page builder, fetch layer, SEO, i18n, redirects, forms — sold as a repo with `AGENTS.md`, a dozen skills, an `llms.txt`, and a token-light Markdown twin of every page. It won Awwwards Site of the Day.

**What's good about it:** One argument is genuinely good and belongs in the platform's rulebook: *"Committed decisions are also why agents work here: inside them an agent ships, without them it redesigns."* That is the design-systems case for AI agents stated in a sentence — the reason an agent can add a page to a system that has made its decisions, and why it proposes a new architecture every run in one that has not. A second good rule sits inside the translation feature: the one-click translate follows the client's style guide and glossary and *"never overwrites a page someone edited by hand"* — the correct precedence of human edit over automation, which most AI content features get backwards. And the page itself is disciplined: two colours, cream and near-black, editorial typography, a clear sales hierarchy, a real 404, a pricing section that states what it is not.

**Pros:**

- "Committed decisions" is the right frame for design systems under agents, and it matches design-hillclimb's "settled decisions" from yesterday.
- The hand-edit precedence rule ("never overwrites a page someone edited by hand") is the pattern any AI content automation should copy.
- Two colours and an editorial grid; it earned its 7.46 on typography rather than novelty.
- Honest positioning: *"What is this not?… no UI kit or component library to theme"* — it does not pretend to be design.

**Cons:**

- **Its subject is plumbing.** Sitemaps, redirect redirects, schema factories, CDN bypass, draft mode — this is a developer starter kit, not a design artifact; the design intel it carries is a palette and an editorial page.
- **A SOTD for a sales page for a boilerplate** is a jury rewarding typography on a shop window, not a brand system on a client — a weak signal for what "premium" means.
- The template-farm risk is structural: the same six pages shipping to every buyer is the definition of a template, even a tasteful one. The "showcase of sites already shipped" is the argument and not yet evidence.
- $ and sales-final with no trial: you cannot read the real repo before buying, so the "browse the real repo above" invitation is a screenshot.
- The `llms.txt` and Markdown-twin moves are interesting for client sites but are a documentation strategy, not a design decision.

**Should we...**

- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** It is the well-made version of the thing Shareef is trying to get away from: a kit that makes every buyer's site the same, wearing a very good cream-and-black suit and an `AGENTS.md`. Skip the product, keep two lines for the rulebook: "committed decisions are why an agent ships instead of redesigning", and "automation never overwrites a page a person edited by hand" — the second is the governance rule any AI-assisted content work on a program website will eventually need. For the **premium client-style websites**, the palette is a pleasant reminder that cream and near-black still outclass a gradient, but the residency programme's identity should be derived (see Basel) rather than bought.

---

### Soularsol — Manifest

**Link:** [Design Week — "Manifest builds weathered visual identity for Jules von Hep's jewellery brand Soularsol"](https://www.designweek.co.uk/manifest-builds-weathered-visual-identity-for-jules-von-heps-jewellery-brand-soularsol/) · published **15 December 2026** · agency [Manifest](https://manifest.group/) · site [soularsol.com](https://soularsol.com/)
**Type:** Work

**What it is:** Brand strategy, identity and messaging for Soularsol, a new jewellery label by beauty-industry veteran Jules von Hep — handcrafted in Jaipur, positioned as daily-wear objects that gather memories. The platform is "Soular-Powered"; the assets are a **sun-eye emblem** (white circular mark on an olive tote), a wide vertical serif wordmark, a blush-cream / red-sandstone / olive palette, and campaign copy set in serif capitals: *"LIGHT WITHIN US · LIGHT ABOVE US"*.

**What's good about it:** The strategy is a real tension and it is stated cleanly: fine jewellery is often too precious for daily wear, fast fashion too disposable to hold value, so Soularsol sits between them as *"objects that carry memories and places that reflect who the wearer is becoming"* — and the founder's own line is more ownable than the agency's: pieces that *"feel unearthed rather than bought"*. The palette does actual work: blush-cream, red sandstone and olive feel sun-warmed and archaeological rather than luxe-by-default (no black, no gold-on-white), and it holds across a multi-panel editorial collage without a gradient anywhere. The vertical wordmark with flanking taglines is a legitimate editorial move — it makes a poster out of a portrait and gives the campaign a recognisable furniture. And the founder's remark is the sentence of the day for anyone selling craft: *"In a world full of AI copycats, it mattered that real people brought this to life."* That is a client saying the quiet part out loud — provenance is now a purchasing criterion.

**Pros:**

- A specific positioning with an actual adversary (too-precious fine jewellery on one side, disposable fast fashion on the other).
- A warm, non-obvious palette that survives across collateral without a single gradient.
- The vertical serif wordmark with flanking taglines is a reusable editorial device for posters and covers.
- The "unearthed rather than bought" vocabulary is concrete and describable — not a list of adjectives.
- The client's own testimony about "AI copycats" is a useful signal about what buyers now ask for.

**Cons:**

- **No system.** Palette, emblem, serif and a wordmark — nothing in the article specifies the grid, the type pairing, the scale, the clear space or any application rule. A designer could not apply this without asking.
- The name is a pun ("Soular-Powered") and the emblem is a sun with an eye in it; the combination is the indie-lifestyle default, closer to a moodboard than an identity.
- It is a press release in form: founder and strategy director quoting each other, no independent critique, and a video that does not load in the article.
- Jewellery and lifestyle category — the only transferable elements are the warmth of the palette and the memories framing; nothing addresses type at small sizes, layout, or an institutional context.
- "Weathered" and "unearthed" are asserted in the copy but the described assets are clean studio collage; the wear is in the words, not obviously in the work.

**Should we...**

- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** It is tasteful and coherent, and it is still a moodboard: a palette, a serif and a sun-eye emblem with no rules, no grid and no method — which is precisely the gap between a brand and a designed system. Nothing here can be tested on a screen or a page, and the category (daily-wear jewellery) has no surface in common with the **Urology Unified Platform**, the **Chapter Player**, or a Sub-I packet. Take two things and leave the rest: the palette if a **marketing or social** piece needs warmth without drifting into corporate blue, and the founder's sentence as a reminder that clients can now smell an average — which is an argument for the kind of named, accountable authorship the Nisenbaum essay above asks for.

---

## Slop Radar

- **The boilerplate wearing `AGENTS.md`.** A template sold as "committed decisions" will make every buyer's site the same — the farm is back, with better typography and an agent-ready sticker. Ask of any system: would this look identical in a competitor's hands?
- **The refusal list as a house style.** Third design-engineering skill in a week, each with a list of banned moves (no pills, no gradients, no emoji icons, no custom cursors). Applied without a positive direction, the same eight refusals produce the same beige — the refusals have become a look.
- **Eyeballed contrast on dark.** "Muted grey on a dark card reads as premium until it measures 2.9:1." The premium-dark register's most common defect is invisible to taste and visible only to a computed ratio.
- **Model-name churn reported as design news.** "Figma adds GPT-6.3 Astra to Make" is a vendor swap, not a design capability; the headline is the integration, the craft is unchanged.
- **Provenance as a slogan.** Clients now say "in a world full of AI copycats" — which is correct and also the new thing to fake. "Made by humans" is a claim that needs a name, a process and a date attached, or it is just another line of copy.

## Overall Assessment

The week's finds all point at the same word: **decisions**. Nisenbaum names the opposite — patterns used as alibis, work where you can "explain every choice without admitting to making one"; Ferrule makes contrast a computed gate rather than a preference and keeps a ledger of what was actually verified; Basel derives a B from the actual bend of a river and extends a typeface it already had; Figma turns easing and timing into named variables; Monofy measures the italic angle because the declared one is rounded. That is where AI-assisted design craft is heading — away from "what does it look like" and toward "what was decided, by whom, and can you show the measurement." The counter-risk is already visible: the anti-slop vocabulary is being captured faster than the craft, so the refusal list itself (no purple, no pills, no gradient, no emoji) becomes the next template, and a kit can win Site of the Day for being the polished version of the thing we are escaping.

The single highest-leverage move for Shareef this week is a **one-hour contrast audit of the Urology Unified Platform's dark UI**: list every text style that sits on the dark ground at less than full white — muted labels, helper text, table headers, disabled states, placeholders — compute the ratio for each, and raise anything below 4.5:1 (or 3:1 for large text) to an explicit token. It is the one defect a design director's eye is worst at catching and the one a hospital product can least afford; it is measurable today, needs no tool, no prototype and no Figma file; and it is the perfect demonstration of the standard this brief keeps circling — a choice you can defend with a number rather than an adjective. Pair it with the two review questions from Nisenbaum (*what did we choose here that the obvious answer missed, and what did we remove to make room for it*) and the platform's next pass moves from tasteful to decided.
