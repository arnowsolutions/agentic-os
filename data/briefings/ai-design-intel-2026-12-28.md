# AI Design Intel — December 28, 2026

Sources scanned: X (reachable but the index is stale-by-default: three phrasings — "AI design" tool, design-director/typography craft, anti-slop UI — and every status ID snowflake-decoded rather than trusted; all but two landed between February and August 2026. The two in-window posts were @simplifyinAI **26 Dec** ("These 10 GitHub repos will kill AI slop…" — a listicle, see Slop Radar) and @idoshamun **24 Dec** ("Your Opus 5.5 anti-slop setup is killing Opus 5.6" — daily.dev, follow-up to the Slop Bench judged 17 Dec). Neither is judged as an item), Reddit (JSON API blocked on all six subs — graphic_design, web_design, UI_Design, midjourney, StableDiffusion, FigmaDesign each returned an HTML challenge page to one polite request; web_search fallback for r/graphic_design surfaced only Nov–Dec job-market and "will AI replace us" threads, nothing in-window), HN (Algolia `search_by_date` with a hard 8-day `created_at_i` cut across 20 queries; `last30days.py` is still absent from /workspace/last30days-pro/, so HN was pulled by hand — the design crop was thin and the two best finds came from it), GitHub (search API, `created:>2026-12-21` on "ai design" plus topics ai-design, design-tools, typography, figma, image-generation, design-system, graphic-design, generative-art, ui-design, motion-design — the `figma` and `typography` topics are still polluted with counterfeit installers, "Figma-crack-2026" 21★, "photoshop-2027-free-download-windows" 12★, discarded on sight), Google News RSS (seven queries, `when:5d`). Candidates considered: 34. Passed the bar: 6.

**Seen, screened, and not re-judged — previously covered:** Astryx (Meta, Nov), Open UI / 21ar/open-ui (24 Dec, Skip), design-dna (25 Dec), Stylus (24–25 Dec), BASS (24 Dec), Anti Web Slop editor (25 Dec), Good Rag (19 Dec), Adobe's generative-AI off switch (17 Dec — Creative Bloq's 26 Dec "Adobe finally got it right" op-ed is about that same checkbox and adds only that Illustrator/InDesign get it in January), Lovart (Oct 22, Nov 17, Dec 20), The Colophon (5 Dec), Jev 1.16 (22 Nov), Community Sans, Bloom, Hyvector, Origami Studio, the UCF in-car legibility study.

**Seen and dropped this run, with reasons:** *Decoy Font* (TV News Check, 28 Dec) — the typeface is from July 2026 (Dezeen, 31 Jul), a re-surface, not news; *"When UI Design Cared"* (João Faraco, on HN 28 Dec) — a good essay on Kent Sullivan's 1996 Windows 95 case study, but its own image paths date it to February 2026; *Ohm* (ohm.crnicholson.com, on HN 28 Dec) — a font that draws a resistor from the value you type; fourth novelty OpenType release in eight days, see Slop Radar; *"Beautiful logos, forgettable brands"* (DhanamOnline, 28 Dec) — an opinion column whose argument is in its title; *"AI-aided mosaic design for Napa hotel project sparks debate"* (Press Democrat, 26 Dec) and *"As AI takes over Nepal's signboards"* (Kathmandu Post, 26 Dec) — the third and fourth instalments of the market-stall-poster story judged on 23 Dec; *FT, "Small businesses fuel rise in AI slop on the high street"* (25 Dec) — paywalled headline, same thread, one line in Slop Radar; *Lovart, "AI design agent"* (TechCrunch, 25 Dec) — runs under `techcrunch.com/sponsor/`, see Slop Radar; *Noto for all languages* (Designmodo, 25 Dec) and *Shellvetica / Frutiger Aero* novelty fonts — round-up churn; *Autodesk's 7 predictions for 2027* (Creative Bloq, 28 Dec) — vendor forecast, no craft; *retro-ui-design-system* (87★, pixel-art CRT components), *prompt-gallery* (280★, 27,035 prompts), *Apollo* (nkzw-tech/design, 28★, another component kit), *uiloom* (1★, AGPL, alpha), *pintaste* (16★, created 6 Dec, outside window), *unslop-figma-ru*, *silk-web*, *poster-ads*, *mascot-design-skills*, *ai-design-direction-skill*, *web-to-layers* — of the roughly fifteen "design skill" repos created this week, UnMold was the only one with a method, an evaluation and a licence worth reading.

