# AI Design Intel — December 23, 2026

Sources scanned: X (**available but index mostly stale** — `site:x.com` queries on "AI design" tool / typography returned chiefly 2026 items from Feb–Oct; status IDs decoded against the snowflake epoch to date them. Two in-window posts: @soontechnology **19 Dec** (documentary "The New Comic Sans" — used below) and @Abmankendrick **22 Dec** ("2026's Best Vibed Tools for Designers" — a bookmark-bait thread, 26 likes, no craft, discarded)). Reddit (**all six subs blocked** — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion`, `FigmaDesign` each returned an HTML body to one polite JSON request (`JSONDecodeError`); `web_search` fallback for `site:reddit.com/r/graphic_design` returned nothing in-window, so no Reddit items). HN (**Algolia `search_by_date` with a hard 7-day `created_at_i` filter across 19 queries** — `AI design`, `generative design`, `typography`, `design tool`, `Figma`, `design agent`, `typeface`, `brand identity`, `motion design`, `font`, `design system`, `graphic design`, `creative direction`, `art direction`, `variable font`, `logo design`, `AI art`, `poster design`, `editorial design`, `UI design`; **141 unique titles** read; `hnrss.org` returned 502 on one of three queries and only out-of-window hits on the other two, so Algolia was the source of record). GitHub (**REST `created:>2026-12-16` on eight topic queries — `ai design`, `design tools`, `generative art`, `typography`, `figma`, `image generation`, `design system`, `graphic design`**; the `figma` topic is again polluted by counterfeit installers — "FigmaDesing-Desktop-PC" 75★, "Ai-illustrator-2026" 8★ — discarded on sight; metadata pulled for nine candidate repos and READMEs read for four). Google News (**nine RSS queries with `when:5d`**: `AI design tool`, `graphic design AI`, `brand identity AI`, `typography design`, `design studio AI`, `type design`, `creative director AI`, `motion design AI`, `AI art direction`; items filtered to 18–23 Dec). Note: `last30days.py` is still not present at `/workspace/last30days-pro/` — HN, GitHub and Google News queried directly. Candidates considered: **26**. Passed the bar: **8**.

**Previously judged and deliberately not re-run:** Bound Type, Resolui, Design Tools Benchmark, Sheet, Hyvector v1, VoxelPlot look-definition plate, oddy-skills, Cinetic v3, Iris, Saer, human-craft-ui, FigureAtlas, calma, Elucidate, Cupertino Collection Fonts, Type Drives Roadway Safety, Irogasane, Simple Icons Standard, Dis, PosterMaker 2000, design-guard, Fold.page, Elyx 1.0, Spot the Slop, Good Rag, Social Media Ad Design Skill, Internet Aesthetics, sansgloss, app-design-md, Community Sans, Sans AI, TypeRoof, God's Eye in Design, Artista, non-slop-components, Awesome Tested Design Skills, Craft Flow, TasteLab, Slop Bench, RepoCard, Turtleneck, Origami Studio open source, Guardian takeaway posters, social-post-polish, Adobe's generative-AI off switch, FaceTypes (Creative Bloq's FaceTypes piece re-surfaced 22 Dec and is the same subject — not re-run), Figma Sites closing. Also seen and dropped this run: **Bloom** (Niko Matsakis, 22 Dec, HN 51014846 — a "design language for agentic development": partial specs, natural-language intents, agent-written evidence files; genuinely the structure of a good design brief, but it is a programming language with **no prototype yet** — noted here rather than broken down), **AstrobotanyJS** (32★, seeded procedural alien flora for three.js, 421 families, GLB/FBX/USDZ export — excellent craft, no surface of Shareef's needs alien plants), **Tencent Ardot in WorkBuddy** (Pandaily, 23 Dec — layered editing and code export; could not verify first-hand from the vendor, so not carried), the **UCF in-car typeface legibility study** (20 Dec, 50 pts on HN) and Ars Technica's write-up (17 Dec) — the second legibility study in two weeks, same conclusion, one line in Slop Radar would be padding, **ComfyUI-Poser3D** (21★, multi-character pose control), **whole-form-soft-skeuomorphism** (21★, a "methodology" for soft-skeuomorphic UI — see Slop Radar), **super-muse-skill** (38★), **Gex_Echo** (55★, Chinese business-design framework), **MetaEDA-Bench**, **sculta-rattle** (250★, 3D modelling via MCP), **AI-Manga-Girl-Generator** (358★, not design intel), **Houseify.ai** (AI interior design, IndyStar advertorial), **Tripo H3.5** review (All3DP), **FrontierCutBench** (video-editing agent benchmark, 23 Dec), **Fast Company ME's "AI-proof font"** (22 Dec — a scrambled-glyph anti-training typeface; a stunt, not a system), **Roastbrief's HS Ad "AI directors"** talent piece, **"Why was 2026 such a quiet year for rebrands?"** (Creative Bloq, 17 Dec — out of window), Packaging Digest's cheap-AI-packaging piece (re-run) and BoF's craft piece (paywalled).

## Executive Summary

| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Eugin identity, "AI first" (Darwin & Verne) | Idea / Workflow (brand system) | ✅ Adopt it | A real agency identity built so an AI can lay it out without breaking it — approved references, editable originals, and a written list of what may and may not vary |
| PhotoMind | Tool | 👀 Watch it | An agent that paints in editable layers and strokes, not diffusion — the anti-slot-machine answer for illustration, still Windows-first and pre-1.0 |
| d2c (wizstar-ai, Baidu) | Tool / Workflow (Figma → code) | 👀 Watch it | Figma-to-code that must reuse your components and tokens, and is judged by a browser measurement script — the AI is not allowed to declare victory |
| Living Atlas | Tool / Workflow (motion) | 👀 Watch it | Ink-and-wash animation where every frame is Python you can edit — controlled motion craft instead of video-model luck |
| VARIUS / Oculi Stradivarii (The Strad) | Idea / Technique (type) | 👀 Watch it | A typeface whose proportions come from one measured 1702 Stradivari f-hole — the craft benchmark: one authoritative object, then a system derived from it |
| "AI is altering human-made designs" (CNN) | Idea (reporting) | 👀 Watch it | VistaPrint's AI silently redrew a child's Christmas card and Canva's library tagged a designer's post as AI-generated — proof is a contract, and provenance is now part of the job |
| Graphic design trends for 2027 (Creative Bloq) | Idea (direction) | 👀 Watch it | "The process becomes the product" and brand guidelines as living instruments — the eight trends an agency will be hired against next year |
| "The New Comic Sans" (Soon) | Idea (documentary) | 👀 Watch it | Fifteen minutes on why the machines pick the same font, chaptered from "why AI defaults to average" to "the rebellion will be handmade" |

---

### Eugin identity, "AI first" — Darwin & Verne

**Link:** [roastbrief.us — "Darwin & Verne Redesigns Eugin's Identity for the Digital Environment and AI"](https://roastbrief.us/darwin-verne-redesigns-eugins-identity-for-the-digital-environment-and-ai/) — Madrid, **22 December 2026**
**Type:** Idea / Workflow — a brand system documented for machine application
**What it is:** Darwin & Verne's new visual identity for Eugin (Spain's second-largest fertility and assisted-reproduction group) keeps the existing colours and makes "a small gesture, integrated into the name itself" the core mark; in motion it reads as two shapes, an encounter, something new forming — and it still works at mobile-icon size. The agency's stated starting question was not "how does it look on screen" (digital first) but "how do we design an identity so AI tools can apply it without the brand losing its character" (AI first).
**What's good about it:** This is the first agency case study I've seen that treats the *handover package* as the design problem rather than the logo. Darwin & Verne gathered approved visual references, editable originals, and fact sheets stating which elements must be kept and which may be varied — so when the layout flips from horizontal to vertical, the AI can re-arrange the composition without touching the logo's proportions or the typographic hierarchy, and creative review stays in the loop. It also describes a mark that survives reduction and adaptation, which is the actual test an identity has to pass on a phone and in an avatar.
**Pros:**
- Names the real 2026 shift precisely: "digital first" asked how a brand looks on screen; "AI first" asks how you keep it from breaking when a tool lays it out for you.
- The deliverable is concrete and copyable: approved references + editable originals + a keep/vary fact sheet + retained human review — four artifacts, no jargon.
- The motion idea (two shapes meeting) is reducible to a still and to an icon, so the identity doesn't depend on video to work.
**Cons:**
- It is a trade-press write-up, not a public guidelines document: you cannot see the fact sheet, the reference set, or a before/after, and the agency has an obvious interest in being seen as "the AI agency".
- "Creative review remains part of the process" is stated, not demonstrated — nothing here tells you where in the pipeline the review sits or who owns it.
- The retained colour and existing equity mean this is an evolution, so it says nothing about how to build an identity from zero in this mode.
**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling
**Why:** The judgement here isn't about the Eugin logo; it's that this is the correct shape of the asset Shareef is repeatedly producing by hand. The Urology Unified Platform already has a settled system (premium dark, one accent, Inter, SVG icons) and the residency program has an identity that gets applied by other people — residents, coordinators, whoever needs a Sub-I welcome folder or an Instagram post at 9pm. Today that lives as taste in Shareef's head, which is exactly the thing that decays when anyone else (human or model) executes it. The Eugin model says: write down the approved references, ship the editable originals, and publish the keep/vary list with proportions and hierarchy called out as locked. That converts "don't make it look off-brand" into a checkable rule, and it is the difference between a system and a folder of files. The craft signal is discipline — the mark survives reduction and the motion is described in plain language; the slop signal it avoids is the generated-looking logo that only works in a 3D hero render. Exactly the model for the Sub-I welcome materials and the platform's brand layer.

---

### PhotoMind

**Link:** [github.com/WanX609/PhotoMind](https://github.com/WanX609/PhotoMind) — created **20 December 2026**, pushed **23 Dec**, **9★**, AGPL-3.0 (plugin interface MIT) · [manual](https://github.com/WanX609/PhotoMind/blob/main/docs/MANUAL.en.md) · [tool comparison](https://wanx609.github.io/PhotoMind/)
**Type:** Tool — a headless, agent-native painting engine
**What it is:** A local painting engine where an LLM agent draws stroke by stroke — no diffusion model — into named, tagged layers, then exports layered PSD or OpenRaster files. It exposes Python, CLI and MCP interfaces so Codex, Claude Code or similar can paint directly; the README's headline claim is that an agent can change a single brushstroke without redrawing the picture.
**What's good about it:** Every other "AI illustration" pipeline is a slot machine: prompt, roll, keep the 1-in-8 that doesn't have mangled hands and re-roll the whole image to fix a colour. PhotoMind makes the *painting* the object: layers, stroke IDs and tags, an undo history that survives a session, reusable brush packs, and an edit scope that touches one highlight instead of the frame. It ships a genuinely finished artifact — a 20-layer editable painting plus the 30-second process film — which is the right kind of proof for a tool claiming craft. And it only exists on the box: "your agent supplies the model, PhotoMind runs the drawing engine locally."
**Pros:**
- Stroke- and layer-level edits with IDs/tags are the technical version of art direction — you fix the thing you meant to fix.
- Exports real layered PSD/OpenRaster, so output lands in a file a human can keep working in; AGPL with an MIT plugin interface is a workable licence split.
- Precise, honest scope in the README: Windows x64 first, macOS preview unnotarised, Linux CLI builds; no API key needed to render the sample.
**Cons:**
- 9★ and two days old; the demos are painterly landscapes — nothing yet shows it holding up on flat vector-adjacent work like icons, UI illustration or a slide background.
- Windows-first installer for a macOS/Linux shop, and an LLM-driven stroke loop is expensive and slow compared with a real illustrator or even one good diffusion pass.
- AGPL on the engine means anything Shareef builds around it inherits the licence question.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** The right idea in the wrong place to start. Diffusion gives you a picture you cannot edit, which is why AI illustration feels like slop even when it's good — the moment a client says "make the robe teal" you're back at the slot machine. PhotoMind's premise — that the unit of work is a stroke on a layer, and that the agent is a hand rather than an oracle — is the only version of this that a design director can direct. But Shareef's illustration surfaces are the residency's social and Sub-I welcome materials, which need consistent, brand-coloured, small-format graphics, not oil-painting studies; and the tool is Windows-first, two days old, with no evidence it does flat work. Put it on the watch list, and when it stabilises, the first honest test is one Sub-I cover illustration produced in layers and then corrected in one stroke — if that takes less time than doing it by hand, it's real.

---

### d2c (wizstar-ai / Baidu)

**Link:** [github.com/wizstar-ai/d2c](https://github.com/wizstar-ai/d2c) — created **21 December 2026**, pushed **22 Dec**, **5★**, MIT · homepage [d2c.baidu.com](https://d2c.baidu.com/) · Chinese-language docs primary, English README present
**Type:** Tool / Workflow — an agent skill for Figma → production front-end
**What it is:** An AI coding-assistant skill that takes a Figma link (optionally plus a PRD), resolves which artboard is meant, reads exact design data, writes the screen using the project's *existing* components and tokens, then screenshots it in a real browser and compares element by element. The pass/fail decision is computed by `measure.py` against fixed thresholds — the README is explicit that the AI is not allowed to declare "restored" on its own.
**What's good about it:** It fixes the two things that make design-to-code output look AI-generated: new hard-coded `<div>`s instead of the real component library, and the model grading its own homework. Reuse is forced in an L1→L4 order (existing component, then token, then pattern, then new code), and acceptance is a number with the offending node and property named, in a loop capped at three repair rounds. The failure modes it lists are the real ones — ambiguous artboard, re-used old draft, missing design — and it handles them by producing a requirement↔node map before writing anything.
**Pros:**
- Closed-loop acceptance by measurement, not by assertion: the browser screenshot comparison is the arbiter and it reports which node, which property, how far off.
- Explicitly built to reuse an existing design system, which is the entire difference between a designed product and a template one.
- Reports rather than blocks on everything except path and credential safety, so it runs on any project structure; MIT.
**Cons:**
- 5★, one day after creation, from Baidu's design-to-code team — documentation is Chinese-first and assumes React or Vue 3, so the Urology platform's stack has to match before this is even testable.
- Measuring "fidelity" as pixel difference rewards matching the Figma file, which is not the same as matching good judgement; if the mock is sloppy the script will faithfully enforce the sloppiness.
- Figma-specific and requires the Figma MCP/API path plus a browser automation stack — real setup cost for a one-off screen.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** Shareef's most frequent design-adjacent failure is drift between a designed screen and the shipped one — the Unified Platform's dark UI is specified once and then rebuilt, slightly wrong, by whoever writes the code. This skill attacks that with the right posture: count the reuse, measure the render, name the delta, cap the retries. What keeps it at Watch rather than Adopt is provenance and fit: a day-old repo, a Chinese-first toolchain, and a hard dependency on React/Vue. The idea, though, is adoptable immediately and without the repo: any time an AI rebuilds a platform screen, the acceptance test should be a script that names node and property, not the model's opinion. Try it on one platform screen next week as an experiment; if the measurement disagrees with Shareef's eye in the right direction, it's worth the setup.

---

### Living Atlas

**Link:** [github.com/pradeepxkapoor/living-atlas](https://github.com/pradeepxkapoor/living-atlas) — created **20 December 2026**, pushed 21 Dec, **22★**, MIT · [30-second preview](https://github.com/pradeepxkapoor/living-atlas/releases/download/v2.0.1/Living-Atlas-Preview-30s.mp4) · [full showcase](https://github.com/pradeepxkapoor/living-atlas/releases/download/v2.0.1/Living-Atlas-Showcase-1080p.mp4)
**Type:** Tool / Workflow — an animation skill
**What it is:** An agent skill plus Python renderer for ink-and-wash animation: continuous transformations, miniature maps, and an original score. You describe a shot in plain sentences ("a brass key turns in midair; its teeth grow into the roofs of a tiny town; keep the round handle in view as it becomes the rising sun"), and every frame is drawn in Python, every moving part stays editable, and the deliverable is an MP4 with sound plus the project.
**What's good about it:** It is motion design, not video generation. The reference files teach the *principles* — matching moving contours, timing a transformation so the viewer can follow each change ("give the change three seconds"), planning a camera over a map — which is the vocabulary a motion designer uses and the exact thing video models skip. It also ships the intermediate form: a two-file remix ("The River Post" changes just the drawings and the score in a fresh project), a proof sheet, and a `check.py` pass on the master. The shipped films look like a considered illustration style — paper, ink, one red accent — not like default AI art.
**Pros:**
- The animation is code: timings, contours and morphs are arguments, so a note from Shareef ("hold on the handle one more beat") is a parameter change, not a re-roll.
- Includes the score and the sound design as part of the piece, and the editable project plus proof sheet — the making-of is built into the output.
- MIT, installs as an agent skill (`npx skills add`), and the references are readable design teaching rather than a prompt dump.
**Cons:**
- 22★, two days old, one author (who also shipped fibril-motion days earlier) — the quality bar of the showcase is not yet evidence that a brief of Shareef's will come out at that level.
- Requires Node, a Python 3.12 environment and FFmpeg; renders are CPU-bound (`--samples 2 --preset fast -j 4`), so iteration is slow.
- The style is one illustrator's ink-and-wash idiom. Using it for the residency's clean, clinical, typographic brand would import a look that isn't Shareef's.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** Where this matters is the Big Reef Chapter Player and any short motion piece for the residency: right now the choice is a video model (one good frame in twenty, unusable text, no control) or After Effects (perfect control, high labour). Living Atlas points at the third path — motion authored as reproducible code with named timing constraints, which is also how the platform's UI animation should be specified. The ink-and-wash idiom is the caveat: a residency welcome loop that looks like a woodblock print would be a costume, not a brand. Watch it, and if it holds up, borrow the *method* — contour-matched morphs, explicit transition durations, a proof sheet per shot — for a 6-second chapter transition in the player, where the accents and Inter are Shareef's, not the skill's.

---

### VARIUS / Oculi Stradivarii — André Maaßen (The Strad)

**Link:** [thestrad.com — "How Stradivari's f-holes inspired the creation of a new typeface"](https://www.thestrad.com/lutherie/how-stradivaris-f-holes-inspired-the-creation-of-a-new-typeface/22204.article) — André Maaßen, published **23 December 2026** · typeface: [art-des-hauses.com/varius](https://art-des-hauses.com/varius/)
**Type:** Idea / Technique — a typeface and a book derived from one measured artefact
**What it is:** Designer André Maaßen recounts how VARIUS (released 2004, Linotype) was built out of the geometry of a single f-hole on a 1702 Stradivari instrument. The f-hole's nicks ("occhi") set the ascender and descender heights, its crossbar sets the x-height; the proportions are derived from the instrument rather than drawn by taste. The accompanying book, *Oculi Stradivarii – Liber de Scripto Varius*, extends the one form into bridges, textiles and lettering; it exists only as an e-book.
**What's good about it:** This is a full account of art direction from first principles: choose one authoritative object, measure it, let its measurements become the *construction rule* for the whole system, then refuse arbitrary changes ("I wanted to preserve the character of the f-hole rather than distort it through arbitrary changes in stroke weight or proportion"). It's also a rare piece of writing about type that names the constraint instead of the vibe — and the discipline of drawing ligatures and terminals to accommodate a derived geometry is precisely the opposite of "pick a font, pick a gradient".
**Pros:**
- A concrete, transferable method: one measured source → ascender/descender/ x-height rules → derived family (Antiqua, Egyptian, semi-grotesque, notation, ornaments).
- The chain of constraint is documented — proportions, weights, tapered curves, mirroring — so the reasoning can be checked, not just admired.
- Design-history awareness with a practical payoff: the form survives translation into a typeface, a book, bridge and textile studies.
**Cons:**
- Not AI, and not a tool: it is a thirty-year-old typeface and an e-book. Nothing here is installable or free (Linotype/Monotype), and the article has no specimen images in its text.
- One source object giving one strong personality — a residency or platform identity does not have a Stradivari to derive from, and forcing a metaphor risks the same preciousness this brief usually argues against.
- The "creative infinitive" framing is rhapsodic; the book has never been printed, so the promised bridges and textiles are wishes.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** Read as a craft benchmark rather than a product. The reason most AI-assisted identity work reads as generated is that the proportions come from nowhere — a model's average — and the only defence is a construction rule that predates the layout. Shareef already has one such anchor in the Unified Platform (Inter, a single accent, an 8-ish spacing rhythm) and it's the reason that UI doesn't look templated. What VARIUS adds is the discipline of naming the source and deriving the numbers from it, then refusing edits that break it: exactly the rule set the Eugin case study above asks you to write down. Not an adoption — no surface of Shareef's should be set in a violin-derived display face — but the best short read of the week on why a system constructed from a real artefact holds up and a sampled aesthetic doesn't.

---

### "AI is altering human-made designs — and it's making people mad" (CNN)

**Link:** [CNN via kdrv.com](https://www.kdrv.com/news/social/ai-is-altering-human-made-designs-and-it-s-making-people-mad/article_f9872743-9759-5d66-8abf-7109d12a0463.html) — T.M. Brown, **22 December 2026** · HN discussion: [51008589](https://news.ycombinator.com/item?id=51008589)
**Type:** Idea — reporting
**What it is:** Two unwitting-AI stories. A computational scientist uploaded his 8-year-old daughter's Christmas-card drawing to VistaPrint; the printed cards came back "smoothed" — the dog's five feet reduced to four, a hearth added, extra rocks and a platform invented along the bottom edge, because VistaPrint's pipeline uses AI to "correct" margin and layout issues. Separately, a designer at a Florida nonprofit built an Instagram post in Canva from library assets, and Instagram labelled it AI-generated — the two doodled figures she picked were Canva AI assets carrying generation metadata.
**What's good about it:** It puts the two most common ways an AI touches a design without asking into one piece, with the artifacts shown (original, printed version) and the policy language quoted. The VistaPrint case is the sharper one for a design director: the company believed it was doing quality assurance and the customer experienced it as someone redrawing his daughter's art — "the whole idea of this card is it's not supposed to be perfect", and "if I approve a proof, what I'm getting back is going to be exactly what I approved."
**Pros:**
- Documents the failure with evidence, not outrage: specific corrections (five feet → four, invented hearth) and the policy sentence that permitted them.
- The Canva case names a mechanism most designers don't know exists: embedded generation metadata in a mixed asset library producing a public "AI-generated" label on human-designed work.
- Both cases land on a usable principle — proof is a contract; provenance is part of the deliverable.
**Cons:**
- CNN's framing is grievance-first and the sources are aggrieved customers; there is no comment from Canva or VistaPrint on how a designer is supposed to prevent this beyond "read the fine print".
- It's a consumer-print and social-post story — nothing on whether the same silent "enhancement" happens in higher-end production files, which is where Shareef's work would be exposed.
- The remedy offered is individual vigilance (check metadata, complain), not a workflow; no vendor fix exists yet.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** This is the risk register item of the week, and it touches nearly every one of Shareef's surfaces: Sub-I welcome materials and residency social posts go through consumer-adjacent tools (Canva libraries, print shops), and the failure mode is silent — no dialog, no diff, just a proof that differs from the approved art. The design-director takeaway is procedural, not tool-related: know what your print vendor's or platform's automation is allowed to do, keep the editable original as the source of truth, and treat an asset's provenance (was this icon drawn by a human or generated?) as a field to be checked before it goes into a brand library. The VistaPrint story is also a clean illustration of why "AI polish" is a slop pattern: it made a child's drawing more average and called it quality.

---

### Graphic design trends for 2027 (Creative Bloq)

**Link:** [creativebloq.com — "Wonky, warm and borrowed: the big graphic design trends for 2027"](https://www.creativebloq.com/features/wonky-warm-and-borrowed-the-big-graphic-design-trends-for-2027) — Tom May, published **22–23 December 2026** (page timestamped hours before this scan)
**Type:** Idea — direction, from working creative directors
**What it is:** Tom May's annual survey of designers on where graphic design is heading, this year in eight parts: (1) the need to make it wonky, (2) the process becomes the product, (3) format borrowing, (4) the death of the logo GIF, through (8) more sophisticated brand guidelines. Contributors include Mark Jones (Studio Blackburn), Nathan Ball (Marks), Justin Wong (AIGA NY), Mark Christou (CBX) and Siena Hutchinson (Hutch & Co).
**What's good about it:** It is the rare trends piece with a thesis you can act on: AI has absorbed the visual language of design, so *looking* handmade is no longer proof of anything — the differentiator moves to demonstrable authorship. Nathan Ball's warning is the sharpest line in it: "AI will start putting the imperfections in too, so just going for a handmade look isn't the answer. AI gives you the average of what everybody wants." Justin Wong's "the process will become the product" is supported by a real example — Apple's "Made by Sound" film, where a logo was produced by playing music through a transducer into a tank of liquid and shot in camera. And Siena Hutchinson's item on brand guidelines is the agency-side version of the Eugin case study.
**Pros:**
- Works from named creative directors with examples (Two Tribes' textured identity, Sleep or Die's borrowed breath-strip format) rather than stock images and vibes.
- "Format borrowing" reframes a brief in one sentence: not "what does our category look like" but "which category already taught people the behaviour we need".
- Anticipates the counter-argument inside the article — the AI-will-fake-imperfection caveat is stated by the same designers making the prediction.
**Cons:**
- Trend forecasting is still a magazine genre; the pieces of evidence are selected to support the frame, and one contributor's prediction is not a data point.
- Half the list (wonky, texture, hand-made) is last year's list re-run with the caveat added — fine for direction, thin as news.
- No craft detail: no typefaces, no grids, no motion specs — the reader still has to design the work; two sections were behind truncation/omission in extraction and could not be read.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** Use it as a brief-writing aid rather than a look-book. Shareef's residency and Sub-I materials are the exact place where "process becomes the product" can be exploited cheaply: the Sub-I welcome packet's credibility goes up if the cover is visibly a *made* thing — a photograph of the actual print, a shot of the sketch, a named typeface — and down if it's a smooth, perfect AI illustration that reads as generated. The "sophisticated brand guidelines" item also argues Shareef should ship the residency's brand as instructions someone else can follow without diluting it — the same conclusion as the Eugin identity above, arrived at from the agency side. What it doesn't give you is a system; take the direction (proof of making, borrowed formats, documented guidelines) and apply it inside the platform's existing premium-dark, one-accent discipline rather than chasing "wonky".

---

### "The New Comic Sans" (Soon)

**Link:** [x.com/soontechnology/status/2134341491074167112](https://x.com/soontechnology/status/2134341491074167112) — Soon, **19 December 2026** (27 likes, 7 reposts) · [Soon on X](https://x.com/soontechnology)
**Type:** Idea — a 15-minute documentary
**What it is:** A documentary on how a font became "the new Comic Sans", chaptered from "The font AI picked for us" (00:27) and "Tracking down Road Rage's creator" (01:21) through "Why AI design all looks the same" (04:51), "How AI learns to be basic" (05:46), "Why AI defaults to average" (07:50), "Prompt your way out" (08:14) to "What makes good design?" (09:57) and "The rebellion will be handmade" (12:17), ending with the font finally getting a name.
**What's good about it:** Chapter titles are the argument, and it's the right argument: models default to the mode, so the "AI look" is a statistical property, not a conspiracy of tool vendors — which means the only exit is deliberate specificity ("prompt your way out"), and there's a named consequence when everyone shares one default: a font becomes a public joke, the way Comic Sans did. It's also a rare piece of AI-design criticism built around a single concrete object (a typeface) with reporting behind it (tracing the generator), not a grab-bag of screenshots.
**Pros:**
- Treats typography as the proving ground for the whole AI-design question, which is where the tells are most obvious.
- Structured as an investigation with named chapters and timestamps, so it's citable in a design review — "see 07:50".
- Posted by the makers, so the 15-minute video itself is the artifact; no paywall, no sign-up.
**Cons:**
- Engagement is modest (27 likes) and the thread is a promo for a YouTube film; I have read the chapter list and the post, not watched the credits, so the sourcing quality is unverified.
- The "rebellion will be handmade" conclusion is the same one this brief has been arguing against for weeks — handmade is faked now; the film stops at the slogan.
- X's video experience is poor and the post gives no direct YouTube link in the text, so finding the full film needs a further step.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** Its value to Shareef is as a reference he can point a colleague at, not a tool. The residency has a house style that is intentionally plain — a documentary explaining why AI-assisted design converges on one anonymous default, with the typeface as the case study, is the cleanest "why we don't do that here" artifact I've seen this week. Where it fits: the platform's typographic discipline (Inter, one accent, real hierarchy), the Sub-I materials where one human choice per page is the difference between designed and generated. Watch it, and if the film holds up on a first viewing, steal its structure — name the default, then show the deliberate alternative — as the format for an internal note on the residency's visual standards.

---

## Slop Radar

- **The market-stall AI poster** (BBC, 23 Dec, [c3rrrldkvx00o](https://www.bbc.com/news/articles/c3rrrldkvx00o)): a Welsh graphic designer of 13 years says "you see these posters everywhere, and they all look the same", is asked to print customers' AI designs, and now declines to put her name on them. Markets in Cornwall have been cancelled over AI ad images — the poster is now a consumer-trust problem, not just an aesthetic one.
- **Silent "enhancement" as a feature**: a print pipeline that invents detail to "correct" margins, and a stock library that mixes generated assets with drawn ones without a visible marker (CNN, 22 Dec). If a vendor's policy says it may "assist, support and enhance", assume it will, and check the proof.
- **Aesthetic-drift by auto-smooth**: the same CNN story's clearest tell — a dog's five feet "fixed" to four and evenly spaced. Any tool that normalises toward the average is stripping the authorship out of the file.
- **Style packs sold as methodology**: a 21★ repo (21 Dec) packaging "whole-form soft-skeuomorphic" design as a comprehensive method — the glossy 3D-icon idiom given the vocabulary of rigour. A downloaded look is still a template; and per Nathan Ball above, AI will happily supply the "handmade" texture next.

## Overall Assessment

The week's center of gravity moved off the tool and onto the handover. Two independent arrivals said the same thing from different directions: a Madrid agency published an identity built for machine application — approved references, editable originals, a keep/vary fact sheet, review retained — and Creative Bloq's 2027 survey has working directors predicting that brand guidelines become living instruments and that "the process will become the product", because AI now absorbs both the polished look and the handmade one. Set against that, the tools that surfaced are all attempts to make generation *governable*: PhotoMind paints strokes on named layers instead of rolling a picture, d2c reuses the real component library and is graded by a browser measurement script, Living Atlas writes motion as editable Python with explicit timings, VARIUS derives its proportions from one measured f-hole and refuses arbitrary edits, and CNN's two stories show the cost of the opposite — a pipeline that corrects your art without asking and a library that labels your work as generated. So the craft posture for 2027 is not "pick better prompts"; it is *constrain, document, prove*. The single highest-leverage move for Shareef this week: take the Eugin model and write the residency's one-page brand fact sheet — three approved references, the editable originals, what is locked (Inter, the accent, the logo proportions, the hierarchy) and what may vary (layout, crop, motion), plus one line on how a piece gets approved. It is a couple of hours, it is the exact asset that keeps Sub-I materials, social creative and the platform's identity from drifting when anyone else executes them, and it converts "that looks off-brand" into a rule someone can check.
