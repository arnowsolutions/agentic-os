# AI Design Intel — December 13, 2026

Sources scanned: X (**available, index stale** — six `site:x.com` phrasings across "AI design" art direction, design director, Figma plugin, typography and design-tool threads. Search order is not chronology, so every status ID was decoded against the snowflake epoch: @froessell **3 Feb**, @designertom **26 Oct**, @igus_ai **23 Nov**, @Replit **29 Jul**, @AmirMushich **19 Aug**. **Zero results inside the window.** X contributes vocabulary — "the image model sets the visual direction, then an LLM turns it into code" — not items, for the seventh day running). Reddit (**all six subs blocked** — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion`, `FigmaDesign` each returned an HTML challenge body rather than JSON to one polite request with a browser UA, the expected datacenter-IP behaviour. The `web_search` fallback surfaced a live r/graphic_design thread on Figma's State of Design 2026 typography findings, but the underlying report dates to July — out of window on the artifact, so it was dropped. Reddit supplies reaction, not items — seventh consecutive day). HN (**`hnrss.org/newest` returned 502 Bad Gateway on all three queries again** — `AI design`, `generative design`, `typography` — so Algolia `search_by_date` was used with a hard `created_at_i > 1764979200` (6 Dec) filter across five queries; ~75 in-window stories read, and this week produced the single best anti-slop artifact of the quarter). GitHub (**REST `created:>2026-12-06` across `ai design`, `generative-art`, `design-tools`, `typography`, `figma`, `image-generation`; ~48 repos read. The `design-tools` and `typography` queries are now more than half counterfeit software — "Illustrator Rakalor Vector Design", "After Effects Bebamar Motion Design", "ExpressVPN Prime Free", "Wordle Solver Tool Free" — plus Chinese-language CoreGold virtual-card funnels bolted to Nano Banana 3 news; all discarded on sight). Google News (**six RSS queries filtered to 7–13 Dec: `AI design tool`, `brand identity design agency`, `new typeface released`, `AI art direction designer`, `typography type design 2026`, `design system AI Figma`**), plus publisher feeds read directly: **Awwwards SOTD** (five of this week's seven winners read in full), **Design Week** (20 items), **Creative Boom** (20 items), **It's Nice That** (12 items). Direct reads: Ramp's rebrand feature, the Daniel Reeve interview, both No Slop UI and its HN thread, the LLM UI Smells gist in full mid-section, Griflan Labs and five other Awwwards entry pages.

**Tooling note, stated plainly:** the job spec's aggregator path `/workspace/last30days-pro/last30days.py` **does not exist on this box**. `/home/hermes/.hermes/skills/last30days-pro/` contains only `SKILL.md` and `references/` — no script. It was replaced with the direct Algolia HN, GitHub REST and Google News calls above, which is what the aggregator wrapped. No coverage was lost, but the path in the spec needs fixing.

**Previously judged and deliberately not re-run:** Riotters × Aevion, Color Schemer Desktop Studio, Twistly's template study, OpenShanshui, Nothing Ear (note), 205TF × Matthieu Cortat — Clarenville, OpenType → Unicode Consortium, Motion Skills (12 Dec); FLORA Ivy, Sibling Rivalry × Heisman, Design Week's "a designer should know their tools", Sam Rose's design-system harness, Saint-Urbain × Casa Macha, SKINN × Aquafin, "What Makes Generated UI Good?", Creative Bloq's handwriting-font piece (11 Dec); Nano Banana 3, Google's "AI in the AI Era" identity, Design Week's trend-forecast essay, Manual × The Social Hub, Wedge × Ojalá, Slop Sans, text-to-collage, moodboard-first (10 Dec); Canva Cora, Canva Craft, JKR × New York Philharmonic, ABC Stefan, Wield (9 Dec); Art Direction Daily, Figma drift, Systomic, Creative Boom's 50 fonts, **Creative Boom's 2027 predictions round-up — re-encountered today and dropped as already judged on 8 Dec**, Atlassian's AI Interaction Guidelines, `3bdulrahmanOthman/design-director` (8 Dec).

**Screened and dropped:** **Figma State of Design 2026** (the r/graphic_design thread is live this week, the report is July — aging content resurfacing, not news); **Canva AI 2.0 / Cora** (8 Dec — judged 9 Dec, and the newsroom page still leads with a purple-to-blue gradient hero, which is its own review); **Monument** (10 Dec SOTD, 7.43 — a clean two-colour production-company site, `#F85E34` over `#760000`, but the craft is standard GSAP reels and it teaches nothing specific); **Adobe Max 2026 / Firefly Design** (8 Dec — see the Overall Assessment: the "prompt becomes adjustable sliders" direction in Photoshop's Generative Restyle is the genuinely important detail, but the artifact is a **paid advertorial** on It's Nice That, the Creative Agent is private beta until early 2027, and a conference recap is not a capability); **"Are trend forecasts making brands less distinctive?"** (Design Week, 10 Dec — judged 10 Dec); **New York Philharmonic** (9 Dec — judged 9 Dec); **Pollinate Labs × Lacto Calamine Vizible** (10–11 Dec — an Indian FMCG identity, competent packaging, no argument transferable to a screen); **Orlando Pride crest** (8 Dec — press release); **Schwartz gingerbread street** (9 Dec — advertising craft, lovely, no design system); **Jack Emery's GTA portfolio** (8 Dec — a playable portfolio city is a stunt that has been done every year since 2019); **`F2AX`** (51★, Figma → Android XML — developer tooling, not design craft); **`Figma-Code-Bridge`** (19★, one author, 7 days old, unproven); **`Abdullah-Zafarr/Design-Archive`** (6★ — a personal swipe file presented as a system); **`htmltofigma`** (2★, single commit); **`AnthropicMono-Regular-CJK-NF-Extension`** (15★ — a genuinely charming font merger, but a Nerd Font patch is not a design direction).

Candidates considered: **74** after stripping stale, sponsored, counterfeit and already-judged. Passed the bar: **8**.

## Executive Summary

| Find | Type | Verdict | One-line why |
|---|---|---|---|
| LLM UI Smells — the "unmotivated camera move" ruleset | Technique | ✅ Adopt it | The only anti-slop document this quarter that starts from a principle (no unmotivated move) instead of a colour ban, and it names the three reasons models produce the tells |
| Ramp — "Solar System" | Work | ✅ Adopt it | A fintech that locked three things (mark, Lausanne, solar yellow) and let everything else improvise — and put a mono on the job of "showing the system's work" |
| Daniel Reeve — the hand behind Middle-earth's lettering | Work | ✅ Adopt it | Twenty-five years of one person's pen: the standard against which every generated "handmade" texture should be rejected |
| No Slop UI | Tool | 👀 Watch it | Real numeric fallbacks and the best review rule of the week (compare the same task from the same start state) — but its own demos did not convince 120 HN commenters, and they were right |
| Ethiack | Work | 👀 Watch it | The closest published reference to a premium dark single-accent system — with the usability score admitting the art direction is winning arguments the interface should win |
| Fine Acts | Work | 👀 Watch it | A two-token palette and one letterspaced signature carrying a whole site — undercut by partner tiles literally named `Gemini_Generated_Image` |
| Griflan Labs | Work | 👀 Watch it | An agency portfolio rebuilt as a place — coordinates, a top-down 3D world, and a WebGPU gate that shuts most visitors out |
| App Craft Pro V3.0 | Tool | ❌ Skip it | Sells itself as the cure for AI ugliness while prescribing liquid glass, water-tension physics and a flying emerald bead — the disease in a lab coat |

---

### LLM UI Smells — the "unmotivated camera move" ruleset

**Link:** [gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) · created **6 December 2026**, last active **12 December 2026** · by **birep** · **1,641 stars, 157 forks**, public domain
**Type:** Technique

**What it is:** A single markdown file written to be pasted into a coding agent rather than read by a person: it names twenty-odd "smells" in AI-generated interfaces, gives each one a mechanism and a fix, and organizes the whole thing around a film-editing principle — the motivated move.

**What's good about it:** The opening analogy does the work that no amount of screen-critique usually does. *"The worst thing you can have in cinema is an unmotivated camera move… A dolly-zoom that doesn't convey vertigo is just a director showing off a trick."* The same sickness, it argues, has infected AI-generated software: parallax for the sake of parallax, glowing purple orbs, glassmorphism blur, gratuitous metadata eyebrows. From there it does something almost nobody in this genre does — it explains **why** before it prescribes. Three causes, each correct: *distributional convergence* (unconstrained, the model's visual choices collapse onto the statistical mean of every Tailwind and Dribbble page scraped from 2019 to 2024 — purple gradients, rounded cards, Inter, three-column feature grids); *the RLHF flamboyance trap* (fast human raters reward output that looks high-effort at a glance, so flashy beats restrained); and *context leakage* (the model bleeds the prompt into the UI — "100% Client-Side WebAssembly Processing" stamped on the header because someone asked for client-side processing). Each smell then follows the same three-part shape — *The Smell / Why it happens / The Fix* — and the fixes are almost all **deletions**. Remove the eyebrow. Delete the badge. Audit every string through the user's eyes. That structural bias toward subtraction is what separates this from the usual "10 rules for beautiful UI" list. It is also unusually specific about the tells Shareef's own surfaces carry: the tiny uppercase tracking-spaced monospace label above every card (`01 — FUNCTION, NOT FORM // ACTIVE | 37 UNITS`), the pulsing `ACTIVE` badge on a thing that is always active, the label that is secretly a database field (`[Save 3 contacts as known people]`).

**Pros:**

- Cause-first, rule-second — because it explains the mechanism, an agent can generalize past the listed items instead of pattern-matching a banned-word list.
- Every fix is a subtraction, which is the only kind of instruction that reliably counteracts a model's bias toward adding.
- It names the exact tells visible on hospital dashboards — fake telemetry, permanent status badges, "Real services, no mocks" copy — rather than abstract aesthetic complaints.
- Public domain, single file, paste-ready. It costs one afternoon to test and nothing to own.

**Cons:**

- It is **51,817 characters** — the extracted page is dense, repetitive, and the author says so himself: *"this is not meant to be read by humans, just thrown at misbehaving agents. Sorry for your eyeballs."* That length is a context-tax on every prompt that carries it, and models drop the middle of long instructions.
- The document is **entirely prohibition**. There is no positive direction — no palette, no type pairing, no gesture, no idea what the interface should *be*. An agent that obeys it perfectly produces beige: nothing unmotivated, and therefore nothing at all.
- Its tone is a liability in a professional setting. Sections read as a rant ("bullshit", "cargo-culting") and a design director cannot hand that to a client or paste it into a codebase whose commit history is reviewed.
- It solves the checklist layer and leaves the art-direction layer untouched. Following every rule here gets you to *unobjectionable*; it cannot get you to *premium*, which is the actual target.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Because it is the diagnosis the Urology Unified Platform needs and has never had in writing. The platform is premium dark with a single accent and Inter, which means it is already on the correct side of the colour argument — and therefore the exact place where the remaining slop lives is the *subtle* tells this document catalogues: the monospace eyebrow above every card in the admin views, the persistent `ACTIVE` badge on a session that is always active, the count that repeats the number printed directly beneath it, the implementation detail leaking into an empty state. Those are not colour problems and no palette tool will catch them. The second reason to adopt is that it gives a **shared vocabulary** for review: "that's an unmotivated move" is a sentence Shareef can say to a developer or an agent and be understood in one beat, in the same way "that's a widowed line" works in editorial. The third is where it lands in practice — do not paste 52k characters. Cut the three root causes and the eight smells that actually appear in this codebase into a 600-word `AGENTS.md` section, and pair every prohibition with one positive instruction drawn from the platform's own system ("status is a border colour on the row, never a pill"), because a rule that only forbids will be satisfied by removing everything.

---

### Ramp — "Solar System"

**Link:** [It's Nice That — "Ramp's brand evolution is more Blue Note than bank note"](https://www.itsnicethat.com/articles/ramp-rebrand-graphic-design-sponsored-content-101226) · published **10 December 2026** · in-house, led by creative director **Paul Jun** · [ramp.design](https://ramp.design/)
**Type:** Work

**What it is:** A four-week, entirely in-house evolution of the fintech Ramp's identity: three immovable elements locked down — the logo, **Lausanne by Weltkern** as the typeface, and **solar yellow** as the hero hue — with everything else (layout, texture, image, motion) left free to improvise within the system.

**What's good about it:** The distinction they drew is the one most brand systems get wrong, and they said it in a sentence: *consistent* vs **coherent**. *"We wanted to build a brand system that behaves like jazz… you can improvise and still sound like the same band."* A consistency rulebook produces sameness and dies the moment a new product ships; a coherence system with three locked constants can absorb a new product without a rebrand. Then the single best typographic decision of the week: **Plex Mono was added as the secondary face with a job, not a look.** *"Plex Mono shows up whenever the system is showing its work, like numbers, results or what an agent just did."* That is type as semantics — display type for the brand's voice, mono for machine output and evidence — and it is precisely the opposite of the slop pattern where a mono is sprinkled above every card as tactical decoration with no meaning attached. Third, an explicit refusal: *"We knew that with the growing presence of AI in many people's day to day lives, the need for sparkles and gradients to signify intelligence would quickly subside."* This is a fintech — the category most tempted by the purple-gradient intelligence glow — deciding in writing that the AI signifier is a dated costume. Fourth, two cheap process moves any small team can steal: they laid out the refresh **with the logo removed** to see what else still felt like them, and they work with the stated permission to *"fail early"* and share the experiments publicly. Fifth, solar yellow. Against a market of indigo fintech, one warm hue at full strength is the whole identity.

**Pros:**

- Semantic type system — a display face for voice and a mono that only appears when the system is reporting numbers, results or agent output — is directly transplantable and immediately legible.
- Locking three constants and freeing everything else is a governance model, not a moodboard; it answers "how do we keep this coherent when we ship six products."
- "Lay it out without the logo" is a zero-cost brand audit that exposes which parts of an identity are actually carrying it.
- The explicit rejection of sparkles-and-gradients as the signifier of intelligence is the correct read of where premium is heading, and it is quotable to a client.

**Cons:**

- **It is sponsored content.** Ramp bought the article on It's Nice That. Every quote is the team praising its own work, there is no independent craft assessment, no print or motion evaluation, and no criticism of any kind. Treat it as a case study supplied by the client, not as editorial judgment.
- "Behaves like jazz" is a metaphor that survives a keynote and constrains nothing. The substance is in the three locked constants and the mono's job; the jazz framing is decoration on top of them.
- Four weeks in-house means the system is genuinely unfinished — they say so: *"we're still working out how much a new product should inherit from Ramp and where it needs a character of its own."* The modularity is asserted, not yet stress-tested across Stack and Labs at scale.
- Solar yellow is the hardest hue in the system to hold. At full strength on a large field it is confident; one step off and it is caution tape, and there is no published guidance for the partner or co-brand case where it will be printed on uncoated stock.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Because the Plex Mono rule solves a problem Shareef's platform has right now and has never named. The Urology Unified Platform runs Inter for everything — headings, labels, body, and every number — which means the clinical data and the brand voice are set in the same voice, and the reader has no signal for which is which. Ramp's rule is the fix: keep Inter for the interface's voice, and give a mono one job — anything the *system* is reporting. Lab values, dates, MRNs, audit-log timestamps, "what the agent just did", the eval-tracker counts, the OR-sync deltas. Set those in a mono and three things happen at once: the numbers align in columns without manual kerning, the interface gains a second texture without gaining a second colour, and a reader can tell evidence from commentary at a glance. It is the same move Riotters made with its technical mono, arrived at from the brand side rather than the web side. The second adoptable idea is the three-constants framing for the residency programme: lock the mark, one typeface and one hue, and stop writing rules for everything else — because a nineteen-page brand guide that tries to specify all of it will be ignored by the people making the Sub-I decks, while three hard constants and one permission will actually hold. And the solar-yellow decision is a standing argument against the department's default blues: a single warm hue, used at full strength and nowhere else, reads as designed in a way that a tasteful slate-and-teal palette never will.

---

### Daniel Reeve — the hand behind Middle-earth's lettering

**Link:** [It's Nice That — "One pen to rule them all"](https://www.itsnicethat.com/features/daniel-reeve-lord-of-the-rings-calligrapher-cartographer-typography-graphic-design-illustration-spotlight-071226) · published **7 December 2026** · by **Olivia Hingley** · work: [danielreeve.co.nz](https://www.danielreeve.co.nz/)
**Type:** Work

**What it is:** A 25th-anniversary interview with the calligrapher and cartographer who made the scripts, maps, scrolls and prop documents for Peter Jackson's *The Lord of the Rings*, *The Hobbit* and *The Rings of Power* — hired in 1999 off a cold sample of Elvish script, from a day job as a bank programmer.

**What's good about it:** What Reeve built is not a typeface. It is a **system of hands**, each with its own ductus and its own reason to exist: Bilbo's hand in the Red Book, the formal Tengwar of the Ring inscription, the administrative cursive of a Riddermark document, the cartographic conventions of a map drawn at a specific moment in the Third Age. *"My brain just clicks into Bilbo mode and the muscle memory kicks in"* is the sentence to keep, because it describes a thing a model cannot have: one person's accumulated motor habit, deployed deliberately as a *character*. The second lesson is fidelity over invention. Tolkien had already invented the scripts; Reeve's craft was making ink behave like Tolkien's ink — the reproduction problem, not the creation problem — which is the same discipline a designer needs when extending an institution's existing marks rather than replacing them. The third is the **age logic**, the deepest form of internal consistency available to a designer: a map is a document with a date, and it must not show a road that did not exist when it was drawn. Nothing in a generative pipeline carries a date, a provenance, or a reason it looks the way it does; Reeve's work carries all three, visibly. And the origin story is the whole argument for craft in one image — at thirteen he took a knife to his brother's one-volume *Lord of the Rings*, cut it into three books and rebound each one in his own calligraphy, because the object was wrong and he could fix it.

**Pros:**

- Demonstrates that the highest-value texture is human variance with a *reason attached* — a specific pen, a specific century, a specific character's hand — which no model reproduces and no template approximates.
- The age logic (a document cannot reference what did not yet exist) is a consistency rule that applies directly to institutional materials: letterhead, plaque, programme, signage all carry a date and should look like they do.
- The archive is public at danielreeve.co.nz, so it functions as a studyable specimen book rather than an inspiration post.
- It is a working example of the correct brief structure for an identity: name the hand, define the age logic, keep a specimen set.

**Cons:**

- It is a nostalgia feature timed to an anniversary. There is no method for anyone who cannot draw — the article admires a skill and does not teach it, and "hire a calligrapher" is not a workflow.
- Nothing here can be delegated to an agent, which is exactly why teams chasing speed will read it, feel something, and change nothing.
- The budget is incomparable: twenty years of a film franchise's art department versus a hospital programme's marketing calendar. The lesson scales; the production does not.
- There is no critical voice. It is a tribute, not an assessment — nobody asks whether the Rings of Power lettering was as good as the trilogy's, or whether hand-lettering on screen has become its own period costume.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Adopt it as the **standard**, not the technique — the thing a generated asset has to beat before it ships. Shareef's problem is not a shortage of images; it is that every AI-made "handwritten" or "textured" element looks like the average of all handwriting, and the department's material is exactly the kind that gets that treatment: a Sub-I welcome card, a recruitment poster, a commencement programme. The move this article licenses is narrow and cheap: pick **one** surface per season and put one **hand** on it — an actual person's pen, a name in the credit, a date on the artifact — and leave everything else in the system's type. One hand-lettered element among nine typographic ones reads as patronage and craft; nine hand-lettered elements read as a filter. The second thing to take is the age logic, which is the answer to a question the residency programme has never asked: what year is this document from, and does it look like it? A 2026 welcome packet carrying an anachronistic flourish, or a map of the campus that shows a building completed last spring, is a small credibility failure that a reader feels without naming. The third is harder and worth saying: this is the strongest argument available against the "just generate a texture" shortcut, because the reason Reeve's maps convince is that someone who had read the book decided where the mountains went. A model has read the book too. It has not decided anything.

---

### No Slop UI

**Link:** [no-slop-ui.dev](https://no-slop-ui.dev/) · repo [github.com/LeoStehlik/no-slop-ui](https://github.com/LeoStehlik/no-slop-ui) · launched on HN **12 December 2026** (176 points, 120 comments) · by **Leo Stehlik** · v0.8.3, 132 stars, pushed **13 December 2026**
**Type:** Tool

**What it is:** A free agent skill for Claude Code, Codex, Cursor and OpenClaw that gives a coding agent a UI review checklist plus a set of **numeric fallbacks** — sidebar 240–260px, card radius 8–12px, shadow capped at `0 2px 8px rgba(0,0,0,0.08)`, a 4/8/12/16/24/32 spacing scale, 100–200ms transitions, no pills, no gradients, no glow — with an explicit instruction not to override the project's existing design system.

**What's good about it:** The fallbacks are numbers, and numbers are checkable. "Use nice spacing" is unenforceable; "4/8/12/16/24/32, consistent, no random gaps" is a test an agent can pass or fail. The second good decision is the **activation boundary**: the skill fires only when the deliverable is a visible interface, and it is explicitly subordinate to *"product requirements, accessibility, security, localization, data correctness, or the repository's existing design system"* — with an instruction to explain the tradeoff when they conflict. That precedence order is what most agent skills get wrong; they let a style rule override a requirement and then the agent confidently ships an unusable screen. Third, and best: the review procedure insists on **comparing the same task from the same starting state** — same records, same order, same filters, same scroll position, same viewport, same theme — and gives the reason, which is a genuinely professional insight: *"A release queue with the blocker already open cannot demonstrate how easily someone can find it."* Anyone who has reviewed a designer's "after" screenshot taken from a hand-picked state has watched that trick work. Fourth, the small operational rules are the ones that actually bite: *"Try removing a subtitle, wrapper or repeated count before rewriting it"*, *"Avoid middle dots and em dashes as separators in new UI copy"*, *"Keep prompt fragments, implementation instructions and review notes out of visible copy."* That last one is context leakage, caught at the file level.

**Pros:**

- Numeric fallbacks make compliance auditable, and they are conservative enough that a generated screen cannot drift far from the system.
- The precedence order — requirements and accessibility beat style — is the guardrail that makes it safe to leave running.
- The same-start-state review rule is the single best procedure in the file and transfers to human review immediately.
- Free, MIT-style, single command to install, and it reads an adjacent screen and the project's tokens before choosing a layout.

**Cons:**

- **The HN thread tore it apart, and the critiques were specific.** *"I'm looking at the before and after and not really seeing where the slop ends."* *"It still shows signs of slop. Why does it say '8 open releases' when right below there's the number 8 again?… Slop is not just the color purple. It's anything that's there on the UI for no reason."* The demo does not prove the thesis, and the most upvoted comments say so.
- The marketing page itself reads as AI-written, which is fatal positioning for a product whose only claim is taste. *"It's weird because the UI copy on this marketing page itself is about as heavily slopped as it gets. Makes the whole thing kinda hard to trust."* On a taste product, the sales page is the portfolio.
- Its defaults are a **floor for admin software**, not a route to art direction: system font, no mixed serif/sans, 8–12px radius, no gradients. Applied to a brand surface it produces the grey-white spreadsheet look it claims to fix, one radius value at a time.
- One author, three months old, 132 stars, no issues, no independent evaluation. The comparison page against Taste Skill is written by the vendor and the demo layouts were chosen by the vendor.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Because the **review half** is worth stealing today and the **generation half** is not. What Shareef needs for the Urology platform's admin surfaces — the call schedule, the resident roster, the eval tracker, the reimbursement tables — is precisely a checklist: are the columns aligned, is there a state for empty/loading/error, is the status a badge doing the work a border could do, is the count repeated twice in one header. Take the review checklist and the same-start-state rule and run them against one real screen this week; that is free value from a file that costs nothing. But do not adopt it as a design generator, and do not let its fallbacks near the brand surfaces. The Chapter Player is a polished light theme with a deliberate type and a deliberate palette; a skill whose typographic default is "system font or single sans-serif, no mixed serif/sans" would sand exactly the quality off it, politely, in the name of removing slop. Watch it for one reason above the others: the HN thread is a better artifact than the tool — 120 comments of working designers describing what slop actually is, from fake telemetry to the duplicate count — and that thread is worth reading before the skill is.

---

### Ethiack

**Link:** [Awwwards SOTD, 12 December 2026](https://www.awwwards.com/sites/ethiack) · studio [Bürocratik](https://www.awwwards.com/burocratik/) · live at [ethiack.com](https://ethiack.com/) · score **7.33** (design 7.41 / usability 6.95 / creativity 7.66)
**Type:** Work

**What it is:** A marketing site for an agentic AI pentesting platform — near-black ground `#112529`, a single neon green `#5EFF88`, display type pushed to wide letter-spacing, a boot-sequence ASCII canvas, and a `Console.log` sidebar that types itself out.

**What's good about it:** Two colours, and the accent is doing **signal work** rather than decoration — green appears where a finding is validated, a state is live, a risk is confirmed, which is the one legitimate use of a high-chroma accent in a dark interface. The typography is the real craft: the personality is carried almost entirely by tracking and case, not by effects, so the page has a voice that survives without a bespoke webfont budget. The narrative is a three-part product loop — **See / Test / Act** — and each section's structure mirrors what the product actually does rather than what a template says a feature section looks like; the attack-surface map is genuinely interactive, not a looping video of one. There is a real 404 page. The kinetic headline that moves attackers' speed against the agent's is a single idea executed once, instead of five effects stacked to prove the site is modern.

**Pros:**

- The closest published reference to a premium dark single-accent system — the exact register the Urology Unified Platform lives in, at 7.41 on design.
- Letter-spaced display type is a cheap authority move that does not need a licensed face, and it holds at small sizes where gradient text does not.
- The accent colour is semantically assigned (validated / live / confirmed), which is the discipline that keeps a one-accent system from becoming decorative.
- The See / Test / Act spine is a structural idea worth copying for any product with a loop.

**Cons:**

- The terminal / ASCII-boot / console aesthetic is the most available metaphor in security and the first one every security startup reaches for. It is well executed and it will date in eighteen months.
- **Usability (6.95) scored below design (7.41)** — usually a tell that the art direction is winning arguments the interface should be winning. For a hospital platform that ratio is a warning, not a model.
- Heavy shader and WebGL work means the mobile experience is a lesser site, and nothing in the award entry addresses weight, reduced-motion or a mid-range Android.
- The register is "adversary", not "clinician". Transplanting this mood to a urology programme would make patients feel surveilled.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Watch it as a **craft reference**, not a template. Three things transfer to the platform's dark UI. First, the accent discipline: one green, assigned to state, never to emphasis — which is exactly the rule the platform needs written down, because "single accent" degenerates into "accent everywhere" the moment a chart series needs a fifth colour. Second, the tracking move: a display face pushed to wide letter-spacing at large sizes buys a lot of authority for zero licensing cost, and it is the cheapest way to make a residency recruitment page feel art-directed rather than templated. Third, the See / Test / Act structure is a good spine for the platform's marketing surface and for the Sub-I materials, because it gives a reader a loop to walk instead of a feature list to skim. What must not transfer is the terminal mood. It is honest for a pentest company and wrong for a clinical one — the same lesson the Nothing Ear item raised last week from the hardware side. Take the palette logic and the type discipline; leave the ASCII where it belongs.

---

### Fine Acts

**Link:** [Awwwards SOTD, 13 December 2026](https://www.awwwards.com/sites/fine-acts) · studio [HOLOGRAPHIK](https://www.awwwards.com/HOLOGRAPHIK/) · live at [fineacts.co](https://fineacts.co/) · score **7.33** (design 7.44 / usability 7.23)
**Type:** Work

**What it is:** A rebrand and site for a global creative studio for social impact — a two-colour palette held to `#FFFF50` yellow and `#00BB88` green, a colour-changing hero, wide letterspaced navigation (`W o r k`), and a "category combination wheel" that filters work by pairing an art form with an issue.

**What's good about it:** The palette is a discipline, not a preference. Two tokens is an aggressive constraint for an organisation whose work spans campaigns, residencies, collections and reports — and the site holds it, which means every photograph and every illustration is doing the colour work that a bigger palette would have done for free. The letterspaced nav is the second good decision: it is one typographic gesture, applied consistently, that gives the studio a recognisable signature at almost no cost, and it survives at 11px where a display face would not. The **combination wheel** is the only interaction on the site that is genuinely motivated — it maps the studio's actual proposition (art form × social issue) onto a control, so using it teaches you what they do. And the editorial surface is treated as real: the journal is dated, illustrated and written, not a news feed; the annual report is a designed object with its own argument (*"play is a form of resistance"*).

**Pros:**

- A working proof that two tokens can carry an entire multi-disciplinary site — directly useful for the residency marketing palette, where the current temptation is to add a colour per programme.
- The letterspaced nav is a low-cost, high-recognition brand device that does not depend on a bespoke typeface.
- The wheel is the rare filter that encodes the business model rather than the CMS taxonomy.
- Design 7.44 against a 7.33 overall is a mid SOTD that earned its design score rather than its novelty score.

**Cons:**

- **The palette's own metadata contradicts the copy.** Awwwards lists two colours; the award description promises "a shifting yellow, blue and pink palette." Either the site changed after submission or the description is selling something the build does not do — and a design director wants to know which before citing it.
- **Several partner and testimonial images ship as files literally named `Gemini_Generated_Image_p0cq9bp0cq-1.webp`, `…itv70oitv70oitv7`, `…pqh2cfpqh2cfpqh2`.** Whether these are stock downloads or unedited generative assets, they sit on the one site whose entire claim is human creativity — and nobody renamed the files before launch. It is the smallest possible detail and the most damaging one.
- Page weight is heavy: rows of full-width 1280px WebP images with no responsive variant visible, on a site whose audience is a global non-profit network on variable connections.
- The craft is competent rather than decisive. Nothing here would be mistaken for Pentagram, and the "yellow + green" pairing is close enough to highlighter-and-mint that it needs the photography to rescue it.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Watch it, and take one specific thing: the two-token discipline, applied to the residency programme's marketing. Right now the programme's visual output accumulates a colour per initiative — one for recruitment, one for the Sub-I, one for Grand Rounds, one for the alumni appeal — and the result reads as four programmes rather than one institution. Fine Acts proves that two colours plus photography will hold a much wider range of work than anyone expects, and that the constraint is what makes it look designed. The letterspaced nav is also worth adopting outright for the Chapter Player's top bar, where a single tracked wordmark-scale gesture would do more than another icon. What keeps this at Watch rather than Adopt is the credibility gap: a site arguing for human authorship that ships `Gemini_Generated_Image` filenames in production is a cautionary tale about the last mile, and the gap between the press description and the actual palette suggests the case study is being written by marketing rather than by the people who built it. Useful as a palette argument; not yet useful as a standard.

---

### Griflan Labs

**Link:** [Awwwards SOTD, 9 December 2026](https://www.awwwards.com/sites/griflan-labs) · studio [Griflan](https://griflan.com/), Philadelphia · WebGL collaboration **Jesper Landberg** · live at [labs.griflan.com](https://labs.griflan.com/) · score **7.47** (design 7.39 / usability 7.38 / **creativity 7.80** / content 7.38)
**Type:** Work

**What it is:** A separate microsite from a Philadelphia branding and digital studio that throws out the portfolio grid and builds a **bird's-eye view** of the work instead — a WebGPU-rendered top-down world of the studio's brands, digital products and motion pieces, entered from a coordinate readout rather than a hero.

**What's good about it:** The **sub-scores are the story and almost nobody reads them.** Griflan's creativity mark (7.80) is the highest single sub-score of any site this week, and it is higher than its design (7.39) and content (7.38) marks — the inverse of the usual agency-portfolio profile, where design is polished and creativity is conservative. Something here is structurally different rather than merely well-executed, and the difference is that the site is a **place** rather than a grid. The coordinate readout (`39.952583-75.165222` — Philadelphia) does a specific job: it locates the studio and reframes the portfolio as geography, so the work has to be travelled through rather than scrolled past. The two-colour system — `#FF3932` red on `#191718` near-black — is a hard pairing that survives the 3D because the accent has only one role, and the studio's decision to run a *second domain* for the experimental version (`labs.griflan.com` vs `griflan.com`) is the piece of governance most agencies get wrong: the gamble is quarantined, the main site stays usable, and the lab can be weird without risking the pitch. The client-news ticker (funding rounds, acquisitions) is a smart substitution for the usual logo wall — it shows outcomes rather than badges — and the contact form **qualifies budget** in four bands before anyone gets a call.

**Pros:**

- Creativity scoring above design is the profile of a studio taking a real risk rather than polishing a known form — rare on Awwwards and worth studying for that reason alone.
- The coordinates-plus-map device gives a portfolio a spatial logic, so a visitor remembers where a project was as well as what it looked like.
- Running the experiment on a subdomain is a genuinely transferable governance move: creative risk with a blast radius of zero.
- The budget bands and the client-news ticker both do sales work that a "selected work" grid does not.

**Cons:**

- **It requires WebGPU and says so at the door:** *"This site needs WebGPU. Open it in an up-to-date Chrome, Edge or Safari."* On a hospital-issued laptop, an older iPad, or any Firefox without the flag, there is no site — just that sentence and a link away. A portfolio that excludes a large share of its visitors is a demonstration of capability addressed to other developers.
- I could not see the 3D itself in a text extraction, and that is the honest limit of this review: everything above about the spatial metaphor is read off the structure, the copy and the jury scores, not off the render. Treat the craft judgment as partial.
- Red-on-near-black with a terminal ticker is a known agency register — it reads as "technical studio" the way Helvetica-on-white read as "modernist", and it is now common enough to be a costume.
- The creativity-over-usability profile (7.38) is the same tension Ethiack shows: the idea is winning arguments the interface should win. For a studio selling UX services, that is an awkward scorecard.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Watch it for two structural ideas and one warning. The structural ideas are worth taking seriously for Shareef's premium client-style websites. First, **quarantine the experiment on a subdomain**: if the residency programme wants a page that is a map, a film, or a scroll-driven narrative, build it at `labs.` or `/experimental` and keep the working site working — the Griflan arrangement means the ambitious thing never has to justify itself to a scheduling committee. Second, **give the work a place**: a coordinate, a floor, a room. The platform already knows this instinctively — the OR schedule and the call schedule are spatial documents — and a recruitment page organised around "where you will actually be" would be more distinctive than another carousel of smiling residents. The warning is the WebGPU gate. It is the clearest recent example of a technology decision silently becoming an audience decision, and it is the exact trap the Chapter Player must avoid: a polished light theme that only renders on current Chrome is not polished, it is conditional. Whatever the lab experiment is, it gets a static or reduced-motion fallback before it ships.

---

### App Craft Pro V3.0

**Link:** [github.com/GitUser-Ov/app-craft-pro](https://github.com/GitUser-Ov/app-craft-pro) · created **9 December 2026** · **48 stars** · 7.6 MB · MIT · demo at [gituser-ov.github.io/app-craft-pro](https://gituser-ov.github.io/app-craft-pro/)
**Type:** Tool (agent skill)

**What it is:** A Chinese-language agent skill for mobile and desktop app UI that prescribes what it calls "spatial liquid optics" — refractive glass, water-surface-tension physics, a `0.20s` "zero-ghosting" in-place zoom, cross-screen droplet flight — alongside "de-AI-flavour human rules", shipped as single-file HTML demos at iPhone 16 Pro and Windows 11 dimensions.

**What's good about it:** The diagnosis, buried under the vocabulary, is correct and unusually specific. It opens by naming the real failure of AI app UI — *"功能明明都有了，但一打开全是「灰白表格廉价感」、按钮瞬跳、弹窗硬切"*: every function present, and the whole thing reads as grey-white spreadsheet cheapness; buttons teleport; modals hard-cut. That is a better description of the problem than most English-language anti-slop writing manages, and it identifies **transition physics** as the missing craft rather than colour, which is the right target. Two of its rules are genuinely good: replace the spinner with a one-second prism splash so the wait has a shape, and delete the thousand-particle sphere that exists to prove the renderer works. It also ships an 18-item self-audit and single-file demos, which is more engineering honesty than most skill repos bother with.

**Pros:**

- Names the correct root cause — motion and state transitions, not palette — and names it concretely.
- The "cut the particle sphere, give the wait a shape" rules match the best anti-slop thinking available anywhere.
- Ships inspectable demos rather than screenshots, so the claim can be tested in a browser.

**Cons:**

- **The cure is the disease.** "Spatial liquid optics", refraction, water-surface tension, a flying emerald bead crossing the screen — this is the fake-3D chrome and liquid-blob register this brief has been flagging as slop for a month, repackaged in a lab coat and sold as its opposite.
- The vocabulary is a marketing stack, not a design system: "0.20s zero-ghosting in-place zoom" is a parameter with a brand name, and naming a duration does not make it a principle.
- **Provenance is thin.** 48 stars inside one day, zero issues, a 30-minute commit window (16:01 to 16:36), 7.6 MB of preview PNGs and no history. That pattern is a launch, not a body of work.
- It confuses "human feel" with "physical simulation". A droplet that obeys surface tension is not more human than a clean cut — it is more *simulated*, which is the exact quality that makes AI-assisted work feel uncanny.

**Should we...**

- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** Because adopting it would move Shareef backwards while feeling like progress, and that is the most expensive kind of wrong. The Urology platform's premium register comes from restraint — a dark ground, one accent, Inter, SVG icons, and now (per Ramp above) a mono with a job. Layering refractive glass, tension physics and a travelling green bead over that system would not add craft; it would add *texture*, which is the thing untrained eyes mistake for craft and trained eyes read as noise. The one idea worth salvaging is free and does not require the repo: kill the spinner, give every wait a shape with a defined duration and an easing curve, and delete any element whose only purpose is to demonstrate that the renderer works. That is a two-hour change to the platform's loading states, written in the house style, with no dependency on a nine-day-old repo. Log this one as a specimen for the slop radar rather than a tool: it is a clean example of how the "anti-AI-look" market is now selling the AI look with different adjectives.

---

## Slop Radar

- **"Liquid glass" re-entering through the anti-slop door.** Skills that promise to remove the AI look while prescribing refraction, droplets and fake surface tension. Physical simulation is not craftsmanship; it is the same uncanny valley with a physics engine.
- **Negative-only rule sets.** Anti-slop checklists made entirely of prohibitions produce beige — nothing unmotivated, and therefore nothing at all. Every "don't" needs a paired "do" drawn from an actual system, or the output regresses to grey.
- **Mono-as-decoration vs mono-as-semantics.** The tracking-spaced monospace eyebrow stamped above every card is tactical furniture. The same typeface becomes craft the moment it has a job — Ramp's rule, "Plex Mono shows up whenever the system is showing its work."
- **Vendor-sponsored craft narrative.** This week's loudest "reject the AI look" argument — Ramp's no-sparkles line — arrived as a **paid advertorial** on It's Nice That, with every quote supplied by the team praising itself. The thesis is right; the source is bought, and the receipts are missing.

## Overall Assessment

Two things happened this week that look unrelated and are not. The industry's most-shared anti-slop document stopped talking about colour entirely and started talking about **motivation** — a dolly-zoom that does not convey vertigo is showing off, and so is a parallax scroll that does not orient anyone — while the week's most interesting brand system put a monospace on the job of reporting *what the machine just did*. Read together, they describe where AI-assisted design craft is actually heading: away from the palette argument (purple is over; everyone knows) and toward **semantics** — does this element have a job, does this typeface have a role, does this texture carry a date and a reason. That is a much harder standard than "no gradients," and it is the standard that separates a design director from a prompt. Meanwhile the market is already arbitraging the new vocabulary: App Craft Pro sells "human feel" as refractive glass, and No Slop UI's own marketing page got read as slop by 120 designers within a day. The vocabulary is being captured faster than the craft is being learned. The single highest-leverage move for Shareef this week is narrow and unglamorous: **rewrite the platform's agent instructions as three positive rules and three deletions, and give the mono a job.** Positively — one accent assigned only to state, one typeface for voice, one mono for anything the system reports. Deletions — no monospace eyebrow above a card, no persistent status badge, no count that repeats the number beneath it. Six lines, written into `AGENTS.md`, tested against one real screen (the eval tracker is the right one: it has numbers, states, owners and a table). That single change does more for perceived quality than any tool released this week, because it converts taste from something Shareef has to re-explain into something the machine has to obey.