## Executive Summary
| Find | Type | Verdict | One-line why |
| --- | --- | --- | --- |
| UnMold | Tool / Workflow (agent skill) | 👀 Watch it | Splits a reference into at most 7 KEEP rules and a cumulative KILL ledger of banned layouts, so piece 2 and 3 share the taste without reusing the shell |
| Tokamak — "A proposal for a new KDE design system" | Idea / Technique (complete system spec) | ✅ Adopt it | Four named surface materials plus motion written as numbers (99% distance, 60%/40% arcs, 72px, 25% threshold, 90ms reflow) — the only full, two-scheme spec this brief has seen |
| "The Freedom Font" — AnNahar Syrian edition (IMPACT BBDO) | Work (type · print · campaign) | 👀 Watch it | Headlines set in an Arabic face traced from journalists' writings on Sednaya's walls, printed on paper recycled from the old regime's portraits |
| Figma: "the AI era is a collaboration game" | Idea (industry reporting) | 👀 Watch it | Figma's own numbers: 47% of developers say AI tools ignored the existing design context, 62% needed six to ten more rounds — "fast, fast, fast, and then slow" |
| Declar | Tool (design-system inventory) | 👀 Watch it | Finds the same grey typed five different ways in your code, drafts the fix, and makes you click Apply before a file changes |
| Skeuomorphic Deck Design | Technique (tutorial) | ❌ Skip it | A lovely Decker tutorial — mirrored page templates, preflight before a page flip, randomised foley — in a pixel-art register that fits none of our surfaces |

---

### UnMold

**Link:** https://github.com/Aaaaq-as/UnMold — created **25 December 2026** (pushed the same day), **67★**, MIT, v0.2.1, English + 简体中文
**Type:** Tool / Workflow — an agent skill for series design

**What it is:** A zero-dependency Agent Skill (a folder you copy into Claude Code, Codex, Cursor, Antigravity or similar) that attacks the second-order AI design failure: give a model a reference you love and it clones the layout and swaps the words; ask for piece 3 in a series and it dodges piece 1 only to recycle piece 2's shell. UnMold splits a reference into **KEEP** — observable taste grammar, capped at **seven checkable rules** — and a **per-piece cumulative KILL ledger** (banned topology, spatial frame, signature props, copy cadence for every earlier piece), then enforces a **4-Axis Mold Collision Gate** before HTML/CSS is written. On top of that sit what it calls "universal delivery checks", deliberately separate from taste: domain-case and data honesty (no `mM → MM`), no fabricated timestamps, no unlabelled synthetic curves, and viewport-locked render verification at 1440×900 and 1366×768 via CDP captures. It works on web pages, slide decks, posters, social cards and motion storyboards, and it saves nothing to disk unless you authorise it.

**What's good about it:** The diagnosis is exact and it is the one thing no other skill in this genre names. "Anti-slop" skills ban clichés (no purple gradients) and "taste" skills extract tokens and reproduce the reference — both leave the layout skeleton untouched, which is why a third social card in a series still reads as a reskin of the first. A KEEP list of seven rules is the right size because it is the size at which a rule can be checked rather than admired, and the cumulative ledger is the right structure for *series* work rather than single pieces. The two published experiments are small but they are honest experiments, with the arms, the verdicts and the failure modes written out: a naive "keep the aesthetic" prompt scored 4.5 on taste and 0.0 on anti-mold (all four signature props cloned, a blockquote faked from a sensor bug); in round two the short anti-clone prompt slid back into piece 1's centred container and dark footer and leaked three micro-patterns — a 6×6px tick, a 2px swatch, inline table bars — and shipped three rendering defects. The README also volunteers its own limitation, that the winning arm ran a full workflow including a pre-delivery render check while the comparison arm did not, so the +1.85 margin is not a prompt-only delta. That is the kind of self-reporting you almost never get from a skill repo.

