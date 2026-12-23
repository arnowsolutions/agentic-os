# AI Design Intel — December 22, 2026

Sources scanned: X (**available, index mostly stale** — six `site:x.com` queries plus one direct status read; every status ID decoded against the snowflake epoch landed Feb–Nov 2026 except two in-window posts: @voxelplot **16 Dec** (used below — its thread is the day's one X find) and @EvaEvano12 **18 Dec** (a Kling 4.5 anime fight clip, not design craft, discarded)). Reddit (**all six subs blocked** — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion`, `FigmaDesign` each returned an HTML body to one polite JSON request (`JSONDecodeError`); the `web_search` fallback for r/graphic_design returned standing threads on AI fatigue, layoffs and the Claude Design shutdown — none in-window, no items). HN (**Algolia `search_by_date` with a hard 7-day `created_at_i` filter across sixteen queries** — `AI design`, `generative design`, `typography`, `design tool`, `Figma`, `design agent`, `typeface`, `brand identity`, `motion design`, `font`, `design system`, `graphic design`, `creative direction`, `art direction`, `variable font`, `logo design`; **111 unique titles** read). GitHub (**REST `created:>2026-12-15` on ten queries — `ai design`, `design tools`, `generative art`, `typography`, `figma`, `design system`, `image generation`, `graphic design`, `design agent`, `art direction`; the `design tools`, `figma` and `typography` topics are again peppered with counterfeit installers — "Photoshop Premium Suite 2026" 61★, "FigmaDesing-Desktop-PC" 75★, "WalletFakeUI" 79★ — all discarded on sight**; metadata pulled for twelve candidate repos and READMEs read for eight). Google News (**nine RSS queries with `when:5d`, filtered to 17–22 Dec**: `AI design tool`, `graphic design AI`, `brand identity AI`, `typography design`, `design studio AI`, `type design`, `creative director AI`, `motion design AI`, `AI art direction`). Note: `last30days.py` is still not present at `/workspace/last30days-pro/` — HN, GitHub and Google News queried directly. Candidates considered: **27**. Passed the bar: **8**.

**Previously judged and deliberately not re-run:** Cinetic v3, Iris, Saer, human-craft-ui, FigureAtlas, calma, Elucidate, Cupertino Collection Fonts, Type Drives Roadway Safety, Irogasane, Simple Icons Standard, Dis, PosterMaker 2000, design-guard, Fold.page, Elyx 1.0, Spot the Slop, Good Rag, Social Media Ad Design Skill, Internet Aesthetics, sansgloss, app-design-md, Community Sans, Sans AI, TypeRoof, God's Eye in Design, Artista, non-slop-components, Awesome Tested Design Skills, Craft Flow, TasteLab, Slop Bench, RepoCard, Turtleneck, Origami Studio open source, Guardian takeaway posters, social-post-polish, Adobe's generative-AI off switch, Figma Sites closing. Also seen and dropped this run: Najma 212 (a genuinely handsome Moroccan variable face for Latin + Tifinagh and a good specimen — but no surface of Shareef's is set in it), layoutlint (a tidy Figma grid linter, 2★, one commit — a stub), "I asked AI to design a logo for my cafe" (kumailht, 14 Dec — the right conclusion, but it is three screenshots and an essay; noted here rather than broken down), FaceTypes (Creative Bloq's font-site piece 404s), "I don't want your Claude output" (HN 1,923 pts, 16 Dec — a prose/code rant, not design), Packaging Digest's "Hidden Costs of Cheap AI Packaging Design" (correct but a trade-column evergreen), BoF's "Human Craft Thrives Amid the AI Backlash" (paywalled), WeRSM's "Artists Want More Control Over Generative AI's Creative Look" (thin), the Chinese and CAD design-toolkit repos (AzenYes/leaderai, Hui4691/Gex_Echo, makermate/own_everything — no surface match), gradetwo/jiuchenggong (an OFL Chinese calligraphy family, 23★ — beautiful, no CJK surface), and the `ai design` query's top hit AI-Manga-Girl-Generator (371★, not design intel).

## Executive Summary

| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Bound Type | Tool (type + font recompiler) | ✅ Adopt it | A type family that holds its width when bold, thins itself in dark mode, and ships a binary proof — the fix for the exact thing that makes the platform's tables jump |
| Resolui | Tool / Workflow (agent skill) | 👀 Watch it | Frame-accurate, fully synthesised sound design for silent UI and motion video; 27★ in two days, ears not yet on it |
| Design Tools Benchmark (HeroUI) | Idea (method) | 👀 Watch it | The first honest horse race between AI design tools — published briefs, recordings, token counts, and the admission that no one scored the pictures |
| Sheet | Tool | 👀 Watch it | A 401★ native design app whose documents are real CSS, edited by humans and agents over MCP — the closest thing yet to designing in the medium we ship |
| Hyvector v1 | Tool | 👀 Watch it | Six years of vector craft, free, in the browser, explicitly with no AI — a cleanup bench for a sloppy icon set |
| The look-definition plate (VoxelPlot) | Technique | 👀 Watch it | A prompt built from lenses, diffusion and prohibitions instead of "8k hyperdetailed" — and it defines the look before anything moves |
| From Creativity to Conformity (New Indian Express) | Idea | 👀 Watch it | A city's shop signs have converged on one AI template, described tell by tell by the people printing them |
| oddy-skills | Tool (style packs) | ❌ Skip it | Ten pre-baked glossy icon styles: the fake-3D chrome look, boxed and installable |

---

### Bound Type

**Link:** [github.com/agambon/bound-type](https://github.com/agambon/bound-type) · [boundtype.dev](https://boundtype.dev/) · created **18 December 2026**, **4★**, toolkit MIT / fonts SIL OFL 1.1

**Type:** Tool — 12 variable typefaces plus an MIT Python "font-recompiler"

**What it is:** Two matched screen families — **Bound** (built on IBM Plex Sans/Serif/Mono) and **Bound Humanist** (built on Adobe Source Sans 3 / Serif 4 / Code Pro), each in Sans, Serif and Mono, upright and true italic — recompiled so that letter widths never change with weight (`0.00 px` reflow from 300 to 700), plus `font-recompiler`, a CLI that applies the same surgery to your own TrueType font. The type is live in production at boundui.com.

**What's good about it:** It fixes the specific defects of screen type and then ships the proof. Bold that widens a label is why a table row wraps at 700 and the hover flickers — Bound locks character widths and verifies it in the binary tables (`HVAR`/`GDEF`) *and* in headless Chromium at 400 vs 700. Light ink on dark blooms optically, so body copy looks heavier than it should: a continuous `GRAD` axis (−100…+100) draws thinner real outlines at locked width, with `.bound-night`, `.bound-deep-night` and `.bound-slate` presets and APCA-W3 (0.0.98G-4g) contrast pairs. Optical size runs 8→48: at `opsz 8` the `$` bar splits, `%` rings open, lowercase tracking loosens. The defaults are right for dense data: slashed `0` and tabular figures, and `calt` upgrades unary minus and `1920x1080` while protecting `ID-0O92`, `AB12x34` and `0x1F` (mono keeps ASCII literal). And it is not a font vendorship: `font-recompiler build` runs a five-point production audit, a Reserved Font Name check, width-locking, complete-coverage `unicode-range` web chunks, an overlap-cleaned static TTF for 3D/MSDF pipes, a flattened kerning JSON, and writes `build_report.json` proving zero advance/kerning variation. Bold kerning is checked across 3,844 alphanumeric pairs and the ASCII pair scan covers 8,836 pairs.

**Pros:**
- A premium claim with a test attached: no horizontal advance or kerning variation across weight and grade, proven in `HVAR`/`GDEF` and by a headless browser 400-vs-700 proof — "tables don't jump when a row goes bold" is now a measurable claim, not a preference.
- Directly addresses the platform's own condition. The Unified Platform is a premium dark surface; light-on-dark optical thinning at locked width (with APCA presets) is the missing half of a dark theme someone actually designed, and `opsz 8`/`bound-micro` handles the 11–12px labels that hold the dense tables.
- Tabular figures, slashed zero, and a `calt` that knows a minus sign from a hyphen are the small typographic decisions a design director makes once and never thinks about again — clinical codes, amounts and dates are exactly where careless type costs a reader a second pass.
- The MIT recompiler makes the method portable to our own licensed face: audit, width-lock, slice, pack, APCA check. That is the difference between a product and a technique.
- Clean licence discipline (MIT tool / OFL fonts, an import-linter contract between them) and a reproducible build from SHA-pinned upstreams.

**Cons:**
- 4★ and four days old, one author, no issues and no independent testing — the `0.00 px` claims are the author's own build report and we have not reproduced them. Treat them as a hypothesis to verify, not a fact to quote.
- Both families are derivatives of reserved-font-name upstreams (`Plex`, `Source`); applying it to Inter means a rename plus a licence read, so "just swap the font" is not the move. A platform typeface change is a design decision with a review, not a repo download.
- Zero-reflow bold changes a look, not only a layout: weight that does not widen still needs to read as emphasis at 12px. The repo verifies no collisions; it does not verify that bold still *signals* at table size, and their bold-safe relief could look tight at 700 in dense rows.
- Half the repo (GPU/MSDF packs, Godot/Unity, map libs) is irrelevant to a web platform and inflates the surface.
- Their CSS classes (`.bound-night`, `.bound-micro`) are a small framework; dropping them into a Tailwind stack means re-implementing the knobs as tokens.

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** The Unified Platform is a dark, dense, tabular product, and its typography is doing three jobs at once: hierarchy (bold on a row), data legibility (0/O, 1/I/l, amounts, dates), and the optical correction that light-on-dark always needs. Bound Type is the first item in weeks that treats all three as engineering with a proof file. Adopt the **audit and the recompiler**, not automatically the type swap: this week, set up one screen of the eval-tracker with Inter, flip a row to bold, and measure whether the row wraps (a 30-second test and a direct answer); run APCA on the muted greys of the dark theme (the platform's single accent is fine — the quiet text is where contrast usually slips); and confirm tabular alignment of scores and dates at the sizes actually used. Then decide about a swap with evidence in hand. Two cautions to keep the brief honest: do not circulate "0.00 px" until we reproduce it ourselves, and do not read this as "IBM Plex is our new typeface" — the point is the *constraint* (width-locked weight, graded for dark mode, optical size at 11px, true tabular figures), which is the same argument the Readability Consortium made from the simulator: it is the letterform detail, not the size, that costs a second glance. On the marketing side it gives a review a sentence that is about behaviour instead of taste, which is what a design director is supposed to bring to a room.

---

### Resolui

**Link:** [github.com/Aymendjmax/Resol-ui-motion-sound-skill](https://github.com/Aymendjmax/Resol-ui-motion-sound-skill) · [demo page](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/) · created **20 December 2026**, pushed 22 Dec, **27★**, MIT

**Type:** Tool / Workflow — an agent skill for sound design

**What it is:** An MIT skill (plus a Python pipeline: Python 3.9, ffmpeg) that adds sound to a silent UI, product or motion video. It reads the picture for motion peaks and scenes, interviews you for a *feeling* ("like turning a new, perfect gear"), writes a frame-accurate event sheet, synthesises every sound from scratch — no samples, no licensing — masters and muxes, then measures LUFS, true-peak, spectrum and sync offsets before delivering. Its worked example: 110 sound events on one clip, one key (D-major pentatonic), −16.5 LUFS.

**What's good about it:** Most "AI sound" is a sample pack shuffled onto a timeline, which is why it sounds like a stock ad. Resolui's method is the sound designer's method: read the picture first, decide the key, list events against frames, render, then *listen/measure and go back to the event sheet*. The five identity palettes (soft_gear, glass_minimal, playful_pop, premium_dark, mechanical_tech) are named as moods with recipes, not as toggles. The one-key constraint is a real musical decision — every detent and glass bell is in tune with the rest, which is the audio equivalent of one accent colour. And the honesty in the "how it was made" note is the kind we reward: it says the first render had reverb louder than the dry sound, they measured it, fixed it, and added a low depth layer after one line of feedback.

**Pros:**
- Pipeline order is correct and auditable: events are a sheet tied to frames, so a note can be moved by a frame and re-rendered, and the sync offset is verified rather than eyeballed.
- Everything is synthesised from scratch — no sample library, no clearance, no invoice. For hospital marketing this is materially useful: music and SFX licensing is a real approval step, and a skill that removes it removes a delay.
- Delivery is measured to Cinetic's standard: LUFS, true-peak, spectrum and sync offsets in `verify.py`, so "it sounds soft and premium" is checked against numbers instead of a mood.
- One key per piece, and palettes that describe intent ("restrained, long tail, strong depth") — the vocabulary of a sound brief, not a preset list.
- MIT, 13 language docs, one-folder install across Claude Code / Codex / Cursor / Antigravity, with a working example you can listen to before/after.

**Cons:**
- 27★, two days old, single author, and nobody but the author has judged the "soft gear" aesthetic. The example is a brand-motion clip, not a hospital product.
- 110 events on one short clip is a lot of sound. Restraint is precisely what a skill cannot measure, and a soft detent on every interaction becomes its own tell — the audio sibling of a fade on every card.
- Sound for 10-second UI interactions is a small slice of Shareef's output; the real opportunity is chapter transitions and welcome/launch film, which is a much smaller number of projects.
- The palettes are named moods; choosing between `glass_minimal` and `playful_pop` is still art direction, and the difference between them is exactly the kind of judgement the skill hands back to you.
- Python + ffmpeg + skill install is a setup a designer will not do the hour before a deadline.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The Chapter Player is a polished, light, motion-forward surface, and the residency's welcome and launch material will eventually be video — and that video's premium-ness is decided as much by sound as by type. Resolui is the first skill in this brief that treats sound as a designed system instead of a download: event sheet, one key, measured loudness, and no licensing. Watch it because it is two days old and its taste is unverified; adopt the **idea** now — write a short event sheet before any audio is added, and decide on sound *before* the picture is locked (the reverse of how it usually happens). One strong caveat for Shareef: a teaching platform with continuous clinical content does not want click sounds on every interaction. Use silence as the default and sound as an event, exactly as Cinetic insists for motion: if the sound does not land on a musical event, cut it. Revisit when there are two or three independent before/after clips, or when it is paired with a picture skill as a finishing step.

---

### Design Tools Benchmark (hero-ui-inc)

**Link:** [github.com/heroui-inc/design-tools-benchmark](https://github.com/heroui-inc/design-tools-benchmark) · created **20 December 2026**, pushed 21 Dec, **3★**, MIT · **author disclosure:** "I'm Junior García, founder of HeroUI, the company behind Cape"

**Type:** Idea (benchmark, with a reusable method)

**What it is:** The same design brief given to a row of AI design tools, with the recordings, timings and token counts published. Two tests: **Signal** (20 Dec, Claude Opus 5.5 at medium effort in Claude Code, 1200×800 music player, 5 tools) and **Nocturne** (21 Dec, GPT-6.3 Astra at high effort in Codex, 1440×900 SaaS hero, 8 tools, 20 of 24 planned attempts recorded, 10 accepted). Every brief, per-attempt CSV, median, exclusion note and clip is in the repo; `npm run verify` and `npm test` check the tables against the saved reports and checksums.

**What's good about it:** It is the first comparison of these tools that behaves like a lab notebook rather than a launch post. The disclosure is the first line. Runs that failed are listed with reasons (Pen.dev 2 "tool error"; Elyx.design 1 "permission denied, the read-only view stayed blank") rather than dropped. Figma's 0/2 acceptance in Nocturne keeps its provisional 260.74 s and 501,641 tokens for context but is excluded from ranking — and the repo says plainly: "No one independently scored visual quality." The token table is the most useful finding in the whole thing: Paper's 801,419 tokens vs Cape's 145,219 is 606,570 tokens of cache reads, 90.9% of Paper's total. And the accepted/tried column (Cape 1/2, Kite 1/2, Wonder 3/3, Doop 3/3, Figma 0/2, Pen.dev 0/3) is the number a design lead would actually want before asking for a trial.

**Pros:**
- It publishes the primary evidence — brief text, recordings, per-attempt CSV, medians, environment, model and effort — so a reader can disagree with the conclusion and still use the data.
- The exclusion discipline is the model: failed runs are documented, marked provisional, and kept in the file rather than quietly removed.
- The cache-read breakdown is a real procurement insight: these tools' "cost" is mostly re-reading the canvas, not designing, so a cheaper model is not automatically a cheaper workflow.
- The honest gap statement ("no published blind visual review") is the most useful sentence in the repo, and it names exactly what a design director would add.
- MIT code, reproducible runner, offline verification — it is a template more than a product.

**Cons:**
- 3★ and vendor-run: the author's company makes Cape, which ranks first in both tests. The disclosure is the right gesture, but the ranking is not independent.
- n is 1–3 accepted runs per cell, one machine (M5 Pro), one week's model versions; "one accepted run per tool cannot establish which is generally faster," as the repo itself says.
- It measures speed and tokens — the least interesting properties of a design tool for a premium outcome. There is no editability score, no structure score and no picture score; a design that comes out fast and looks like the template wins this race.
- The tool list is a handful of small AI design apps. Figma appears as a contestant, not as the design system the customer already uses; the real question (how do these tools behave *inside* our tokens and components) is untouched.
- The brief is a SaaS hero and a music player — the two most template-friendly briefs in existence, which flatters every tool equally.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** This matters to Shareef less for its leaderboard than for its method and its caution. The method to copy is cheap and decisive: one brief, two tools, the same brief text, recorded runs, then two people score the outputs blind (not the people who ran them) on a five-point craft rubric — hierarchy, type, restraint, whether it looks like a template. That is an afternoon and it produces the sentence every tool vendor resists: *we looked at the pictures.* The caution is the headline Figma result: an agent driving Figma via MCP failed both attempts and burned half a million tokens getting there, which is the truest thing in the dataset about how far these tools are from a design system. For the platform, the takeaway is procedural, not a purchase: when someone demos an AI design tool that "understands our brand", ask for the accepted/tried ratio and who scored the output. And keep the frame the repo was too polite to state: fast, cheap and template-shaped is not a design outcome.

---

### Sheet

**Link:** [github.com/DeepanshuMishraa/sheet](https://github.com/DeepanshuMishraa/sheet) · [Show HN, 22 Dec](https://news.ycombinator.com/item?id=51000513) (5 pts, 0 comments) · [sheet.dipxsy.app](https://sheet.dipxsy.app/) · created **25 September 2026**, pushed 22 Dec, **401★**, MIT

**Type:** Tool

**What it is:** A native desktop design app for macOS, Windows and Linux, written in Rust on Rune — no webview, no Node, no cloud — where the document is genuinely made of web elements styled with authored CSS and stored in local SQLite, with a loopback MCP server (70 typed tools) so a human and an agent edit the same file through undoable transactions. Layout is a CSS cascade engine on Taffy: block, flexbox, grid, `calc()`, `@container`, custom properties, variable modes. Figma layers, `.fig` files, Figma URLs, HTML and captured live web pages can all be imported; exports are PNG/SVG/PDF/HTML/React/Tailwind/JSON.

**What's good about it:** It closes the gap the whole brief keeps circling — between the thing designed and the thing shipped. A "component" here is the CSS component; a "variable" is the custom property; a `@container` query behaves as it will in production; pressing Play runs the real `:hover`, `:focus`, `transition`/`@keyframes` and container resize *on the canvas* and can open a live-refreshing browser alongside for Compare. The review model is the other serious part: pinned comments and regions, threads assignable to an agent, proposals kept in isolated drafts (`active → proposed → applied | closed`) merged conflict by conflict, and named version commits that can be written to a Git checkout as readable JSON with affected frames compared before merge. It also ships the boring things that make it real: 6,990 Hugeicons and 2,100 Lucide icons, a bundled "Sheet Design Guide" skill, browser capture, and self-reported benchmarks (Signal brief 62.0 s / 78,316 tokens; 6,960 nodes prepared in 5.10 ms median).

**Pros:**
- Design-as-CSS removes the translation step that lets Figma files drift from production; our platform's UI is real CSS, so a design surface that speaks CSS is not an analogy — it is the artefact.
- 70 MCP tools with typed, undoable transactions and a draft/review/merge cycle is the first agent-in-the-loop model that could survive a design review, because a human can reject one conflict instead of one file.
- Verification is built in: Play exercises the actual states and motion, and the browser Compare shows the same markup rendered by Chromium.
- It has a design-system backbone — variables and variable modes, JSX/TSX component sync without executing JS, icon libraries — not just an empty artboard.
- MIT, 401★ earned since September, documented benchmarks, Linux and Windows builds, no account or cloud.

**Cons:**
- The macOS build is **not notarized** (the cask removes quarantine from `Sheet.app`); installing that through a hospital IT policy is a conversation, not a double-click. Linux wants a stack of `-dev` packages, Vulkan and Rust 1.99.1 to build.
- A 70-tool MCP surface plus a bundled guide plus a review workflow is a *practice*, not a tool. Nobody is fluent in this by Friday.
- The benchmarks are self-reported on one machine; there is no independent assessment of the output quality, and the "Signal" and "Meridian" briefs are the developer's own.
- Design-as-CSS is honest but not universal — no print, no CMYK, no bleed, weak for the poster and welcome-pack work where physical output matters.
- Young project (created September), likely a single maintainer, 5 points on the Show HN — bus factor and longevity are real questions for anything you put a design file into.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Figma-to-code is still the weakest seam in Shareef's workflow: the platform lives in real CSS, and every design system he touches (the dark UI, the Chapter Player) exists as components and tokens rather than pictures. Sheet is the first serious attempt to design *in* that medium instead of translating into it, and the draft/review model is how you keep a human making the decisions while an agent handles the assemblies. The honest reasons to watch instead of adopt: it is not notarized, it is a one-person project, the benchmarks are its own, and it is the third "local canvas an agent can edit" entrant in a week (after Elyx and Dis) — the category is consolidating, and 401★ says this one is the most real of the three, but real is not the same as ready. The test worth running before anyone commits: rebuild one eval-tracker screen in Sheet, export React, and see how much of the dark theme's restraint survives. If the container queries and token variables hold up, that experiment is worth an afternoon; if it is a novelty, it costs an afternoon. Do not migrate a design file until the notarization and maintenance questions are answered.

---

### Hyvector v1

**Link:** [hyvector.com](https://hyvector.com/) · [Show HN, 22 Dec 2026](https://news.ycombinator.com/item?id=51003559) (17 pts, 5 comments) · earlier Show HNs: [Dec 2024](https://news.ycombinator.com/item?id=38960038) (16 pts), [May 2025](https://news.ycombinator.com/item?id=43935394) (331 pts) · six years in the making, free, by Jan Bösenberg

**Type:** Tool

**What it is:** A browser-based SVG editor, version 1 finally finished after six years. Free, no account, no watermarks, no export limits, everything local. Nearly the complete static SVG 2 specification (masks, clip paths, symbols, pattern fills, blend modes, gradients) plus vector effects, non-destructive corner rounding, variable-width strokes and parametric shapes. Advanced typography handles bidirectional text and joined scripts; there is a LaTeX formula editor and text-on-path. A Chrome extension lets you right-click any SVG on a web page and open it directly in the editor.

**What's good about it:** The site states its position in the first screen: "You are the human in the loop. This is your tool." and "Hyvector has no AI built in." Its pitch is precisely the work Shareef has to do — generated or traced artwork arrives with thousands of nodes and stroke soup, and someone has to make it editable and clean; the examples wall (metaballs, coloured glass, watercolour, distorted shading, blend modes, dashed strokes — every picture a hand-made SVG file) is a craft claim, not a feature list. The details are typographic and honest: `no AI` is not a gimmick, it is the admission that the need to refine and take control "has become more important", and the author says AI helped him *finish* the editor while making parts of the original idea feel outdated — which is a truer sentence about the state of the field than any launch post this week. In the HN thread, the comment that matters is a user saying "even though you say ai was used, there is no llm taste." The performance report from the author (typed arrays, browser rendering) is credible enough that a questioner asked about memory management and got a technical answer.

**Pros:**
- It is the cleanup bench for AI-generated SVG: right-click any SVG on a page, open it, fix paths and geometry. For a platform whose icon set is hand-built SVG, that workflow is directly useful and takes seconds to try.
- Near-complete static SVG 2 plus vector effects means the level of control a proper 24×24 icon set needs — corner rounding that is non-destructive, strokes that vary in width, patterns and blend modes.
- Genuine complex-script typography (Arabic joins, Hebrew, Hindi, LaTeX and text-on-path) in a browser editor is rare and shows the author cared about the hard parts of vector and text.
- Free with no account, no watermark, no export limits, under 30 MB of memory — zero commitment to test, and nothing leaves the device.
- Its public position ("no AI built in") is a useful counterweight to the week's tool-hype, and the HN reaction ("no llm taste") names the new quality bar.

**Cons:**
- It cleans, it does not generate — vectorization is only on the Pro roadmap. In a week where the tools that get attention on GitHub are agent skills, a 17-point Show HN on a six-year manual tool is the market's answer, and it is not encouraging for the roadmap.
- SVG only: no CMYK, no bleed, no print workflow. Posters, print ads and the welcome pack's physical pieces are outside it.
- Performance claims are the author's own; the 2025 thread includes a Safari complaint ("Not a single thing in this works in Safari"), so browser coverage needs testing on the machines people actually use.
- Single maintainer, free now with a Pro tier promised — pricing and continuity are unknown for anything that becomes a habit.
- The version history is long (2024, 2025, now): earlier posts promised a lot, and this v1 is the first one the author calls finished.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Shareef's icon work is the most quietly consequential design asset on the platform: one consistent family at 24×24 on a dark ground, readable at 16, with strokes that match. Hyvector is the tool for the unglamorous half of that job — inspecting, cleaning and correcting the paths, right down to the corner radius — and the Chrome extension turns "how does that site's icon set look so consistent?" into a two-second inspection. Use it as a bench, not a system: it never touches the design decisions (grid, optical weight, the accent), and it cannot produce the icons for you. Watch it rather than adopt because it is v1, single-author, browser-dependent and free-with-a-Pro-cloud-ahead. The one immediate experiment: take the platform's three most fiddly SVG icons, open them in Hyvector, and see whether the node editing and corner rounding are faster than editing path data by hand. If they are, it becomes part of the icon-QA routine. Do not put it in a production pipeline until the Pro pricing is public.

---

### The look-definition plate (VoxelPlot)

**Link:** [x.com/voxelplot/status/2133338694954176574](https://x.com/voxelplot/status/2133338694954176574) — Víctor Sánchez, **16 December 2026**, thread step 1 (2,837 followers; 8 likes, 1 reply)

**Type:** Technique

**What it is:** The first step of a thread on AI animation and film-making: before animating anything, generate one wide shot of the location that *defines* the look — colours, lighting, reflections, lens and atmosphere — and use it as the reference plate for the rest of the footage. The prompt is written in film language, not adjectives: a 90s "gritty urban" look with a Los Angeles basketball court, "low-key night exterior, wide symmetrical frontal shot, frame within a frame, spherical 32mm lens, deep focus, Black Pro-Mist 1/4 diffusion, soft circular highlight bloom, mercury-vapor backlight, volumetric haze, aerial perspective, wet-down asphalt with broken specular reflections, silhouetted foreground, natural vignette, near-monochromatic teal grade, sparse amber practicals, crushed blacks, **no anamorphic streaks, no lens ghosts**."

**What's good about it:** Two ideas, both worth stealing. First, the *order*: the look is decided on one still frame before any motion exists, which is exactly how a director works and the opposite of how most people use these tools (generate a clip, then try to make it look consistent). A plate is the cheapest style control there is — the same picture, referenced, is a poor man's style reference. Second, the *vocabulary*. The prompt specifies a lens (32mm spherical), a filter (Black Pro-Mist 1/4), a light source (mercury-vapor), a surface (wet-down asphalt with broken specular reflections), and — the part that makes it a design decision rather than a mood — prohibitions: no anamorphic streaks, no lens ghosts. Those two clauses remove the two most recognisable "AI film" tells in one line. There is no "8k", no "hyperdetailed", no "cinematic masterpiece"; every word changes what the frame looks like.

**Pros:**
- It converts a two-word prompt ("gritty urban") into a list of visible decisions, each of which a reviewer can point at or argue with.
- The negative list is the real craft: banning anamorphic streaks and lens ghosts is the difference between a photograph and the AI look, and it is written as a constraint, not a wish.
- The workflow solves shot consistency at the root (define the look once) rather than patching it per shot; that is the same grammar Cinetic enforces for motion.
- The language transfers to stills and to brand photography briefs: a teal grade with sparse amber practicals and crushed blacks is a brand's grade, describable to a photographer or a retoucher.
- It is a working professional's thread (2,837 followers, commissions), not a listicle.

**Cons:**
- Only step 1 was retrievable; the thread's later steps — presumably how the plate is referenced for the following shots — were not captured, so the consistency half is inferred, not shown.
- Thread attention is essentially zero (8 likes, 1 reply); this is one practitioner's method, not a tested technique.
- The look itself (90s gritty urban, teal + amber) is a film trope, and it is not the hospital's grade. Copy the grammar, not the palette.
- "Midjourney is the king of art direction" is a claim about one model in one week, and the prompt leans on Midjourney's image competence; it may need re-writing for another generator.
- It says nothing about type, layout, grid or logo — this is a photographic/texture look, not a brand system.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The residency's marketing and social creative will be judged as a set, and the fastest way to make a set look cheap is for each image to have a different invented look. This is the discipline that prevents that: write the look down once as a plate of decisions (lens, light, surface, grade, crushes, negatives), generate or shoot one reference frame, and hold every later image to it. For Shareef's surfaces the value is in translation: the Chapter Player's imagery and the programme's key art should share one photographic grade, and a list like "near-monochromatic teal, sparse amber practicals, no lens ghosts" is a sentence a photographer, a retoucher or a model can all obey. Watch it because it is one thread — the method is the find, not the thread; take the negative clauses and the plate-first order and ignore the 90s gritty palette (a teal-and-amber film grade on a urology residency's welcome material would read as a film festival, not a clinic). Also: "no anamorphic streaks, no lens ghosts" belongs in our own negative list for any generated hero imagery, alongside the obvious "no purple gradient".

---

### From Creativity to Conformity (New Indian Express)

**Link:** [newindianexpress.com — "From Creativity to Conformity: The Impact of AI on Design in Chennai's Food and Beverage Industry"](https://www.newindianexpress.com/cities/chennai/from-creativity-to-conformity-the-impact-of-ai-on-design-in-chennais-food-and-beverage-industry) — Nidharshana Raju, updated **21 December 2026**

**Type:** Idea (reporting)

**What it is:** A reported piece from Chennai on how cheap AI design has flattened small-brand visual identity in the food and beverage trade. A visual designer names the recurring patterns; shop owners say they generated their posters with ChatGPT; a print shop owner says the banners that come in all look the same.

**What's good about it:** It gives the slop looks its proper nouns. The designer Santhosh says he sees "the same brushstroke-style fonts, similar compositions, colours, and artboards filled with excessive information"; the print shop owner Murthy says small establishments arrive with "the fonts, the icons, the colours, sometimes even the names of new establishments" the same. The specific tells are named: splash-like graphic elements on either side of the brand name, repetitive iconography, faint low-opacity leaf motifs in the background. And the mechanism is described better by the customer than by any critic: "I gave many prompts, changed and tweaked things multiple times. If I had approached a designer and suggested so many changes, they might have charged a good amount." Then the line that justifies the whole item: "I saw many posters on social media and thought they looked similar to mine. That is when I realised AI has its own template that it keeps pushing out."

**Pros:**
- The tell list is concrete and visual, and it matches what a designer sees on social: brush script, a splash or swoosh either side of the name, repeated icon badges, low-opacity leaf or pattern texture behind everything, and a frame over-filled with information.
- It names the economic driver honestly — unlimited iteration for free — which is exactly the pressure that will be applied to any designer Shareef hires: "can we see five more?"
- Both ends of the pipeline are quoted: the designer and the print shop, which is where the loss of the second pair of eyes actually happens.
- It lands on the right distinction, in the designer's words: an attractive visual versus conscious decisions about identity, representation and cultural relevance.
- Short, sourced, free to read; useful as a third-party quotation in a faculty or client conversation.

**Cons:**
- It is anecdote, not measurement: a handful of shops in one city, no counts, no before/after data, no control group.
- The counter-argument is never examined: the brand at the centre of the story is in "product-validation stage", so a cheap template is a defensible test, not necessarily a failure. The piece treats it as decline.
- No comparison imagery in the HTML — the tell is described, not shown, so it cannot be used as a visual reference without going to the street.
- It stops at the tells: nothing about what the alternative would look like, or what deliberate design would cost, or whether those shops would choose it if they saw it.
- The "AI replaces designers" framing skips the more useful observation: the template is what people who cannot afford a second reading get.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** This is the slop radar in a newspaper, and its tell list should go straight into a review checklist for the residency's marketing, social and Sub-I welcome material: if a layout arrives with a brush script, a splash graphic either side of the name, a faint low-opacity leaf texture in the background, repeated iconography and a frame stuffed with information, it came from a template. The deeper design-director point is in the customer's own words: the template exists because it is *cheap to iterate*, and the thing he paid for — many prompts, many changes — is the thing a good designer should be selling as a process, not resisting. So the lesson for Shareef's marketing creative is two-sided: the tells are a ban list, and the economics are a warning — a resident or coordinator with a free tool will produce five harmless, look-alike posters before anyone can stop them; the answer is not "don't use AI", it is to make the programme's look specific enough that a template cannot hit it (one accent, one typographic voice, one photographic grade, real subject matter — clinicians, a real room, a real instrument) and to make that look easy to reuse correctly. Set that against the look-plate technique above and the two pieces are the same lesson from opposite ends.

---

### oddy-skills

**Link:** [github.com/InTacht/oddy-skills](https://github.com/InTacht/oddy-skills) · [oddy.ink/#skills](https://oddy.ink/#skills) · created **20 December 2026**, **1★**, MIT

**Type:** Tool (style packs)

**What it is:** Ten MIT agent skill packs from oddy.ink, installable with `npx skills add InTacht/oddy-skills`, each a pre-baked visual style for icons and illustrations: Pearl Glass, Frosted Blue, Blue Clay, Emerald, Real Materials, Ink Sticker, Orange Line, Brush Paint, Soft Balloon, Glossy Toy. Unzip a pack into your agent's skills directory and ask it to illustrate an object in that style.

**What's good about it:** The install path is trivial, the packs are small (98 KB–1.6 MB) and self-contained, and the output will be consistent — a style pack is a reference set, so the agent returns the same look repeatedly. If someone needed a set of glossy 3D-style icons in an hour and accepted that look, this delivers it without a design process.

**Pros:**
- Consistent, repeatable output from a fixed reference set; small files, MIT licence, easy install across Claude Code, Codex and Antigravity.
- Each pack ships its own reference art, so the agent has something concrete to match rather than being asked to invent a style.
- The names are honest about what they are, which makes it easy to compare them with what we want.

**Cons:**
- Read the names again — Pearl Glass, Frosted Blue, Blue Clay, Emerald, Real Materials, Ink Sticker, Brush Paint, Soft Balloon, Glossy Toy. This is the fake-3D chrome-and-glass blob look, boxed for distribution: the exact register the brief exists to escape, and the fastest way to make a hospital programme's materials look like a crypto app.
- A style pack is the opposite of art direction: it removes the decisions (grid, weight, accent, restraint) instead of making them, and every user of the pack gets the same look — the template problem with better rendering.
- 1★, published two days ago, no issues, no screenshots in the README and no evidence of what the output quality is.
- Ten competing house styles mean the brand becomes the pack's taste, not the programme's; there is nothing here about a system, tokens, or a specific project's needs.
- Installing a style pack as a skill is also a small governance decision: an agent that has "Glossy Toy" on its skill list will eventually reach for it.

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** The Unified Platform is built on single-colour SVG line icons on a premium dark ground, with one accent colour; the Chapter Player is a polished light theme; the residency's marketing is institutional and warm, not glossy. Nothing in ten preset glossy/pearlescent icon styles belongs on any of those surfaces — installing it would make the fastest, easiest path the wrong one, which is the most expensive kind of convenience. If the temptation is "the Sub-I welcome pack needs illustrations in a hurry", the answer is one icon family drawn to the brand (and Hyvector to clean it), not a Pearl Glass pack. If an agent genuinely needs a style to imitate, write the style as a short brief with a negative list — the VoxelPlot technique above is a far better model than a downloaded aesthetic — and if illustrations are really needed, commission or draw a set that can be used at one weight and one accent for the whole programme.

---

## Slop Radar

- **The named tells of the AI template** (New Indian Express, 21 Dec): brush-script display type, splash graphics flanking the name, repeated icon badges, a faint low-opacity leaf/pattern texture behind everything, and an artboard stuffed with information. Add them to the review checklist by name.
- **Style packs sold as taste:** "Pearl Glass", "Glossy Toy", "Soft Balloon" — the fake-3D chrome/blob icon look distributed as agent skills. A downloaded aesthetic is the template problem with better rendering.
- **Speed as a design metric:** a benchmark ranking design tools by seconds and tokens, with the admission that no one scored the pictures. Fast, cheap and template-shaped is not a design outcome — ask who looked at the output.
- **"No LLM taste"** is the new compliment (Hyvector's HN thread). The bar for AI-assisted work has moved from "look what AI made" to "you can't see the model in it" — which means the visible mannerisms, not the tool, are now the thing being judged.

## Overall Assessment

This week the field split in two directions at once, and both are useful to Shareef. The tools are converging on *control and medium*: Sheet makes the design file real CSS and lets an agent edit the same document through reviewable drafts; Hyvector is a six-year manual SVG editor that advertises "no AI built in"; Bound Type compiles width-locked, dark-mode-graded type and ships the binary proof; Resolui synthesises sound to a frame-accurate event sheet with measured loudness. Meanwhile the culture turned to prohibitions and receipts: a film-maker's prompt built of lenses, diffusion and two negative clauses ("no anamorphic streaks, no lens ghosts"), a city whose shop signs have converged on one template, a benchmark that publishes its failed runs and admits nobody scored the pictures. The direction is clear — the craft is in the constraints (what you refuse, what you lock, what you measure), not in the generation. The single highest-leverage move for Shareef this week: run Bound Type's audit on the platform's own type — one bold row on the eval-tracker, APCA on the muted greys, 0/O and 1/I/l at 12px, tabular figures in the score and date columns. It is about an hour, it turns "I think the table looks off in dark mode" into a measurement, and it is the same posture as everything else worth keeping this week: decide the constraint first, then let the tool serve it.
