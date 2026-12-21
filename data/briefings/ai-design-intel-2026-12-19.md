# AI Design Intel — December 19, 2026

Sources scanned: X (**available, index stale** — four `site:x.com` phrasings; every status ID decoded against the snowflake epoch. The only in-window post surfaced was @RealMarvelX on **18 Dec 13:09 UTC** — a "5 resources worth adding to your toolkit" listicle — discarded as engagement bait; @hewarsaber decoded to 30 Nov, @robiartec to 23 Nov, @johnbai to 24 Aug, @tomkrcha to 15 Apr. X again supplies confirmation, not items). Reddit (**all six subs blocked** — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion`, `FigmaDesign` each returned an HTML body rather than JSON to one polite request (`JSONDecodeError`); the `web_search` fallback returned no in-window threads, no items). HN (**Algolia `search_by_date` with a hard `created_at_i > 1797033600` (12 Dec, 00:00 UTC) filter across eighteen queries** — `AI design`, `generative design`, `typography`, `design tool`, `branding`, `figma`, `motion design`, `design agent`, `design system`, `font`, `logo`, `identity`, `creative director`, `art direction`, `poster`, `typeface`, `illustration`, `design`; ~450 titles read). GitHub (**REST `created:>2026-12-12` on `ai design`, plus eight topic searches — `generative-art`, `design-tools`, `typography`, `figma`, `image-generation`, `graphic-design`, `design-system`, `ai-design`; the `typography`, `figma`, `image-generation` and `graphic-design` topics remain almost entirely counterfeit installers — "FontForge", "Glyphs", "Toon Boom Harmony 24", "Maxon Redshift 2025", "Autodesk Lustre", all 189–336★, discarded on sight**). Google News (**ten RSS queries, the last five with `when:3d`, filtered to 16–19 Dec: `AI design tool`, `graphic design AI`, `brand identity AI`, `typography font design`, `design studio AI workflow`, `AI design news`, `design tool launch`, `graphic design industry`, `type design`, `creative director AI`**). Plus direct reads: goodrag.design (site, `agent.md`, `SKILL.md`), internetaesthetics.com/agents, clementrog.com/font, GitHub READMEs and benchmark files for all six repos, and the HN API. Note: `last30days.py` is still not present at `/workspace/last30days-pro/` — HN, GitHub and Google News were queried directly instead. Candidates considered: **55** after stripping stale, counterfeit, sponsored and already-judged. Passed the bar: **6**.

**Previously judged and deliberately not re-run:** Slop Bench, RepoCard, Awesome Tested Design Skills (Stringers), TasteLab, non-slop-components, Adobe's generative-AI off switch, Figma Sites closing, Elyx 1.0, Origami Studio open source, the Guardian takeaway-poster feature, TypeRoof, Turtleneck, Craft Flow, Spot the Slop (Kosta), God's Eye in Design, Artista, banana3-3d-poster — all still surfacing in the 12–19 Dec HN feed, all unchanged. Also seen and dropped: "AI Labs Need a Creative Director" (Reggie James — published **3 Aug 2026**, three months stale, HN only re-surfaced it on 16 Dec) and Maggie Appleton's "Speculative Design in Unreasonable Times" (a good talk, but published **9 Dec**, outside the window).

## Executive Summary

| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Good Rag | Tool | ✅ Adopt it | A real typographer's rulebook for the rag, bounded to ±20/1000 em and ±20% word space — never changes a word |
| Social Media Ad Design Skill | Tool + Technique | 👀 Watch it | The first design skill to publish a blind, sealed-key test with its losses — and it says the idea score is flat |
| Internet Aesthetics | Tool | 👀 Watch it | 168 named styles, 770 real references, zero AI images, hand-screenshotted sites — a mood board with dates |
| sansgloss | Tool | 👀 Watch it | It names the *second-order* slop look — cream and terracotta, dark plus one neon — the one we are standing next to |
| app-design-md | Tool | 👀 Watch it | Measures a design system off screenshots, every value traced to a pixel, "not measured" never guessed |
| Community Sans | Idea | 👀 Watch it | A typeface that is the average of everyone who drew it — the slop thesis made into an object |

---

### Good Rag

**Link:** [goodrag.design](https://goodrag.design/) · rules for agents: [goodrag.design/agent.md](https://goodrag.design/agent.md) · [SKILL.md](https://goodrag.design/SKILL.md) · launch thread @jeanxcrj, **18 Dec 17:12 UTC** · [HN post](https://news.ycombinator.com/item?id=50959387) **19 Dec 00:03 UTC** (2 pts) · `npx good-rag@latest` · MIT (browser package)

**Type:** Tool (typesetting), with a technique inside it

**What it is:** A rag-setting tool by designer Jean Chen in three forms: a browser dev-tool panel that marks badly ragged paragraphs in red and re-flows them as the viewport changes, an InDesign script (`Auto Rag.jsx`), and an agent skill — one markdown file of rules — that sets paragraph rags in InDesign, Figma, websites or slides by changing only line breaks, tracking and word spacing, within limits you set, never changing the words. Demonstrated on a local recreation of Stripe's Payments page.

**What's good about it:** The rulebook is a real typographic spec, not a style prompt, and the specificity is the point. Twenty-one sections: "aim close to a rectangle, never justified"; defaults of **±20 (1/1000 em) tracking and ±20% word spacing** "to preserve the natural character of the typeface"; the order of fixes; where a line may break; the last line and widows; hyphens; the shape of the edge; columns and spreads; choosing an alignment as an expressive decision, with each of the four named by voice (ragged right "natural, familiar"; ragged left "unconventional, directional, expressive"; centred "ceremonial, poetic"; justified "structured, formal, authoritative"). It respects each tool's actual editing model — in InDesign it writes `FORCED_LINE_BREAK` (Shift+Return), never a paragraph return, tracks on characters, measures `endHorizontalOffset`, wraps everything in one `doScript` undo step, never closes, saves or copies the document, and leaves the Justification settings alone. In Figma it notes that a server-side connector cannot load locally installed fonts, and instructs the agent to name the font, stop, and **never swap it**; letter spacing is set in PERCENT; `insertCharacters`/`deleteCharacters` is used so bold and links survive. The FAQ is honest about what it doesn't do: no separate Figma plugin yet (agent only), no change to your copy, panel and marks appear only on your own machine. And the demo picks the right benchmark — Stripe's Payments page, the reference every web typesetter measures against — instead of lorem ipsum.

**Pros:**
- Hard-bounded adjustments with stated limits: the taste decisions (how even, which alignment) stay with the person; the repetitive work is automated.
- Works where text actually lives — InDesign script with one-undo safety, Figma through an agent, a browser module that re-rags on resize, and a dependency-free markdown file that any agent can follow or a person can read.
- "Never change the words" is rule one; typos are mentioned and left alone; the "order of fixes" turns it into a disciplined review pass rather than an edit.
- Free and permissive (MIT for the browser package); the rules are auditable in a minute.

**Cons:**
- It is also a skill, and a skill is another instruction file competing with the repo's own brief. The value is in the rules; installing it is optional and probably not the point.
- On the web, re-ragging on every resize puts measuring and layout work on the client — worth it for hero and editorial paragraphs, pointless for the narrow columns of a dense app UI.
- One early release from one author, 2 points on HN, no hyphenation logic approaching InDesign's quality, no independent testing anywhere.
- The rule "never justified" is correct for editorial ragged-right and unnecessary as a doctrine; for a hospital program's formal documents, justified is a legitimate voice and the tool itself says so.

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** The rag is the cheapest visible proof of typesetting care in existence, and it is the one thing AI never gets right because it is a per-line judgment about a specific typeface at a specific measure. Shareef's highest-value prose surfaces are exactly the ones Good Rag is built for: the Sub-I welcome letter and welcome pack, the residency program's long-form pages, and the marketing copy that sits above the fold on a client-style site. Take the rules file, not the dependency: paste `SKILL.md` into the repo or give it to the agent, run it over the welcome letter and one program page, and set a house default (±15–20 tracking, ±15–20% word space, hyphenation off for short measures). On the Urology Unified Platform the scope is deliberately narrow — a dark working UI has few long paragraphs and its dense tables should be left alone — but wherever the platform does set prose (an empty state, an About panel, the eval-tracker intro), a calm right edge reads as authored rather than generated. The Big Reef Chapter Player's light theme, with its title and description blocks, is the other natural first test. Total cost to try: twenty minutes on one document, and it will be visible in the same afternoon.

---

### Social Media Ad Design Skill (with blind benchmark)

**Link:** [github.com/Devilkil/social-media-ad-design-skill](https://github.com/Devilkil/social-media-ad-design-skill) · created **16 December 2026**, pushed 18 Dec · **7★** · MIT · `npx skills add Devilkil/social-media-ad-design-skill` · [benchmark/results.md](https://github.com/Devilkil/social-media-ad-design-skill/blob/main/benchmark/results.md)

**Type:** Tool (agent skill) + Technique (benchmark protocol)

**What it is:** A skill for Claude Code, Codex and other `SKILL.md` readers that takes a brief, researches the category, proposes ideas by "engine", designs the ad in HTML, Figma or Photoshop, runs a concept check and a design check, has an outsider read the thumbnail in two seconds before the gate passes, and exports every format. It ships a benchmark folder: 100 briefs, a blind-sheet generator with a sealed key, a protocol, and three published runs.

**What's good about it:** The benchmark is the story. The protocol is what a studio would write: same model, same renderer, A with the skill and B with no skill, one PNG each, a sheet in random left–right order with a sealed key, and judges in three named roles — art director, creative director, an ordinary viewer. Every run is published including the losses. Run 2 went **6–6**; across runs 1–2 the skill is 11 picks to 10. Run 3 (v1.3) is the useful one: **7 blind picks of 12 against 2 for v1.2 and 3 for no skill**, with clarity the gain (7.8 vs 6.8) and **idea scores flat** (6.8 / 6.8 / 7.0) — the skill made ads clearer, not more original, and it says so. Overhead fell 62% in tokens and 48% in time, and **tool calls did not fall** because every maker must run the concept check, the design check and the two-second test. It also publishes a bug its own check produced (a WORN false alarm cleared by requiring two matches at 0.6). The Photoshop section is unusually concrete: `ps_plan.py` ran step-by-step in Photoshop 2027 through `photoshop-mcp`, found placed images keep their own size against the box, and missing fonts silently fall back and drop colour and the text box — so `--fonts` now stops before any layer is made.

**Pros:**
- It is the first design skill in this brief's memory to publish a blind, sealed-key comparison with its own losses and its own bugs listed.
- The published finding is the useful part: idea scores flat against no skill, clarity up — exactly the split a creative director would predict, and it tells you what you are not buying.
- The two-second thumbnail test is a director's habit written into the process — an outsider must read the ad before it passes.
- Real engineering behind the claims: concept_check.py, a design validator that caught overlapping and clipped text on every run, an HTML-to-PNG renderer shared by both arms so tooling is equal.

**Cons:**
- The maker and the judges are the same model family, and there are **no human judges yet** — by the author's own admission, one evaluator's three views is not a panel.
- Three runs on four to seven briefs, 7★, a week old: 11 picks to 10 across runs 1–2 is indistinguishable from noise, and the author says so.
- Cost is real: 360k subagent tokens and 41 tool calls against 339k and 16 for a routine feed post, and 358 seconds against 186.
- It is still a checklist. When makers skipped it (the 013 mattress brief, 0–3, "read as a blob") the output collapsed — the skill is only as good as the agent's compliance.
- The win cases show the ceiling: good ad ideas written by a model about a model's idea of a category. Nothing here is art direction from a brief only a human can hold.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Do not install this yet, and do steal its protocol — because residency marketing and social creative is Shareef's most visible surface and the place where "we made it clearer" versus "we made it better" is a real argument. Take the cheapest parts now: a two-second test (hand the thumbnail to someone who was not in the room and watch whether they can say what it offers), and role-separated blind judging with the losses written down. That turns "this poster feels off" into a repeatable check on the Sub-I welcome covers or the match-day posts. The skill itself becomes worth a trial when a run has human judges from the audience; until then the honest verdict is that its clarity gain is known and its idea gain is flat. What this item really proves is that the field has moved from "does this skill exist" to "who is publishing the protocol and the losses" — and for Shareef's own work, writing one down is more valuable than installing anything.

---

### Internet Aesthetics

**Link:** [internetaesthetics.com](https://internetaesthetics.com/) · for agents: [internetaesthetics.com/agents](https://internetaesthetics.com/agents/) · Show HN **13 December 2026, 15:09 UTC** (4 pts, 1 comment: "An actual product id want and use. Sad it was made for AI") · [github.com/ankushKun/internetaesthetics.com](https://github.com/ankushKun/internetaesthetics.com) (6★) · 168 styles, 770 references, 424 hand-screenshotted sites

**Type:** Tool (reference library + MCP server)

**What it is:** A reference library of 168 named visual styles — era, palette, motifs, and 770 real reference images with a stated **zero AI images** — plus 424 real sites and apps "screenshotted by hand and linked to whoever built them", a 22 MB in-browser classifier that guesses the style from any image without uploading it, and a free MCP server and skill that give an agent a style, its palette and its motifs to build in.

**What's good about it:** The curation is the product, and it is disciplined in a way "prompt libraries" are not. Each style carries its era and its lineage — Bauhaus 1919, City Pop 1974, Y2K Futurism "1997 to 2004 (CARI lists early 1990s to late 1990s)", Memphis-Milano, Corporate Memphis 2014, Gorpcore 2017, Dreamcore, Steampunk — so the agent gets art history instead of adjectives. Every reference is a photograph of the real thing, not a Midjourney approximation of it. The stated purpose is the correct one for this brief — "stop your agent making the same site twice"; the current failure mode is that a colleague's coffee and a calendar are the same site. The MCP tool is free, needs no key or sign-in, every tool is read-only except feedback, and the data shape is small: a JSON per aesthetic with hex palette and motifs, which a designer can lint or use as terms. The classifier is local (nothing gets uploaded), which is the right default.

**Pros:**
- Real references with provenance rather than generated ones — what a mood board is actually for; 770 images and 424 sites that link back to their builders.
- Historical framing (era, art-history category) gives the agent and the designer a shared vocabulary and teaches lineage instead of a style name.
- Free, keyless, read-only MCP plus a skill — trivial to query, easy to say no to if it misbehaves; JSON per style with hex palettes and motifs.
- A one-click "identify this style" classifier as the reverse path — useful when a client shows a screenshot and the question is "what is this called?"

**Cons:**
- The catalogue includes internet micro-aesthetics — Coquette, Clean Girl, Barbiecore, Gorpcore, Normcore — as style names. These are labels for moods, not systems, and "pick a style" is one step away from "pick a template".
- 168 styles is a lookup table, not art direction. Dropping a style name into a prompt produces a pastiche of the style, which is the same failure as slop with better research.
- The reference images are internet-sourced and mostly third-party; nothing here speaks to reuse rights for anything you publish, and the 424-site screenshots are recorded as "by hand" with no permission trail.
- 6★, one author, no independent verification of any entry's quality or of the classifier's accuracy.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The design-director risk is that a menu of 168 looks is the newest way to avoid having an idea — handed to an agent, "make it Y2K Futurism" yields a competent imitation of a genre, which is the thing we are trying to leave behind. But as a reference tool it is the opposite of slop: it is dates, real photographs and real sites, which is what Shareef's marketing copy and Sub-I materials are missing when they are written from memory. The correct use is lookup, not delegation — pull two or three references from it, in their own terms (Bauhaus, not "minimal"), and art-direct from those. On the Urology Unified Platform this stays out of the loop: the platform has its own system. On residency creative and client-style websites, a dated reference is worth more than a prompt. Watch for the catalogue to keep its curation standard, and for someone to check the classifier.

---

### sansgloss

**Link:** [github.com/xvibaan/sansgloss](https://github.com/xvibaan/sansgloss) · created **13 December 2026**, pushed 16 Dec · **1★** · MIT · Rust CLI + `SKILL.md` · [CATALOG.md](https://github.com/xvibaan/sansgloss/blob/main/CATALOG.md)

**Type:** Tool (Rust scanner + agent skill)

**What it is:** A Rust command-line scanner that reads a frontend's source for the tells that make a page look AI-generated — 90 catalogued across typography, colour, layout, components, spacing, motion, icons, copy, imagery, product UI and cross-page drift, of which 73 are "code-certain" (63 pattern rules plus 10 colour and absence checks) — graded P0/P1/P2 and judged by the **stack** (six or more distinct tells in one file reads as a template). With it: an agent skill that audits a page, plans a direction from the product's own world, rewrites and re-scans, plus ignore comments for deliberate choices.

**What's good about it:** It is the first thing this brief has seen to name the **second-order defaults** explicitly, and that list is worth the read on its own: "a cream background with a terracotta accent, near-black with one neon signal color, all-caps monospace labels, and features numbered 01 / 02 / 03." That is the look a careful designer reaches for when they have decided to be "less AI" — which is to say the next default. Its epistemology is also right: "A finding means 'a default nobody chose.' It is never proof that a model made the page"; "a clean scan is a floor, not a verdict"; the scanner reads code, not pixels, so hierarchy and spacing rhythm must be judged by eyes. The admin-panel profile is the one most relevant to a working tool: density and tables first, status in words, empty and error states that give a next step. And the `sansgloss-ignore` comments let a brand whose colour really is indigo record that decision in code so the rule stops firing — the right way to handle exceptions.

**Pros:**
- Names the second-order look precisely enough to check a stylesheet against, which almost nothing else does.
- Stack count plus severity is a usable metric: one hit is noise, six in a file is a template.
- Records deliberate choices in the code (ignore comments) rather than silently in someone's head, and a DESIGN.md contract to keep multi-page work from drifting.
- MIT, a compiled Rust binary, JSON output and an exit code for CI, plus absence checks that catch real craft gaps (no keyboard focus styles, motion ignoring `prefers-reduced-motion`).

**Cons:**
- 1★, one author, six days old, untested by anyone else; the 90-tell catalogue's curation has had no second reader.
- The heuristics flag **any** use of Inter as P0 (`T1`), any three-column grid, any popular icon set — so it would grade the platform's deliberately chosen face as slop. The README admits this; the fix is a comment in code, which is the same as nothing for an audit of someone else's work.
- Reads code only. Its P2 "craft gap" findings (flat spacing, the same fade-up on every section) are pattern matches, not judgments.
- Overlaps heavily with Design Slop Cop, the checker behind Slop Bench's public 1,100-page dataset, which has a test behind it and this does not; and it needs a Rust toolchain on first run.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** This is a mirror more than a tool, and Shareef should hold it up: the Urology Unified Platform's premium dark ground with a single accent is *exactly* the second-order default sansgloss describes — "near-black with one neon signal color" — which means the honest question is not whether it looks bespoke but whether the accent has a job and the dark has a reason that survive being asked. The same for the Big Reef Chapter Player's light theme: a cream ground with a warm accent is one step from the sentence in its catalogue. The highest-value use is reading CATALOG.md's second-order section as a checklist, plus adopting its language — "is this a default nobody chose?" — in review. Do not install it to grade the platform: a rule that scores Inter as slop cannot tell a decision from a default, and the report's own logic says the tell is a reason, not a font. Watch it for a second adopter and a published score; the day someone else runs it on a known site, it becomes useful.

---

### app-design-md

**Link:** [github.com/peredchicago/app-design-md](https://github.com/peredchicago/app-design-md) · site and demo: [peredchicago.github.io/app-design-md](https://peredchicago.github.io/app-design-md/) · created **17 December 2026**, pushed 18 Dec · **3★** · MIT (code; example screenshots excluded)

**Type:** Tool / Workflow

**What it is:** A Python CLI (with a Claude Code plugin) that measures a mobile app's design system from screenshots or a screen recording — colours, sizes, spacing, radii, shadows — and writes out ready-to-paste tokens and theme files for SwiftUI, Jetpack Compose, React Native, CSS and Tailwind (plus W3C DTCG tokens), a DESIGN.md with a WCAG contrast table and component specs, a specimen rebuilt from the tokens alone, and a preview where clicking a value shows the pixel box it was read from. **Offline, no AI, no API key.**

**What's good about it:** Provenance is the whole design, and it holds to it: "every colour, size, spacing and radius is measured on the pixels and keeps the box it came from"; "what the pixels cannot tell is written `not measured`, never guessed." It then benchmarks itself against a source of truth — GitHub's own Primer v11.10.1 tokens — and reports **11 of 12 colours within ΔE2000 2, 5 of 5 spacing within 1 px**, and names the miss (dark `bgColor-muted`, `#151B23`, measured as a third surface). It also checks a rival hand-written reference library against the pixels and finds it wrong by ΔE 4–12 (Airbnb's body text `#484848` against a measured `#222222`), which is a quietly devastating argument for measurement. Fidelity is reported per screen (Mastodon 99.5, Airbnb 97.4, GitHub 94.8, Spotify 94.7) with the honest note that colour and coverage are high by construction and geometry is the informative column. Its limits list is the best in this brief: the font family cannot be read from pixels, weight is an estimate, letter spacing and motion are not measured, bars over photos are rejected with the photo, video color subsampling moves the accent by ΔE 1.5.

**Pros:**
- Measurement with a source box for every value, and "not measured" rather than a plausible number — the discipline this brief keeps asking for.
- Benchmarked against real published tokens (Primer) with the miss named, and against hand-written design files that turned out to be wrong.
- Output is usable in a codebase (CSS variables with `prefers-color-scheme`, Tailwind preset, DTCG, SwiftUI/Compose themes), not a screenshot of a Figma file.
- No app access needed — screenshots or a recording only; and it runs locally with no model.

**Cons:**
- No AI and no web-app depth: HTML/CSS are only handled as mobile web, so it tells you nothing about the platform, and it is not a design tool — it is a measuring instrument.
- 3★, one author, two days old, and the nine examples are its own picks; the Primer bench is a single reference.
- The parts a designer most wants (which surface is which, what kind of component this is) are inferred from shape and *labelled as inferred* — useful, but the accuracy depend on naming.
- A long limitations list means a client deliverable that looks definitive needs the designer to read the caveats first; also the licence is NOASSERTION with example screenshots excluded.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The premium client-style websites Shareef wants to produce begin with a reference: a client sends three sites they love, and the usual result is a hand-waved "like this but ours". This converts those screenshots into a measured palette, type scale, spacing and radii, with a receipt for every number — and it does the same for the Urology Unified Platform, whose dark palette contrast is a compliance question as much as an aesthetic one (the WCAG contrast table comes out as part of DESIGN.md). It is not the AI part of the stack; it is the "know what you are looking at" part, which is what makes the AI part safe. Watch it for a web/app profile and for someone else's benchmark, and in the meantime read its `docs/BENCH.md` as a lesson in how to report a measurement honestly.

---

### Community Sans

**Link:** [clementrog.com/font](https://clementrog.com/font) · [HN post](https://news.ycombinator.com/item?id=50952529) **18 December 2026, 15:12 UTC** (2 pts) · out **1 January 2027** · Open Font License · 242 drawings so far

**Type:** Idea

**What it is:** A free typeface by Clément Rog in which every letterform is the average of everyone who drew it. Contributors draw a letter on their phone — 242 drawings at the time of writing — and the glyph the typeface ships is the averaged shape of all of them. Released 1 January 2027 under the Open Font License.

**What's good about it:** It is this brief's thesis made into an object. The newest AI aesthetic is the average of everything, and here is a typeface whose letters are literally the average of the people who drew them — a clean, one-sentence demonstration that what averaging produces is legibility without a voice. It also does the things premium type projects do: a name, a date, an open licence, one recruitment gesture ("draw one on your phone"), and a single strong idea. As a talking point in a critique — internally or with a client — it is far more concrete than a slide saying "AI looks generic": all you need is one image and the sentence "this face is the average of 242 people, and that is why it has nothing to say." There is a real design history behind it too — the average letterform is an old type-class exercise, and the "uppercase/lowercase" videos it evokes are the same lesson.

**Pros:**
- An idea you can state in one line and show in one image — rare in a week of tools.
- Participation over generation: ordinary people drawing, not a prompt library; the method is the opposite of a model.
- Released under the Open Font License and dated — usable in real work and citable.
- Design-history literate, and a neat counterweight to the platform's Inter question: this is what a face looks like when nobody chose.

**Cons:**
- An averaged glyph is, by construction, a typeface with no authorship — that is the point, and it is also the limit: a display face that reads as rounded neutral is the same "no decision" it critiques.
- 242 drawings is a small sample for a full family; weights, glyph coverage, kerning, accents and italic are all unknown at this stage.
- No public detail yet on the averaging method (per-stroke, per-pixel, outline interpolation) or the licensing of individual drawings.
- Drawn on a phone means a bitmap or finger-trace pipeline — the outline quality is an open question.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Not a face to set the residency program in — the program's type needs a decision and a reason — but a genuinely useful piece of criticism that happens to be a font. Its right home is the Sub-I welcome materials and marketing, where the argument is frequently "should we use AI to make this look designed?" and the answer can be shown rather than argued: averaging people makes a face nobody chose; choosing a face, a measure and a rag is what makes it look authored. Watch for the 1 January release and the specimen; if the averaging is done well it will also be an elegant demonstration of why a designer's job is the decision, not the average. And there is a small participation benefit — contributing a letter is a nice thing to put in front of residents, if the program wants a reason to talk about design.

---

## Slop Radar

- **The second-order slop look.** sansgloss names it exactly: cream plus terracotta, near-black plus one neon signal, all-caps monospace labels, features numbered 01 / 02 / 03. Escaping the purple gradient by jumping to the next recognisable set is still a default — the platform's premium dark with a single accent sits one step from it, so write the reason down.
- **Paste-and-forward.** "I don't want your Claude output" topped HN at **1,896 points on 16 Dec** — the complaint is not AI text but someone else's unreviewed output arriving as work, and the top comment supplies the designer's version of the ethic: we all wear underwear, we don't flash it at each other. The design equivalent is sending a generated page or screenshot with no stated judgment.
- **A skill for everything, a test for almost nothing.** Another week of design skills (social-media-ad-design, lamsaya, social-post-polish), and the one that published a blind benchmark reported **idea scores flat** against no skill. Measurement is now the only differentiator a skill can claim.
- **"Make it look less AI."** The anti-slop linter industry (sansgloss, unslop-design, avoid-ai-design) is filling up with rules that score Inter as P0 and any three-column grid as a tell. A pattern is not a tell; an unchosen default is. If a rule can't tell a decision from a default, it is only another checklist.

## Overall Assessment

The craft conversation this week moved into the last two percent, and it moved there with instruments. A rag tool with hard limits, a colour scanner that names the look *after* slop, a screenshot-to-tokens measurer with a receipt for every value, a blind ad test that publishes its losses — four of the six items here exist to make a small, checkable claim about typography or colour and then let you verify it. That is the direction: what separates premium work now is not more generation but the things generation never does — a rag set line by line, a contrast ratio measured and written down, a decision recorded in the code so the rule stops firing. The other half of the week was a reminder of the cost of skipping judgment: the most-read design-adjacent post in seven days was an angry man with 1,896 points saying he never wants to be sent someone's unreviewed output again. For Shareef, the single highest-leverage move this week is small and typographic: take the Sub-I welcome letter — the longest piece of public prose the program owns — and set its rag with Good Rag's rules, by hand or with the skill, then look at it at 390 px. It costs twenty minutes, it is the cheapest visible proof of care in any document, and it is the one part of typesetting that no model will do for him.