**Pros:**
- Structural, not cosmetic: the failure it targets is layout topology and micro-pattern recycling across a series — precisely what makes a residency social grid or a three-part Sub-I pack look like one template re-poured.
- Separates taste judgment from delivery truth: the 4-Axis gate catches the clone; the data-honesty and viewport-locked checks catch the class of defects (wrong unit casing, invented timestamps, text clipped at 1366) that actually embarrasses you in front of faculty.
- Costs nothing to trial: no runtime, no services, MIT, one folder, and notes are only written when you explicitly ask — no stray files in the repo.
- Evaluation is published with the failure cases intact, not a highlight reel.

**Cons:**
- Three days old, one author, 67★, and the two experiments were run and judged by the same hand on one model family with a self-defined 0–5 / 0–4 rubric — no independent replication exists.
- The render gate assumes a headless browser and CDP capture you have to wire yourself; "Verified Render" is a claim in the rubric, not a script that runs out of the box.
- Seven KEEP rules and a growing KILL ledger can tip into incoherence: a series where every layout is banned becomes a series of unrelated pages, and nothing in the skill tests for that drift.
- The worked examples are teal-science-poster microfictions ("a cryogenic audit ledger page"); there is no typographic or clinical-UI test, so we would be its first test in our register.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Every design surface Shareef owns is a series: the residency's social calendar, a Sub-I welcome pack of four or five pieces, the platform's settings screens. That is exactly where AI-assisted design fails in a way single-shot tools don't, and exactly where our last several weeks of briefs have circled — the market-stall poster, the reskinned template, "AI gives you the average of what everybody wants". UnMold is the first thing this scan has found that treats series coherence as the problem statement rather than taste as a vibe. The transferable device is the split itself: write down at most seven things that must be true of *this* family of pieces, keep a running list of the devices already spent, and check the draft against every earlier piece individually instead of against the reference only. The reason it stays a Watch and not an Adopt is that it is a three-day-old self-graded skill with no test in a clinical or typographic register — and the first honest test costs an hour: run it on three Sub-I cards, read the four-axis report, and see whether the third card looks like the same designer or a different one. If it holds, this becomes the standing procedure for every series that leaves the shop.

---

### Tokamak — "A proposal for a new KDE design system"

**Link:** https://thelibre.news/a-proposal-for-a-new-kde-styling-system/ — Niccolò Venerandi, **24 December 2026**; 380 points on HN (25 Dec). Full spec: https://nicco.love/tokamak/design/ · mockups: 47 application windows and 29 Plasma screens, light and dark
**Type:** Idea / Technique — a complete visual system specification, published in the open

**What it is:** A long, unusually concrete specification for a whole desktop style — four **materials** (Pastel, Frost, Glaze, Veil), a motion language, an iconography system and the implementation work to make it real. Pastel is the fully opaque surface for persistent, non-interactive elements (window backgrounds, sidebars), given "a slight tint from the wallpaper's accent colour" so windows stay tied to the desktop without letting it show through; inside Pastel sit **wells**, one step deeper, with a hairline border and a soft inner shadow (`box-shadow: inset 0 1px 2px #00000030, 0 14px 36px var(--drop)`). Frost is the transient layer — popups, menus, tooltips, dialogs, notifications, the panel, header and status bars — built as a stack: a strong blur of what is behind, a boost to saturation, brightness and contrast so text holds over dark and light, then a 90% opaque tint. Glaze is for anything you click or touch: buttons, list items, tabs, toggles, lit from the pointer by a radial gradient that starts 88px around it with a `border-image-proximity: 60px 55%` so *neighbouring* buttons light a little too, with distinct hover/active/focus states and different colours for togglable controls. Veil blurs and desaturates the surroundings of the active window, an effect strongest next to the element it highlights and fading out to 200px.

