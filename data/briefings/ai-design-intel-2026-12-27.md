# AI Design Intel — December 27, 2026
**CORRECTED EDITION.** This replaces an earlier sending of today's brief that re-covered two items already judged this week: Origami Studio's open-sourcing (judged 21–24 Dec, and the vault's own guard refused it) and Packaging Digest's "Hidden Costs of Cheap AI Packaging Design" (seen and dropped on 22 and 23 Dec). Both are removed; the four items below that were carried in the first pass — Jatraa, STAGES Lens Lab, OpenKrea, Tsquare — are unchanged, and two new items replace the withdrawn ones. Note for the record: the withdrawn Packaging Digest column was filed to the vault during the first pass before the duplicate was spotted; the vault is inventory rather than a log, so it stays there flagged as previously dropped, and it is not part of today's brief.

Sources scanned: X (site:x.com queries returned only undated profile and thread results — no datable in-window finds, so X contributed no items), Reddit (JSON API blocked on all six subs — graphic_design, web_design, UI_Design, midjourney, StableDiffusion, FigmaDesign; web_search fallback returned only 1–3 month-old threads, nothing in-window), HN (Algolia API direct — the last30days.py aggregator is no longer present at /workspace/last30days-pro/, so ~29 design-related stories in window were pulled by hand), GitHub (created:>2026-12-20, seven queries: "ai design" plus topics generative-art, design-tools, typography, figma, image-generation, ui-design), Google News RSS (five queries). Candidates considered: 26. Passed the bar: 6.

Also seen and deliberately not re-judged: a third code-drawn film this week — sarpstar/anything-anywhere (21★, Dec 26, 5,760 frames of JS/WebGL2, four minutes, MIT); same genre as ice-flower (26 Dec) and vithree (23 Dec), so not covered again. Also dropped: dotwright (6★, 24 Dec, pixel-art engine and agent skill — good craft, pixel register suits neither the platform nor the Chapter Player), OpenGameKit (25★, 25 Dec, 223 pixel-art game presets — a game toolkit), Dither (HN 102 pts today, but the repo was created April 2025 and last pushed 1 Nov — a re-surfacing, not a new release), FaceTypes and "2027's creative tech trends" (both already judged).

## Executive Summary
| Find | Type | Verdict | One-line why |
| --- | --- | --- | --- |
| Jatraa | Tool (motion studio + MCP agent) | 👀 Watch it | Motion as measurable numbers — speeds, overshoot, landing time, per-frame assertions — plus 348 Sanzo Wada palettes and 33 craft guides the agent reads |
| STAGES Lens Lab | Tool (optics, Blender) | 👀 Watch it | 69 gates, 441 lenses, 147 film stocks named by manufacturer — the opposite of typing "cinematic" |
| Synthetic Creative AI (Atreidex) | Idea (curated index) | 👀 Watch it | 110 agent-made projects with a licence, a prompt and a process doc per entry — the index standard we've been assembling by hand |
| akira-atelier | Workflow (technique as skill) | 👀 Watch it | Two historical painting methods encoded as procedures — outline, wash, engraved line — not as style keywords; non-commercial art licence is the catch |
| OpenKrea | Tool (announced) | ❌ Skip it | "Project status: Planning" — a README with no app, no code, no license |
| Tsquare | Tool (OpenType novelty) | ❌ Skip it | 22,310 parametric glyphs doing something no surface of ours can use — third novelty font in a week |

Each item, in full:

---
### Jatraa
**Link:** https://github.com/Phantom-Con-Artist/jatraa
**Type:** Tool (motion design studio + MCP agent)

**What it is:** An Electron motion-design studio and video editor where the film is data — every layer, key and effect has an address such as `title.glow.radius` — and an AI agent edits it through eleven MCP tools (`film`, `edit`, `look`, `measure` and the rest) while you watch it happen in the same window. Works with Claude Code, Codex and any MCP client. Created December 23, 2026; 36 stars; MIT; Node 24 plus FFmpeg; tested on Linux only. Inside: 57 ready-made movements, 24 colour looks, 22 sound treatments, 24 typefaces, all 348 colour combinations of Sanzo Wada, 33 craft guides on kinetic type, light, transitions, rhythm and sound, OpenColorIO colour management with ACES 2.0, 16-bit float linear-light compositing, real 180° shutter motion blur, and live web pages (React, GSAP, Lottie, Three.js, Remotion) as editable layers. On 25 December, Codex and Claude Code made 21 test films with it, from a lower third to a trailer cut from real footage.

**What's good about it:** It solves the specific thing that makes agents bad at motion: they cannot see it. Jatraa hands the agent numbers instead — "scale 1.35 → 1× 5000–5433 ms (f150–f163, 433 ms), fast in and slow to rest; fastest 4.583×/s at 5050; goes 15.2% too far; turns round 2×" — and lets it write assertions that are evaluated on every frame ("holds line.top > name.bottom + 20: true from 12400 to 14000 ms, on 49 frames"). Before a film counts as finished, a check reports words cut off, too pale, gone too soon, flashing, dead air, stiff motion and missing fonts. The point-and-mark loop (press N, draw a box around what bothers you, say what should happen) is the kind of direction a creative director actually gives. And it ships taste as files: craft guides the agent reads on demand, palettes with provenance, named typefaces — art direction encoded rather than hoped for. The README's own comparison with HeyGen's HyperFrames is unusually honest, conceding captions, voices, HDR, cloud rendering and cross-platform support to the competitor.

**Pros:**
- Motion review as measurement, not opinion: speed, overshoot, landing time and distance for any layer without rendering, plus arbitrary per-frame conditions and an automatic cut-off/flashing/dead-air check.
- Human and agent work the same timeline; every step by either can be undone individually without losing later work, and the agent's edits are marked in blue as they happen.
- Craft library with real sources: 348 Sanzo Wada colour combinations, 24 typefaces, 24 looks, 22 sound treatments, 33 written guides on kinetic type and rhythm.
- Plain JSON films in a folder you own (git-able), MIT, offline after first install, no account, no telemetry, `.deb` packaging for Debian/Ubuntu/Mint.

**Cons:**
- Four days old, one maintainer, labelled "under active development. Expect rough edges and changes from week to week"; developed and tested on Linux only, with macOS and Windows untried.
- Electron app with a headless Chrome download for the renderer — a desktop studio, not something you can put in CI or run headless on a server we already have.
- No captions and no voice recording yet, which is exactly what short social video usually needs.
- Its next chapter — detailed faces and buildings drawn by code instead of an image model — is an explicit experiment whose own README admits the skin still looks waxy and the shoulders poke out of the collar.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** This is the first motion tool in this scan with a design director's vocabulary built in rather than added on. Asking a video model for "a kinetic type loop, cinematic, 4k" is the slot machine we are trying to escape; Jatraa's answer is a timeline where the type moves by letter, word or line, the ease is a curve you can bend, the palette is one of 348 documented historical combinations, and the agent is told the overshoot was 15.2% too far. For Shareef that maps straight onto the residency program's social motion and the Big Reef Chapter Player's micro-motion (chapter cards, progress states, a 10-second Sub-I welcome loop), and the measure-and-assert pattern is the same discipline the Unified Platform UI should get for its motion: name the numbers instead of shipping "smoother". It is a Watch rather than an Adopt only because it is four days old and Linux-desktop-only — the honest test is one 10-second kinetic-type loop with real names on it, run on-box this week, with the check report read before anything goes out. If the output holds type and colour at agency level, it earns permanent use; if it drifts into flashy motion for its own sake, it becomes another toy.

---
### STAGES Lens Lab (Dustin Hollywood / NAKID Pictures, STAGES AI)
**Link:** https://github.com/STAGES-AI/lens-lab
**Type:** Tool (optics, camera and film emulation for Blender)

**What it is:** A Blender 5.2+ add-on (v1.2.0, GPL-3.0, 22 stars, published December 24, 2026) that puts camera rigs, 69 camera formats, 441 lens choices across 50 kits — 46 named cinema families including ARRI Master Prime and Signature, Panavision C/E/G/H/Ultra Vista, Cooke S4/i and Anamorphic/i, Leitz Summilux-C, ZEISS Supreme, SIGMA, Canon CN-E — 147 film, print and digital profiles, and optical effects in Blender's N sidebar. Choosing a result applies it to your scene; the rig stays editable and you can follow the light through every layer in the compositor. Includes a 9:15 catalogue film and a 40-second Christmas showcase, both 1080p/24fps.

**What's good about it:** The catalogues are the argument. Film and print stocks are named and described by response, not by mood: Eastman Double-X 5222, CineStill 800T, LomoChrome Turquoise and Purple, Harman Phoenix 200, Redscale XR, with "Blue streak" as a separate element on the one profile that has it. The comparison is built like a lab: one camera move, one exposure, six treatments wiped across the same frame so nothing but the variable changes; 69 formats under a fixed 50 mm; 147 profiles at one exposure. Each look comes with a documented rebuild recipe, and the reference data lists T-stops, close focus and manufacturer sources, with a missing minimum-focus value marked "unverified" rather than filled in. Nothing here is generated by a model hoping to look filmic.

**Pros:**
- Named, sourced optics and emulsisons — anamorphic squeeze (1.5×, 1.8×, 2×) and focal lengths in millimetres — so a look can be specified, repeated and argued about.
- The one-variable wipe comparison is a review method worth stealing even if we never open Blender.
- Offline, free, GPL, installable from a ZIP with an illustrated guide and a five-step first shot; the rigs stay editable in the scene.

**Cons:**
- Requires Blender 5.2+ and a 3D pipeline that isn't part of Shareef's stack; none of his surfaces are CG renders, so the value today is indirect.
- GPL-3.0-or-later on the add-on, which is a licence conversation for anything it touches in a commercial pipeline.
- 22 stars, published a day before this scan; the "catalog film" is 535 MiB and the previews are heavy WebP/MP4 files.
- Film emulation still needs well-lit geometry to be worth grading; it does not fix composition, type or a weak idea.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The transferable idea is that colour and optics are decisions with names. When the residency program's social creative or a premium client site needs a photographic hero, the default failure is to write "cinematic, shallow depth of field" and accept whatever comes back; Lens Lab is a working example of the alternative — pick the format, pick the focal length, pick the stock, then pick one optical effect. For the Chapter Player's light theme and the platform's single-accent dark UI the direct application is nil, which is why this is a Watch and not an Adopt. But the discipline is worth a note in the design library: if a video-and-stills project arrives (a Sub-I welcome film, a residency campaign shot in Blender), this is the first place to look, and the film-stock list is a ready-made vocabulary for judging generated imagery — the 800T tungsten look, Double-X's monochrome, Phoenix's colour response — instead of praising a render for being "moody".

---
### Synthetic Creative AI (Atreidex)
**Link:** https://github.com/Atreidex/synthetic-creative-ai
**Type:** Idea (curated index)

**What it is:** A curated, model-agnostic index of 110 projects where AI agents meet creative engineering, published December 21 and updated through December 26, 2026 (18 stars, CC0-1.0). Ten sections: featured projects, games and interactive worlds, rendering and GPU, procedural generation, Blender and 3D, code-driven film and audio, creative applications, agent skills and tools, benchmarks, learning resources. Every entry says in the maintainers' words how the thing works, lists tags, states the licence as SPDX or "no license", links prompts, process docs and art bibles where they exist, and marks attributions as "per the author" versus "per the repository history". Each project was checked against its original source between 17 and 26 December; the header states plainly that nothing listed has been run or reproduced by the maintainers.

**What's good about it:** This is the reference desk this brief has been building by hand, and the editing rules are the reason it is worth reading: quality over quantity, code over hype, reproducibility first, and "stars and engagement are never a selection criterion". It refuses to treat a link as an entry — an item without a declared licence, or a prompt, or a process record, does not make the featured section. Look at what survives that filter: a WebGPU procedural city that ships its art bible and a self-review method using a critic subagent; a Blender pipeline with checksummed asset manifests; a GLSL agent skill with with-and-without-skill evaluations; an archive of single-brief agent runs that counts human interventions. That is the antidote to the demo-reel genre, and the labelling convention ("per the author", split code/art licences, unofficial fan work flagged) is the honesty standard worth copying into anything we maintain.

**Pros:**
- Licence and attribution discipline per entry: SPDX identifiers, split licences spelled out, author claims marked as unverified.
- Sources are chosen for studyability — prompts, art bibles, process notes and evaluation records are linked at commit-pinned commits.
- Model-agnostic and star-blind, so it does not become a leaderboard for whichever vendor is loudest this month.
- CC0, plain Markdown with a research ledger — forkable into our own design library on-box.

**Cons:**
- 18 stars, one maintainer, five days old, and nothing in it has been reproduced — every entry is a claim until someone runs it.
- The categories skew to games, renderers, 3D and code-driven film; typography, grid and layout, editorial craft and brand systems are almost entirely absent, so it will not answer our core design questions.
- Index rot: many entries are days-old repos whose links, licences or authors may not survive the month.
- An index of agent-generated work rewards spectacle by construction, even with a stated policy against it.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The value for Shareef is less the projects than the filter. Departments and faculty are going to be shown a stream of impressive agent-made demos this year, and the questions this index asks of every one of them — is there a licence, is there a prompt, is there a process record, was the claim reproduced — are the same questions we should ask before anything approaches the platform, the Chapter Player, or a client site. Read it as a source of method (the critic-subagent review loop, the with-and-without-skill evaluation) rather than of things to install; the featured entries on evaluation are the most directly useful, and they line up with the measurement discipline Jatraa and Lens Lab are pushing this week. Watch for a section on typographic or editorial work; until then it informs process, not surfaces.

---
### akira-atelier
**Link:** https://github.com/marikagura/akira-atelier
**Type:** Workflow (technique encoded as an agent skill)

**What it is:** "Skills for painting in code, one way of painting each" — a repo (MIT for code, CC BY-NC 4.0 for images and film; created December 24, 2026; 9 stars) containing two painting methods, each a folder an agent can read and follow. **Impasto:** storybook headpieces as small thick-oil paintings with visible strokes, an Art Nouveau line and Rococo pink and gold, borrowing the old craft of wherever the story is set. **Specimen plates:** the method of old natural-history plates — an outline first, a thin wash of colour, then line after engraved line that follows the form. A `tale-headpiece` folder accompanies them. All samples were painted by Claude with no image model and no picture underneath; install into `~/.agents/skills/` or with `/plugin install specimen --marketplace marikagura/akira-atelier`.

**What's good about it:** It encodes technique as a procedure rather than a style adjective. "Outline, thin wash, then engraved lines that follow the form" is a sequence an agent can be held to and a reviewer can check — much closer to how a design director gives notes than "in the style of a vintage botanical plate". Each method is a separate folder with its own logic, which is the right unit: one way of painting, not a bag of prompts. The historical references are specific and correct in register (natural-history plates, storybook headpieces, Art Nouveau line, Rococo palette), which is the design-history awareness this brief keeps asking for, and the claim that no image model was used is checkable in the repo.

**Pros:**
- Method, not mood: fixed order of operations, stroke logic, engraving that follows form — auditable output.
- Two differentiated techniques show a repeatable pattern (one folder = one way of painting) rather than a single lucky demo.
- Runs local through any agent that can read files and run commands; no API key, no image model.
- Code MIT, and the licence split between code and artwork is at least stated.

**Cons:**
- The art output is CC BY-NC 4.0 — non-commercial — which is a hard stop for residency marketing, client sites or anything that ships commercially until the author changes it.
- 9 stars, one author, Chinese-first documentation, day-old; no benchmarks on how faithfully an agent follows the method or how much drifts between runs.
- The register is illustration — storybook oil and engraved plates — which is a stylistic choice, not a system; nothing here helps with the platform UI, the Chapter Player or type.
- Quality depends entirely on instructions we have not read; a skill can be a procedure or just a well-written paragraph.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Of the surfaces in play, the one where a technique like this could genuinely elevate the work is the Sub-I welcome material and residency print: a natural-history specimen plate is a designed, authoritative register, and urology is a visual specialty — a carefully drawn plate with a real caption and rule line reads as scholarly and hand-made where a generated "medical illustration" reads as AI. Even so, this is a Watch, not an Adopt: the CC BY-NC licence forbids commercial use of the images it produces, so it is a study rather than a production path, and the value today is the idea — commission methods, not styles. Ask any skill the same question this repo answers well: does it tell the agent the order of operations, or only the aesthetic?

---
### OpenKrea (ImagineArt)
**Link:** https://github.com/imagine-art/OpenKrea
**Type:** Tool (announced, not shipped)

**What it is:** A repository — readme only — for a planned open-source alternative to Krea: a real-time generative canvas where you sketch the composition (a blue curve for a vase, a green stroke for a stem, a red circle for a poppy) and the prompt only decides how it looks, plus image-to-image, style and detail, upscaling, and image-to-video. Local models or bring-your-own API keys are promised. Created December 26, 2026; 9 stars; no licence; the status line reads "Project status: Planning. There's no app or model download yet."

**What's good about it:** The interaction model is the right one — sketch owns layout, prompt owns finish — and the stated acceptance test is unusually specific for a planning document: drag the flower to the left and the preview should follow your stroke "without turning the vase into a different object". That single sentence names the real failure of prompt-only image work for a designer. The issue template asks for exactly the details that matter when the thing ships: which model, which GPU, what canvas size, and which details must stay fixed.

**Pros:**
- Composition control by drawing rather than describing is the correct canvas metaphor for art direction.
- Local models and bring-your-own-key is the right posture for sensitive material, consistent with the on-box parsing rule on this stack.
- A written test for whether a live canvas is useful, rather than a demo reel.
- Model-agnostic by intent; nothing locked to one vendor.

**Cons:**
- It is a readme: no code, no release, no licence, no hardware numbers, no preview speed — the repo's own words are that "model support, hardware requirements, and preview speed still need testing".
- A vendor project with a Discord funnel and a "suggest a use case" ask, rather than a working tool someone can evaluate.
- "We plan to" appears four times in the first screen.
- No track record; the genre of "open-source Krea alternative" repos has produced far more announcements than installations.

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** The design-director call is to keep announcement-stage tools out of the workflow — a repo of intentions cannot be judged, and following it costs attention that the working tools deserve. There is also a real safety reason to be cautious with hosted canvases: anything that carries a resident's or patient's image has to stay on-box, so the value of an open, local canvas would be high if it existed. Watch the repo only for a downloadable release, and judge it then against its own test — drag the object, the vase should stay a vase. In the meantime the note to keep is the test itself, which is the right question to ask of any image tool we do consider.

---
### Tsquare (词方) — TreeYeah
**Link:** https://github.com/TreeYeah/tsquare-font
**Type:** Tool (OpenType word-folding typeface)

**What it is:** An experimental open-source OpenType typeface system published December 26, 2026 (11 stars, Chinese-language README) that folds ordinary Latin words into Hanzi-like square blocks as you type, with no plugin or script: the logic lives in GSUB lookups registered on ccmp, rclt, liga and calt. Version 6.5 ships four families with two weights each (Press, Metric, Slab, Roman — a woodblock-informed serif, a modern sans with 18°/14° cut terminals, a rounded slab, a high-contrast Didone), 22,310 parametric glyphs re-derived per aspect-ratio slot rather than stretched, 440+ root and affix splitting rules, a camelCase splitter (OpenType, GitHub), an orthographic syllable fallback (imagine → IMA+GINE, education → EDU+CATION), and two stylistic sets (ss01 progressive word weight, ss02 very tight array).

**What's good about it:** The type engineering is genuine. Each letter is recalculated for its slot — narrow, square, wide, or an enclosure modelled on 尸/户, 凶/函 shapes — and four-letter U words fall back to syllable-friendly stacking (US/ER, UN/DER), which is a real solution to a real shaping problem. The decomposition tiers (camelCase, then affix list, then orthographic syllabification, then default spacing) are documented precisely enough to audit, the whole thing works in Word, PowerPoint and a browser without enabling anything, and the four families are separately drawn rather than one design in four costumes.

**Pros:**
- Pure OpenType, so the behaviour travels to InDesign, Word, PowerPoint and the web with no plugin, script or input method.
- A three-tier word-splitting system (camelCase → root/affix → syllable) that is a genuinely interesting piece of non-Latin-aware shaping logic.
- 22,310 parametric glyphs across four differentiated families and two weights, with web fonts included.
- Zero dependencies to try: a hosted type tester and a downloadable ZIP.

**Cons:**
- It is a novelty: Latin text becomes Hanzi-shaped blocks, which is charming on a poster and illegible in a schedule, a name badge, a dose line or a list of residents.
- Register is wrong for every surface Shareef designs — the clinical dark platform UI with its single accent, the light Chapter Player, Sub-I forms and welcome materials, student-facing client sites.
- Licence is NOASSERTION on GitHub (OFL is claimed for the fonts in the README); that has to be resolved before any embed, and the code terms are unclear.
- Single maintainer, one day old, Chinese-only documentation, and a version number (6.5) that implies a much longer history than 24 hours.

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** For a hospital platform and faculty-facing materials, type has one job before it has any personality: be read correctly at 13 px, with names, dates and numbers intact. A display face that turns "Montefiore" into a stack of square blocks is not a candidate, however clever the shaping. It is also the third novelty OpenType release this week — Phrase Sans (23 Dec) and Smart Fonts (24 Dec) before it — which is itself the signal: the mechanism is interesting, the use case is missing. The reusable lesson is the engineering posture: decisions pushed into the font, documented by rule count, verified in real shapers. Admire it, file the rule count, don't install it.

---

## Slop Radar
- **"Open-source alternative" as a press release:** repos that ship a status line ("Planning. There's no app or model download yet") before a line of code. Judge tools only when they can be downloaded.
- **"Cinematic" as a prompt word:** the film stocks already have names — Double-X 5222, CineStill 800T, Harman Phoenix 200 — and formats have numbers. Using them is art direction; typing "cinematic grade" and hoping is the slot machine with a thesaurus.
- **Novelty OpenType as craft theatre:** three word-folding, colour-revealing or phrase-highlighting fonts in seven days (Phrase Sans, Smart Fonts, Tsquare). Interesting mechanisms, no use case, and often an unresolved licence.
- **Style named but method missing:** "in the style of a vintage botanical plate" is a keyword; outline → thin wash → engraved line following the form is a technique. Only one of those can be reviewed, repeated or handed to a colleague.

## Overall Assessment
The week's strongest work is all about encoding craft as something checkable. Jatraa reports a layer's overshoot as a number and asserts a title never touches the name beneath it; Lens Lab names 69 gates, 441 lenses and 147 film stocks and ships a rebuild recipe for each; akira-atelier writes two historical painting methods as ordered procedures rather than adjectives; and the Synthetic Creative AI index publishes its rules for what counts as a find — licence, prompt, process record — with "per the author" marked wherever a claim has not been verified. Against that, the two items worth skipping are a planning document and a gimmick font. For Shareef the highest-leverage move this week is to apply the technique-as-procedure idea to one real deliverable: take the Sub-I welcome material and try a specimen-plate treatment — outline, thin wash, engraved line, real caption, real rule — through a technique skill rather than a style prompt, at print resolution, and see whether the output reads as scholarly illustration or as a filter. Mind the non-commercial licence on akira-atelier's art, and treat this as a study of method, not a shipping tool. The second move is smaller and costs nothing: put numbers in the motion handoff for the Chapter Player — duration in ms, overshoot as a percentage, the frame where the check passes — because that is the habit all four of this week's kept items share.

-- Artifacts --