**What's good about it:** Two things. First, the materials are named by *job* rather than by colour — persistent, transient, interactive, focused — which is the difference between a system and a palette; the well rule (a step deeper, hairline border, soft inner shadow) is a single reusable idea that makes cards, fields, sliders and spin boxes read as one family without drawing a box around everything. Second, the motion section is written the way a design director writes notes and almost nobody publishes: **springs are critically damped so they never overshoot or bounce**; a spring's duration depends on how far the element travels, not what kind of element it is, measured to 99% of the distance; if the target changes mid-flight the spring continues from its current position and speed; moves along two axes use an arc where one axis leads and takes 60% of the duration, and on the way back the leading axis swaps so the path reverses; a surface grows out of its origin, covering half the shape difference by squeezing content and half by cropping it on the away side; a view change travels **72 pixels**, the old view fading out over the first two thirds, the new fading in over the last two; a departing list item fades and shrinks to **94%** and the rest close the gap **90 milliseconds later**; a gesture-thrown spring completes if it is past **25%** of the way. Icons get the same treatment: symbolic icons drawn with 1px lines at every size on the pixel grid, object in the text colour at 10%, action in the accent colour, states at 25%; colourful icons in exactly four steps with at most three flat layers, light from above, a 1px highlight and shadow. And he did the unglamorous part — rewrote Union to take inset-shadow lists and pointer-centred gradients, added per-window blur and saturation to KWin so Frost is possible at all, patched Qt so menus open as separate windows on Wayland, and made Dolphin and Konsole ask the style for spacing and colours.

**Pros:**
- A complete, two-scheme (light and dark) system where every rule is stated as something a reviewer could check — surface roles, spring behaviour, arc ratios, pixel numbers, percentage fills.
- The surface vocabulary is portable and immediate: four roles with a stated rule each beats forty shades of grey with no rationale, and it scales down to a single app.
- It publishes both the spec and the 76 mockups, and it is honest about status: personal proposal, nothing submitted to KDE, "not every application matches its mockup yet".
- The implementation notes double as a sanity check on the spec — the macOS/web equivalents (CSS `backdrop-filter`, `box-shadow` lists, `transition`) are named, so the idea is not locked to Qt.

**Cons:**
- It is one person's proposal for KDE, explicitly not a KDE decision, and its code path needs patched Qt, Union and KWin — unusable as software for anyone outside that stack.
- The register is KDE's: wallpaper-accent tinting, Oxygen- and Breeze-derived icon lineages, panel and OSD surfaces that have no counterpart in a clinical web UI. Taking the look would be costume; only the rules travel.
- The article is long and the numbers live in prose and video clips, not in a published tokens file — adopting it means writing our own table, which is the actual work.
- Nothing here has been user-tested; the spring and arc rules are argued from craft, not measured against task performance, and 380 points of HN enthusiasm is not evidence.

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Shareef's stack is already two schemes with one accent — the Unified Platform's premium dark UI, the Chapter Player's light theme — and the recurring weakness in both is that surface hierarchy is argued shade by shade, screen by screen, and motion is specified as a word ("smooth", "snappy") rather than a behaviour. Tokamak is the first document in this scan that supplies both at once: name the four jobs a surface can do, give each a rule (opaque and tinted for persistent; blurred, boosted and 90% tinted for transient; pointer-lit for interactive; blur-and-desaturate for focus), then write motion as numbers a developer cannot misread — never overshoot, duration by distance, 72px for a view change, 25% to complete a flick, 90ms before the row closes up. None of that requires KDE, Qt or a wallpaper; it is a page of specification we can adapt to the platform's existing Inter-and-single-accent discipline and to the Chapter Player's light scheme, and it costs an afternoon. The line to hold is that this is a *standard to be transcribed*, not a skin to copy — the moment it becomes "make the platform look like Plasma", we have traded one template for another. Adopt the document, not the desktop.

---

### "The Freedom Font" — AnNahar Syrian edition (IMPACT BBDO)

**Link:** https://campaignme.com/impact-bbdo-annahar-journalists-prison-writings-typeface/ — Campaign Middle East, **28 December 2026**; campaign film: https://www.youtube.com/watch?v=xVEETQsuauE
**Type:** Work — typeface, print and campaign as one object

**What it is:** After years of being banned in Syria, the Lebanese newspaper AnNahar has launched a Syrian edition whose headlines are set in **"The Freedom Font"**, an Arabic typeface developed by tracing the words persecuted journalists left on the walls of Sednaya prison; the project is called "The New Face of Free Expression", made with IMPACT BBDO. The launch edition is printed on paper the paper recycled from the former regime's own materials — portraits, propaganda posters, newspapers, speeches, articles — so that "materials once used to project state power can become a surface for the voices that power sought to suppress" (Ali Rez, CCO, IMPACT BBDO). It came off the press on the anniversary of the assassination of Gebran Tueni, the editor-in-chief's father and a vocal opponent of Syrian dominance in Lebanon; his daughter Nayla Tueni now runs the paper.

**What's good about it:** As an argument about what a typeface is for, this is about as far from a font dropdown as it gets: the letterforms are not chosen, they are *found and measured* — the same discipline as the VARIUS f-hole derivation judged on 23 December, applied to something with a source that cannot be aestheticised away. The three carriers agree with each other: the paper's provenance, the typeface's origin and the edition's content all say the same sentence before the first article is read, which is the definition of an identity that works at the level of the object rather than the logo. It is also a campaign that does not need a hero image, a 3D render or a gradient — the artefact is a newspaper you could hold, and the design decisions (trace the walls; recycle the propaganda; publish on the anniversary) are each checkable against the brief.

**Pros:**
- Type derived from an artefact with provenance, in a non-Latin script — craft that survives the "is this a font or a gimmick" question because the source is the point.
- The material argument is real, not decorative: printing the launch edition on recycled regime material turns the substrate into editorial content.
- Design-history and political-historical awareness that is specific (Sednaya, the ban, the Tueni assassination) rather than mood-board "heritage".
- A rare instance of typography carrying an entire campaign's idea, which makes it a citable precedent rather than a nice picture.

**Cons:**
- It is a trade write-up: no character set, no specimen, no indication of whether the face holds up at headline sizes, in bold, or in a page — the drawing quality is unverifiable from the page.
- "Developed by tracing those writings" is the agency's description; nothing published shows the tracings, the uptake of the letterforms, or who drew the font.
- The register is memorial-Arabic-display; nothing here transfers to the platform UI, the Chapter Player, Sub-I forms or a client website except as principle.
- It sits inside the awards-campaign genre, where a moving source can do the persuading; the honest question — would this newspaper look good if the story attached were ordinary? — is unanswered.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The design-director note is not "what a moving campaign" but "look at where the letterforms came from". Shareef's residency work gets its authority from being derived from something real — a photograph of the actual programme, a real name set properly, an actual font rather than a styled default — and this is the extreme case of that principle: the source is not decoration, it is the argument. What is usable now is the pattern of *one derived artefact*: pick the thing that genuinely exists (the walls, the Stradivari f-hole, the tramway sign) and let it generate the letterforms or the rule, then refuse arbitrary edits to it. What is not usable is the register and the subject: a memorial typeface derived from a torture prison is not a transferable template, and any attempt to borrow the gesture for a marketing piece would be obscene. Keep it as the reference to show a colleague when they ask why the type matters, and as a reminder that print — paper choice, an edition, an anniversary — can carry an idea no deck can.

---

### Figma: "the AI era is a collaboration game" (Chosunbiz interview)

**Link:** https://biz.chosun.com/en/en-it/2026/12/27/43W3VN3TFBGPRDMNYYR7MBPORQ/ — Chosunbiz (English edition), **27 December 2026**, interview with Renee Lo, VP and head of APAC sales, Figma
**Type:** Idea — industry reporting with numbers

**What it is:** Figma's pitch for its next chapter, in its own words: "full-stack creation" — connecting design, code and AI agents in a single workspace so the company is not competing with Codex and Claude Code on code generation but on the collaboration layer around it. Concretely: **Figma Specs**, which turns product goals and requirements into documents and diagrams that people and AI share, linking to external work tools so the context stays current instead of being re-explained to an agent every time it changes; and **Code Layers**, which turns designs into code or imports code from GitHub so a team can edit and review it together — both announced at Config India in October. The supporting numbers are the interesting part: Figma says **47% of developers** report AI tools failing to account properly for the context of existing designs, and **62%** say six to ten rounds of additional revisions were needed to finish. Lo's summary of the customer experience is the quotable line: "fast, fast, fast, and then slow." The article also notes Figma's gross margin fell to 84% from above 90% and that it is leaning on South Korea, where about 40% of KOSPI 200 companies use its products, as a growth market.

**What's good about it:** It puts a number on the thing this brief keeps asserting — that the bottleneck in AI-assisted design is not generation speed but retained intent, and that the cost shows up *after* the first draft as revision rounds. "Fast, fast, fast, and then slow" is a better description of the current workflow than any think-piece this month, and it reframes the design system as a context device rather than a style guide: if 47% of the failures are context failures, then the design system's job is to be machine-readable, current, and versioned, not pretty. Figma Specs is also the right shape of answer — a requirements document that lives beside the design and links to the tools where it changes, so the spec does not go stale the day after it is written.

**Pros:**
- Two hard numbers (47%, 62%) on the failure mode Shareef's own work is exposed to — the agent that rebuilds a screen and quietly loses the system.
- Names the correct competitive ground: not "who generates faster" but "who keeps context and polish", which is the design-director's argument restated in vendor language.
- Figma Specs is a concrete, copyable practice: requirements as a living document shared with the model, with links back to the tools that change it.
- A named, senior source (APAC sales VP) talking strategy on the record, rather than a press release.

**Cons:**
- It is a vendor interview: the 47% and 62% are Figma's own figures, uncited to any named study, methodology or sample, and they happen to support the product being sold.
- The framing is commercial — margin recovery from 84% back to the 90s, the Korea market — and a stock that has fallen from $122 to about $14 in seventeen months (24/7 Wall St., 23 Dec) is the real pressure behind the strategy.
- No demo, no beta, no way to test Figma Specs or Code Layers from this piece; the ten-minute read is an argument, not a product.
- Nothing in it is about craft — type, grid, colour, motion — so it belongs in the brief as context for *why* systems matter, not as design intelligence in itself.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Read it as evidence for the position Shareef already holds rather than as news about a tool. The two numbers say the quiet part loudly: nearly half of developers saw AI ignore the existing design, and most needed six to ten more rounds — that is the cost of not having a machine-readable system, paid in revisions, and it is exactly the bill the Unified Platform avoids only as long as its rules live in one place rather than in Shareef's head. The design-director takeaway is the phrase itself, which is worth stealing for any handoff note: agents make the first draft fast and the last 10% slow, so the investment belongs at the end — the system, the spec, the review — not in more generation. Watch Figma Specs specifically: a requirement document that agents read and that stays current would be a better answer to "the AI drifted from the design" than any pixel-diff harness, and we will know within a quarter whether it is real.

---

### Declar

**Link:** https://github.com/tonygorb/declar — created **24 December 2026**, pushed 27 Dec, **1★**, AGPL-3.0, `npx declarapp`; demo: https://tonygorb.github.io/declar/
**Type:** Tool — a design-system inventory and approval gate for code

**What it is:** A local app that reads the colours, fonts, spacing and components already in an app's code and puts them in one place as a named system, stored in the repo as `.declar/system.json` and exportable to CSS, JSON or Markdown. Its opening line is the problem statement: "Apps built with AI often look fine. Underneath, the same gray is typed in five slightly different ways, and the same button has been built three times." You ask for a change in plain words ("make it orange", "the gray text is hard to read", "clean up my colors"), your own agent drafts it, Declar shows you the exact lines, nothing changes on disk until you click **Apply change**, and **Publish** opens a draft pull request. It exposes an MCP server so Claude Code or Codex looks up real colours and components instead of inventing new ones, and a **Check** pass that finds low-contrast text, hand-typed values, values that repeat and values nothing uses, drafting fixes for most. It can also start from a Figma `.fig`, a tokens file, references, Primer or Tailwind.

**What's good about it:** The approval gate is the correct design for an agent-era design system: the agent proposes, a human applies, the history is a pull request — rather than a skill that rewrites styles and tells you it improved things. Naming the failure precisely ("the same gray typed in five different ways") also shifts the argument from taste to hygiene, which is the argument that wins with developers: duplicated values are why a one-line colour change becomes a hunt. Reading the system out of existing code rather than demanding a migration is the pragmatic order of operations, and the export to plain CSS/JSON/Markdown means the system is never hostage to the tool.

**Pros:**
- Human-in-the-loop by construction: draft, review the exact lines, Apply, Publish as PR, Revert — with the agent's role reduced to proposing.
- MCP endpoint lets an agent *look up* tokens and components rather than inventing new ones, which is the same posture as the Figma-to-code skills judged earlier this week.
- Local, no telemetry, state in a file inside the repo you own, exportable at any time.
- The Check pass targets the real defects: contrast, hand-typed values, duplicates, unused values — measurable, not aesthetic.

**Cons:**
- One star, four days old, AGPL-3.0, and the author states plainly "We aren't taking outside code yet" — a single-maintainer tool in an early, Mac-first state.
- Scope today is narrow: CSS variables and Tailwind in React/Vue only, no Sass, no styles written inside scripts, component listing React-only, size and component cleanup Mac-only, screenshots require Chrome or Edge.
- It treats the existing code as the truth; if the platform's code has drifted from the intended design, Declar will codify the drift as the system.
- Unknown whether the platform's front end is in its supported set — that has to be checked before this is worth an hour.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The Unified Platform's real risk is not slop aesthetics — it is drift: the dark UI was specified once and then rebuilt screen by screen, and every rebuild adds one more grey that is almost the right one. Declar is aimed at precisely that failure and it is aimed with the right instrument, an inventory plus a check plus an approval gate, rather than a model's opinion that the page looks better now. It is a Watch because it is a four-day-old, one-star, AGPL project with a narrow stack window, and the first test is cheap: run it read-only against one app and see whether its inventory matches what Shareef believes the system is. If the inventory is right and the Check finds duplicates we did not know about, the approval-and-PR pattern is worth copying even if the tool stays a curiosity.

---

### Skeuomorphic Deck Design

**Link:** https://beyondloom.com/blog/skeuomorphic.html — on HN 27 Dec 2026 (page carries no date); by the author of Decker
**Type:** Technique — a tutorial for building a book-like interactive deck

**What it is:** A step-by-step guide to building a skeuomorphic, book-shaped interactive deck in Decker (a HyperCard-like tool): choosing a deck size (Decker's default 512×342 mirrors a classic Macintosh; the example *Phinxel's Phield Notes* uses 520×347 for a little more room), designing a palette because the default 16-colour ramp is "about as aesthetically subtle as a brick to the face", sourcing palettes as `.hex` files from LoSpec, mirroring page templates so left and right pages agree, wiring page-flip transitions with a `preflight[]` that initialises the destination card before the animation, and randomising foley so the flip sound is not identical every time.

**What's good about it:** It contains two ideas worth stealing regardless of the tool. **Preflight** — navigate to the destination silently, run its setup, come back, then animate — is the correct order for any transition with state in it and is exactly the discipline missing from most animated UI. And the palette argument is the honest version of "intentional colour": a 16-colour constraint with hand-chosen earth tones and soft pastels for highlighting is a decision a reviewer can see, not a gradient. The randomised foley is also a small, real bit of craft: variation is what stops repeated micro-interactions feeling mechanical.

**Pros:**
- Concrete craft instruction with code, figures and a shipped example, from someone who uses the tool daily — no hype, no vendor.
- Preflight-before-flip is a genuinely transferable motion pattern for any stateful transition.
- Treats palette choice as design work (LoSpec, `.hex`, warm earth tones) rather than as theme selection.

**Cons:**
- Decker-only: Decker's own scripting, 16-colour pixel canvas, 512px canvases — nothing here runs in a browser, a Figma file or the platform.
- The register is a pixel-art zine; this brief dropped dotwright and a pixel-art engine on the same grounds last week — the look fits none of Shareef's surfaces.
- Low engagement and no date on the page; it is a tutorial for an enthusiast community, not a direction the field is moving in.
- The skeuomorphic book is, structurally, a template — a very well-made one, but a fixed metaphor the content has to squeeze into.

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** Admire the craft, don't adopt the register. Shareef's surfaces are a premium dark clinical platform, a light chapter player and editorial print — a pixel-grid book with page-flip foley would be a costume in all three. The two transferable notes are worth filing and cost nothing: run the destination's setup *before* the transition starts (preflight), and vary repeated micro-interactions slightly (foley, haptics, delay) so a series does not feel stamped. Everything else — the metaphor, the 16-colour canvas, the Lil scripting — belongs to Decker's community. This is the kind of find that earns a Skip with respect: real design teaching in a tool we will never use.

---

## Slop Radar
- **Sponsored placement dressed as news:** Lovart's "AI design agent" story (25 Dec) runs under `techcrunch.com/sponsor/resonate-international-lnc/` — a promoted post, not a TechCrunch article. Check the URL path before a vendor launch enters the workflow; a paid column in a reputable outlet is still a paid column.
- **Novelty OpenType as a weekly genre:** *Ohm* (28 Dec) draws a resistor from the number you type — the fourth such release in eight days after Phrase Sans, Smart Fonts and Tsquare. Type that demonstrates a mechanism instead of a reading system is a party trick with a specimen page.
- **"Kill AI slop" as engagement format:** @simplifyinAI's "These 10 GitHub repos will kill AI slop" (26 Dec) recirculates the same five names — AffectUI, Design Anti-Slop, Impeccable — in the same numbered-thread frame. The anti-slop shelf is now its own content farm; a list of bans is not a design direction.
- **Ban-list maximalism:** @idoshamun (24 Dec) reports that a previous-model anti-slop setup now makes the newer model worse. When the rules were written for an older model's defaults, the ban list itself becomes the tell — constraints need re-testing against the model and the brief, not accumulating.

## Overall Assessment
The week's centre of gravity moved from tools to specifications. Tokamak is the clearest instance — four surfaces named by function, springs that never overshoot, a view change measured in 72 pixels — but the same instinct is everywhere in today's finds: AnNahar derives its headlines from a wall rather than a font menu; UnMold caps taste at seven checkable rules and keeps a ledger of what each earlier piece already spent; Declar's opening line is that the same grey has been typed five different ways; and Figma's own numbers — 47% of developers seeing AI ignore existing design context, 62% needing six to ten more rounds — put a cost on the absence of a written system. The opposite pole, the one we keep having to name, is the sponsored launch, the fourth novelty font, the "10 repos that kill slop" thread. The craft is not in the generation. It is in writing down the constraint first, and then being able to prove the output obeyed it. For Shareef the single highest-leverage move this week is to write the platform's surface and motion spec while Tokamak is in front of him: four surface roles (persistent, transient, interactive, focused) with one rule each applied to both the dark Unified Platform and the light Chapter Player, then the motion table in numbers — no overshoot, duration by distance, 72px for a view change, 25% to complete a gesture, 90ms before the row closes — and hand it to whoever writes the next screen. Second move, an hour: run UnMold on a three-piece Sub-I series and read its four-axis report before deciding whether the KEEP/KILL split becomes the house procedure for everything that ships as a set.

-- Artifacts --
