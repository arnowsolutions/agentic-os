# AI Design Intel — December 16, 2026

Sources scanned: X (**available, index stale** — two `site:x.com` phrasings plus two keyword searches; every status ID decoded against the snowflake epoch: @Av1dlive **15 Feb**, @alex_prompter **12 Jan**, @details_with_ai **5 Apr**, @AndrewBolis **29 Nov**, @MasterDotDev **25 Nov**, @Replit **7 Dec**. **Zero results inside the window**; X again supplies vocabulary — "designs that look like they came from a system" — not items). Reddit (**all six subs blocked** — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion`, `FigmaDesign` each returned HTML rather than JSON to one polite request (`JSONDecodeError`); the `web_search` fallback surfaced only the standing threads: "Claude Design won't kill Designers, but a System might" (with the 14 Dec standalone-site closure) and "How do you recognize AI graphic design?" — none in-window, no items). HN (**Algolia `search_by_date` with a hard `created_at_i > 1765152000` (8 Dec) filter across ten queries** — `AI design`, `generative design`, `typography`, `font`, `design tool`, `branding`, `logo`, `motion design`, `identity design`, `Figma`; ~150 stories read). GitHub (**REST `created:>2026-12-09` on `ai design`, `generative-art`, `design-tools`, `typography`, `figma`, `image-generation`, `font`; the second batch hit the unauthenticated search rate limit and was retried after a pause — the `design-tools`/`typography`/`font` queries are still an overwhelming majority counterfeit installers: "Autodesk Civil 3D 2026", "Ansys Icepak", "Synopsys Design Compiler", "FontLab 8", "High Logic Font Creator", all at 130★+, discarded on sight**). Google News (**five RSS queries filtered to 9–16 Dec: `AI design tool`, `graphic design AI`, `brand identity AI`, `typography font design`, `design studio AI workflow`**). Plus direct feeds: **Brand New, Creative Boom, Design Week, The Brand Identity, Abduzeedo, Figma release notes and blog, Mixfont blog, Studio zur Strassen, freeyork**. Candidates considered: **61** after stripping stale, counterfeit, sponsored and already-judged. Passed the bar: **8**.

**Previously judged and deliberately not re-run:** "Machines have no fear" (Nisenbaum), Basel city brand (MADE Identity), Figma "Prototype with more creative control", Ferrule, Monofy, Cherrypick, Content Architecture — Edoardo Lunardi, Soularsol (15 Dec); design-hillclimb, Inkset, Sans AI, Yehor Herasymenko '26, Yogi Suria — One Thread, Fontsketch, Nature News & Views Style, Dentally (14 Dec); LLM UI Smells, Ramp "Solar System", Daniel Reeve, No Slop UI, Ethiack, Fine Acts, Griflan Labs, App Craft Pro (13 Dec); Riotters × Aevion, Color Schemer Desktop Studio, Twistly, OpenShanshui, Nothing Ear, 205TF Clarenville, OpenType → Unicode, Motion Skills (12 Dec).

**Screened and dropped:** **TaishoDS Core** (19pt on HN 21 Nov — excellent contrast-as-a-gate colour engine, but the article is 20 Nov and v0.17 is 23 Nov, three weeks out; and its contrast-gate argument is already well represented by Ferrule, judged 15 Dec); **Tegaki** handwriting-animation library (Show HN was 1 Oct, repo created 28 Mar, last push 5 Nov — lovely stroke-order work, five weeks cold); **Motion Design with CSS Anchors** (Preethi Sam, 25 Nov — 21 days out); **Bernard — OUTSIDE/IN by Studio Loutsis** (Abduzeedo 15 Dec and lovely 12-part roster grid in Dédale, but the Brand Identity case study is dated **25 March 2026** — an eight-month-old project resurfacing); **Claude Design standalone closing 14 Dec** (real event, three-week-old third-party blog is the main coverage, and the design consequence is packaging, not craft — the r/graphic_design thread's title "won't kill designers, but a system might" is better than the news); **"Growing List of AI Tools May Bring a New Age of Secrecy"** (Electronic Design, 15 Dec in search index — URL 404s, only a headline); **Avengers: Doomsday font tutorials** (Creative Bloq 14 Dec / freeyork 16 Dec — movie-title lettering, noted in Slop Radar); **Guaba by Constança Soromenho Studio** and **Starforge/Guaba Brand New entries** — Starforge promoted below, Guaba paywalled beyond tags (`wordmark`, `waves`, `beach`, `sunglasses`) with no independent description available; **"The 50 fonts that will shape design in 2027"** (Creative Boom 7 Dec — out of window, already judged as a genre); **Canva/Adobe/Figma model-swap stories**, **`maobao-ai/banana3-3d-poster`** (203★, 11 Dec) and **`ZSeven-W/craft-flow`** (114★, 14 Dec) — pipelines, both in Slop Radar; **`GGX332/answer-typography`** (4★), **`pansrokaofficial/design-pragmatizer`** (4★, 16 Dec — four stars, one day, no evidence), **`Gaya5322/layoutlint`** (2★, 16 Dec — a Figma grid linter, held for a later brief).

## Executive Summary

| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Readout | Tool / Technique | ✅ Adopt it | A variable font where `72%` is its own bar gauge — real Inter outlines, OFL, zero JS, the value stays selectable text |
| Starforge — Studio zur Strassen | Work | 👀 Watch it | The grid is derived from the SF monogram's geometry and the yellow from the actual reactor glow — a method you can copy without copying the mark |
| Figma agent — nine updates | Tool | 👀 Watch it | File memory, video briefs and motion-variable prototypes are real craft gains; one-prompt "glass effects" is the slop magnet |
| Unlimited SVG Bench | Technique | 👀 Watch it | 22,796 checks on whether an AI redraw has the right number of windows — the first credible eval for editable vector output |
| Artista — "A pelican riding a bicycle" | Technique | 👀 Watch it | 1,100 model calls, 165 editable SVGs, an evolutionary tree with direction and combination nodes — and an honest admission that the critic has no taste |
| Kettle's Yard at 70 — DNCO | Work | 👀 Watch it | Circles chosen because of the collection, a dotted 70 that crops and debosses, three palettes tied to the actual 2027 exhibition programme |
| "I asked AI to design a logo for my cafe" | Idea | 👀 Watch it | A receipt, not an opinion: two frontier models, a $10 Upwork designer who used AI icons anyway, and a real agency's Café Slo system |
| Mixfont — generating a Chinese font | Tool | ❌ Skip it | 3,500 glyphs against a professional 40,000 is a coverage subset wearing the word "font"; no evaluation, no licensing terms |

---

### Readout

**Link:** [tomcreighton.github.io/readout](https://tomcreighton.github.io/readout/) · [github.com/tomcreighton/readout](https://github.com/tomcreighton/readout) · created **14 December 2026**, pushed 15 Dec · **11★** · OFL 1.1 · 4pt on HN 16 Dec
**Type:** Tool / Technique

**What it is:** A variable font for inline data displays. With `calt` on by default, values and fractions you type as ordinary text — `72%`, `33%`, `3/8`, `4/5` — render as bar gauges; stylistic sets `ss01`, `ss02`, `ss03` switch the same characters to ring, pie or battery; `wght` runs 100–900. The text glyphs are derived from Inter (Latin subset, vendored with its licence), and the underlying characters stay real DOM text.

**What's good about it:** It puts the micro-chart inside the typeface instead of beside the number. A completion column stops being a number plus a chart widget plus layout plus a tooltip; it becomes a `<span>`, and the glyphs are Inter's, so it drops into an Inter system without introducing a second typographic voice. The four display modes are OpenType features, not themes — meaning the choice is captured as a rule per role (bar for progress, ring for a single ratio, battery for a bounded level), which is exactly the kind of controlled, repeatable decision that separates systems from decoration. It ships with HarfBuzz shaping regression tests and an OFL licence with no attribution trap. For accessibility the number is still a number: selectable, searchable, readable to a screen reader, unlike an SVG gauge whose label has to be bolted back on.

**Pros:**
- Zero JavaScript and zero chart library: `<p>Upload progress <span class="readout">72%</span></p>` is the whole implementation; browsers that ignore the features simply show the number.
- Inter-derived outlines + OFL 1.1 — matches the Urology Unified Platform's existing Inter and single-accent palette, no new type voice, no licence question.
- The gauge is a font feature, so it inherits weight, size, colour and contrast from the cell it sits in; dark mode is free.
- The original value is preserved and legible — copy/paste, find-in-page and screen readers all see "88%", not a painted rectangle.

**Cons:**
- Two days old, 11 stars, one author, shaping tests only. There is no evidence yet on Safari, Firefox, PDF export, email clients or truncation in dense tables.
- A bar inside a table cell is still an unlabelled chart: it encodes proportion but has no axis and no scale, and a `3/8` fraction and an `88%` look equally like "mostly full" without units.
- The four styles compete with the table's own grid; a bar at text height in 13px rows can read as a progress stripe rather than a value, and having ring, pie and battery available is an invitation to decorate.
- No 1000-step or partial states, and `calt` being on by default means any percentage anywhere in the product changes appearance the moment the font is applied — it needs scoping from day one.

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** This is the rare find that solves a live problem on the Urology Unified Platform without adding furniture. Completion percentages, evaluation progress and case-count fractions currently live as plain numerals, and the instinct on most teams is to reach for a chart library, which then adds panels, tooltips, colour and a small piece of JavaScript to something that should be one cell in a table. Readout makes the number its own gauge in Inter's voice, on a dark surface, in the single accent teal, with the value still selectable and still readable to a screen reader — that is typographic discipline applied to data, and it is the opposite of the "AI look": no gradient, no glass, no chrome, just a feature file doing the designing. Adopt it deliberately and narrowly: pilot it in one admin completion column, write a one-line house rule (bars for 0–100% progress only, never for counts, one gauge style per view, gauge colour inherits the accent and never a traffic-light palette), and check it at 12–14px on dark before it touches anything a resident sees. If it survives that, it becomes the platform's data voice; if it becomes decorative, retire it fast.

---

### Starforge — Studio zur Strassen

**Link:** [The Brand Identity — "How Studio zur Strassen built a pitch-ready brand for a fusion start-up"](https://the-brandidentity.com/project/how-studio-zur-strassen-built-a-pitch-ready-brand-for-a-fusion-start-up) (**14 December 2026**) · [Brand New — "May the Forge be With You"](https://www.underconsideration.com/brandnew/archives/new_logo_and_identity_for_starforge_by_studio_zur_strassen.php) (15 Dec, Noted) · [studiozurstrassen.com](https://studiozurstrassen.com/)
**Type:** Work

**What it is:** A pre-seed identity, narrative and pitch deck for Starforge, a Munich fusion-energy company founded in March 2026 by Dr. Ana Koller and Jonathan Janssen that plans to mass-produce small modular reactors. Studio zur Strassen built the mark from the letters S and F made of the same modular parts, so that the negative space between them reads as two particles colliding, merging and releasing energy — and as a four-point star. That mark's geometry became the grid that now drives every layout, icon and bespoke numeral, including wayfinding.

**What's good about it:** Three rules are visible and repeatable. First, **the grid is derived from the mark** — not chosen from a menu; because the product is modular, the brand is modular, and the claim is demonstrated rather than stated. Second, **the colour is sourced from a verifiable fact**: the studio learned the glow inside a reactor is nearer yellow than the usual orange-purple, and built the palette on yellow — "a colour that felt unexpected and broke the pattern of an otherwise industrial palette." Third, **the category's default imagery is refused**: "the identity stays away from glowing plasma imagery and looks like an industrial company," and, on mixing realistic and abstract assets, "we didn't want to pretend something exists that doesn't yet: a working reactor." The typography is borrowed from the founders' own early technical drawings — thin strokes, constructed letterforms — which is design-history awareness aimed at the specific client, not at a moodboard. As a bonus it is a complete pre-seed package (narrative, identity, deck, motion by Alistair Ramage and Jake Greenwood), which is exactly the deliverable shape of the work Shareef gets asked for.

**Pros:**
- One idea propagates: mark → grid → layouts → icons → custom numerals → wayfinding, with the negative-space collision doing double duty as the four-point star of the name.
- Colour justified by a physical fact rather than a trend, and a deliberate yellow in an industry that defaults to blue or plasma-purple.
- Honest restraint about what the company is: no reactor renders, no glowing plasma, no fake product photography.
- Explicitly modular — a brand system that mirrors a manufacturing thesis, so every new part (website, employer brand, next funding round) has a place to go.

**Cons:**
- It launched before the company has a product, so the system has never been stress-tested in the wild; the studio's own next steps (website, hiring, more rounds) are the real test.
- "Two letters colliding in negative space to form a star" is a well-worn tech-mark move (the spark/four-point star cluster is crowded), and the story is told largely in the studio's own voice.
- A yellow-led industrial palette is contrast-fragile on white and on signage — nothing published yet shows how it survives large physical applications.
- Brand New's review is subscription-gated, so there is no independent critique of the craft, only the studio's case study and the write-up.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** You cannot use someone else's identity, but you can adopt the three rules this week. For the Urology program's marketing and Sub-I materials the category defaults are already visible in the wild — blue gradients, DNA helixes, a kidney outline used as a swoosh, stock stethoscope photography — and Starforge shows the alternative: pick a fact you can verify (the OR's actual scrub teal, the literal number of residents, the shape of the call calendar), derive a mark from that fact, then let the mark's geometry dictate the grid so the whole system is one decision instead of twenty. The refusal is the most useful part: saying out loud what you will not use is how a program stops looking like a template and starts looking art-directed. Watch it until the company ships the website and signage, because that is where a grid derived from a mark either holds or collapses; meanwhile put the rule into the next Big Reef or program identity brief, and do not copy the star.

---

### Figma agent — nine updates

**Link:** [Figma blog — "9 updates that change how you work with the Figma agent"](https://www.figma.com/blog/9-figma-agent-updates/) (**15 December 2026**) · [Figma release notes](https://www.figma.com/release-notes/) (15 Dec)
**Type:** Tool

**What it is:** Nine additions to the Figma agent, some live now and some rolling out over the coming weeks: per-file **memory** for preferences and decisions; **video attachments** (MP4, frames and audio parsed, usable as a Motion reference); **@Figma in comment threads** to act on a design crit; a **model and effort picker** (OpenAI and Anthropic models today) to trade quality against AI credit; **community skill and plugin search**; **frame-to-prototype** conversion that can also create motion variables for duration, easing and delay; **glass effects** with frosting and refraction sliders; **prompt queuing**; and **importing skills** from other agents (Codex, Claude Code) through the MCP server, with a 65K size limit.

**What's good about it:** The craft-relevant updates are not the flashy ones. Per-file memory lets a house rule be stated once — "grayscale base, teal as the only saturated accent, Inter, 8px spacing" — and carried across chats, which is the difference between an agent that needs re-briefing and one that behaves like a junior who has read the brand book. The frame-to-prototype feature now writes **motion variables** (duration, easing, delay) rather than hard-coded transitions — that is the motion-token idea from the 14 Dec prototype release finally becoming something you can name and reuse, which matters for the Chapter Player's transitions and any UI motion system. Video attachments as a Motion reference means an art director can shoot a phone clip of the real intent instead of writing "ease-out, slower, less bounce" in a prompt. And importing skills via MCP means the design skills already living in the user's own agent set — Ferrule, design-hillclimb, house checkers — are no longer trapped in the terminal.

**Pros:**
- Memory + model/effort control + prompt queuing turn the agent from a one-shot generator into a supervised process with explicit constraints and cost.
- Motion variables and easing/timing adjustment are genuine craft levers — a design decision that survives into the file.
- Skill import over MCP plus community skill search is where discipline actually travels: the rules become an asset in the file rather than a note in someone's head.
- `@Figma` in comments can read a critique thread and act on it, which is closer to how studio review actually works than a prompt box.

**Cons:**
- **Glass effects are a one-prompt slop generator.** Frosting and refraction on interface controls are a material that needs a reason; offered as an agent verb, they will become the default 2026 texture, exactly like the blurred gradient card before it.
- Memory is scoped to a single file and is still rolling out; the model picker raises a new record-keeping question (which model made this decision?) that no design file currently answers.
- Nine features at once is a feature-dump cadence; past releases show most of these get used once and abandoned.
- Figma is the only source for the claims — no independent test of memory reliability, or of whether "adjust easing" produces anything a motion designer would ship.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Figma's agent is now good enough to be part of the workflow and not good enough to be trusted with taste, which is the normal state of these tools in December 2026. The right response is a discipline, not an adoption: use memory to store house rules (dark surface #1a1a20, single teal accent, Inter, no gradients), use the effort picker for exploration versus mechanical edits, use motion variables instead of hand-tuned transitions so the Chapter Player's timings are a token rather than a one-off, and **keep glass effects off by default** — a glass toolbar is not wrong, but on a dark premium medical UI it is the fastest route to looking like every template. The comment-thread agent is the one to trial first on a real design crit, because it answers the only question that matters about agentic design tooling: does it reduce the distance between feedback and the file, or does it just produce more options to review?

---

### Unlimited SVG Bench

**Link:** [github.com/ernie-research/Unlimited-SVG-Bench](https://github.com/ernie-research/Unlimited-SVG-Bench) · dataset: [huggingface.co/datasets/ernie-research/Unlimited-SVG-Bench](https://huggingface.co/datasets/ernie-research/Unlimited-SVG-Bench) · [technical report, arXiv:2612.24780](https://arxiv.org/abs/2612.24780) · announced **13–16 December 2026**
**Type:** Technique (evaluation)

**What it is:** A benchmark from Baidu's ERNIE research for image-to-SVG generation: 500 reference images (425 real, 75 generated) across 15 categories, each with its own visual checks — how many windows on a building, which direction the arrows point in a diagram. 43,136 checks exist, 22,796 contribute to the score; five judge models evaluate each image; points split 50 for visual checks, 25 for LPIPS and 25 for PSNR. Invalid SVGs and render failures score zero.

**What's good about it:** It scores **fidelity to the reference** instead of "does it look nice", which is the only part of design quality a benchmark can honestly hold. The published results are diagnostic rather than a leaderboard: GPT-6.2-Astra leads at 77.67 and Gemini-4-Carbon is second at 76.39, but the pass-rate table shows *layout* passing at 93.4% while *attributes* pass at 79.2% — meaning the models produce a plausible composition with the wrong number of windows, the wrong arrow directions. That is a precise, measured description of slop: correct at a glance, wrong on inspection. Category scores also tell a designer something useful: "Icons and logos" is the best-performing category (GPT 89.20) and "Diagrams" 93.51, while complex scenes and nature sit around 65–73 — the editable-vector promise is nearest for marks, icons and diagrams, and furthest for illustration. And per-dimension breakdowns let you decide *where* in a pipeline to trust SVG output.

**Pros:**
- Measures what a designer would check — window counts, arrow directions, relations — with per-image rubrics, not a single aesthetic score.
- Hard failure for invalid SVG and render errors, so sloppy output is not averaged away.
- Reports confidence intervals and per-dimension pass rates (attributes, layout, relations, scene, actions), which exposes the "plausible but wrong" failure mode.
- Icons/logos and diagrams scoring highest gives a concrete, evidence-based answer to "where can we use this today?"

**Cons:**
- It measures faithful redraw of a supplied picture, which is reproduction, not design — nothing here scores composition, hierarchy, typography or restraint.
- Category samples relevant to designers are tiny: 9 icon/logo images and 6 word-art images out of 500.
- Third place is the researchers' own model (Unlimited-SVG, 68.59); the judging harness uses five judge models, three of which also appear as competitors.
- A 90/100 redraw still has the wrong arrow count in the wrong place; the benchmark's own examples show high scores on visibly imperfect results.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Shareef's surfaces include SVG icon sets — the Unified Platform's icon system, the Chapter Player's chrome — and the question "can we let an agent touch these" has so far been answered by vibe check. This benchmark is the first thing that turns that into a measurable gate: a pipeline that redraws an icon must hit attribute-accuracy and relation-accuracy thresholds before a human ever sees it, and the per-dimension table tells you exactly which failures (attributes, not layout) to catch. It is not a design-quality measure and should not be sold internally as one — a high score means "the redraw is faithful", not "the icon is good"; the 9-image icon sample is too small to support a policy on its own. Sit with it, run the harness against a handful of our own icons, and treat the attribute pass rate as the number that decides whether generated SVG goes into a review queue or straight into the repository.

---

### Artista — "A pelican riding a bicycle"

**Link:** [artista.ai/blog/a-pelican-riding-a-bicycle](https://artista.ai/blog/a-pelican-riding-a-bicycle/) · **14 December 2026** · by Jaime Cervantes · session album linked in the post ([artista.ai/album/...](https://artista.ai/album/93efa967-c0c6-44de-b1f9-6fd81e909954))
**Type:** Technique

**What it is:** Simon Willison's "a pelican riding a bicycle" prompt — an informal single-shot SVG benchmark — used as the seed for a long-horizon design exploration: more than 1,100 model calls produced 165 designs, all editable SVGs with semantic layers. The session ran parallel design loops, rendered intermediate results, refined them, branched into new conceptual directions, combined earlier results and pruned with a critic-in-the-loop; the whole thing is shown as an evolutionary tree where blue squares are new directions and green circles are combinations.

**What's good about it:** The tree is the idea, not the posters. It gives each visual direction a lineage — this one is a branch off the Bauhaus still life, that one is a recombination of the WPA silkscreen and the Polish film poster — which is an audit trail of art direction rather than a feed of variants. Outputs are editable SVG with semantic layers, so a chosen direction can be taken into Illustrator or code instead of being a PNG that has to be redrawn. And the author's own conclusion is the most honest sentence published this week about agentic design: "when it comes to creative, unprovable tasks like design, art, poetry, or humor, LLMs still struggle with taste (so far)" — the critic is the weak component, and he says so.

**Pros:**
- Records exploration as a tree with directions and combinations, so "where did this come from" is answerable — a real file-management idea for any team running agent-driven variants.
- Editable SVG with semantic layers rather than bitmaps, which keeps the work usable past the exploration stage.
- Exemplary transparency: 165 designs, 1,100 calls, the full tree and album published, and a reproducible path (`Ultra run` with your own API keys).
- The critic-in-the-loop is used to prune, not to approve — a sensible division of labour.

**Cons:**
- 1,100 model calls for one picture is not a workflow for a weekly social post or a Sub-I welcome card; cost and latency are invisible in the post.
- The 165 directions are mostly historical style remixes — neon sign, Bauhaus, Art Deco, pop-art comic, 1960s psychedelic, 8-bit, Polish gouache, synthwave — one per recognised genre. Style enumeration is a moodboard machine, not art direction.
- "A pelican riding a bicycle" has no client, no constraint, no copy and no grid; the poster's charm is doing a lot of the work.
- The critic that prunes also can't judge taste by the author's own admission, so the selection pressure is weakest exactly where quality is decided.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** This is the honest shape of the frontier: lots of genuinely good exploration, an editable output format, a visible lineage — and no taste at the end. What is worth stealing is not the volume but the bookkeeping: keep a direction-and-combination tree for any generative exploration, prune hard with a critic, and produce vector output so the chosen thing survives. For the residency's marketing and social creative that could mean twenty directions for a single campaign line rather than 165, each one a deliberate branch (photographic, illustrated, typographic) instead of a tour of historical styles; for Sub-I welcome materials the same discipline says pick one system and stay in it. Note the direct overlap with design-hillclimb (judged 14 Dec): hillclimb makes a council of models judge a screen, this makes a tree of directions — both are the same move toward *controlled* generation, and the combination is the thing to watch. Skip the pelican, keep the tree.

---

### Kettle's Yard at 70 — DNCO

**Link:** [Creative Boom — "Come in and sit down: DNCO delivers a welcoming identity for Kettle's Yard at 70"](https://www.creativeboom.com/news/come-in-and-sit-down-dnco-delivers-a-welcoming-identity-for-kettles-yard-at-70/) · **16 December 2026** · Katy Angus, design director at DNCO · [dnco.com](https://dnco.com/)
**Type:** Work

**What it is:** A celebratory sub-brand for the 70th anniversary year of Kettle's Yard, the University of Cambridge house-gallery created by Jim Ede. DNCO ran in-person workshops with the gallery team and community members, chose circles because circular objects are present throughout the house, built an "expressive 70" made of dots that can be cropped, debossed, die-cut or animated, and took the palette from the three exhibitions in the 2027 programme.

**What's good about it:** The reported reasoning is unusually concrete for an anniversary project. The team considered handwriting and collaged objects from the collection and rejected them because "they didn't feel as unified visually or offer as much flexibility" — a stated decision with a criterion. The Spiral of Stones, Jim Ede's arrangement of round pebbles, "directly shaped how the logo reveals itself in motion", so the motion has a source rather than a style; the brief was "slow reveals and subtle rotations" to keep the calm of the house. The colour palette is borrowed from real programme: Christopher Wood's *In Love* (lilac with deep navy), Mona Hatoum's *So Much I Want to Say* (coral with oxblood), Miró's *Circus* (sky blue with forest green), with light/dark pairings to vary across the year. And the studio articulates the sub-brand's job properly: experimental because it lasts a year, careful not to change the core brand.

**Pros:**
- One motif (the circle) earns its place from the collection, then carries the whole system: dot 70, perforated hang tags, window vinyls, posters that crop the numeral off the edge.
- Palette and pairing rules come from the actual 2027 exhibition calendar, not a colour-trend deck — and the pairings can be reassigned across the year.
- Motion is tied to a specific object in the house, and described as slow reveals and subtle rotations rather than animation for its own sake.
- The process (workshops, collages, archive digging) is visible and matches the brand's "sit on the furniture" ethos — an example of art direction as research.

**Cons:**
- Dots and an expressive anniversary numeral are well-trodden devices; the distinctiveness is carried mostly by the photography and the motion.
- Three exhibition-derived palettes means three systems; without strict assignment rules, staff will mix coral/oxblood with sky blue/forest green and the system goes soft.
- The most interesting behaviour is in motion and die-cut; the flat print applications in the coverage look like the weakest part.
- It is a one-year sub-brand, so its lessons are about motif selection and motion, not about building something that lasts.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** For the residency program's own anniversary and season materials, this is a good example of how to add a note to an identity without redesigning it: pick one motif that belongs to the place (for us, not circles — something from the hospital or the OR), give it one simple rule that scales from a 40mm badge to a wall, and make one element "expressive" so the rest can stay quiet. The trap it also demonstrates is the one to avoid: if the system's charisma lives entirely in motion and print finishes, then every static asset — a PDF schedule, an email header, a slide — falls back to being generic, which is where Shareef's program materials spend most of their life. Watch it for the motif-selection argument and the palette-from-programme idea, and note the discipline it took to reject two good ideas (handwriting, collage) in writing.

---

### "I asked AI to design a logo for my cafe"

**Link:** [kumailht.com — "I asked AI to design a logo for my cafe"](https://kumailht.com/i-asked-ai-to-design-a-logo-for-my-cafe/) · **14 December 2026** · 1pt on HN 16 Dec
**Type:** Idea

**What it is:** A short, image-led test: a fictional cafe, "Jam Coffee", briefed to Claude (Opus 5.5 Extra), ChatGPT (Astra 6.2 Ultra) and a designer on Upwork with a $10 cap — plus a comparison to LOKI's actual branding for Café Slo in Vancouver. The conclusion: the AI logos "don't really pass as real logos for a cafe", the $10 Upwork logo turned out to use AI icons the designer had searched for, and the real agency's work is what a competitive cafe actually needs.

**What's good about it:** It is a receipt rather than an opinion. The screenshots are side by side in the same brief, and the Upwork detail is the observation most takes miss: cheap human labour is now itself a mix of human judgement and AI assets, so "human vs machine" was never the clean line. The agency example — LOKI's Café Slo, shown across cups, signage and environment — is the useful comparison because it shows the deliverable is a system, not a mark. And the phrase "frontier commerce" (versus "frontier AI") is the right vocabulary for the bar: not whether a model can produce a logo-shaped image, but whether it survives being printed on a cup and judged by customers.

**Pros:**
- Same brief, four outputs, images included — usable as an exhibit in a client or faculty conversation without rewriting the argument.
- Names the real dividing line (system and context, not pixels) and demonstrates it with an agency case study.
- The Upwork nuance is honest and current: the $10 designer's logo contains AI icons.
- "Frontier commerce" gives a memorable test for any AI-assisted output before it ships.

**Cons:**
- n=1, single prompt, no iteration, no art direction applied to the models — it tests one-shot prompting, not supervised AI-assisted design; a designer who iterated with a model could do far better than what is shown.
- The logos are judged from small images; no lockups, typography, colour system or application is shown for the AI outputs, so the comparison is not like-for-like.
- Author is a developer, and the piece asserts "AI cannot do logo design" from a single fictional brief.
- No cost or time comparison against a properly art-directed AI workflow, which is the thing that would actually be managed in a studio.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Shareef regularly has to explain to faculty and stakeholders why a slide made in an AI tool and a designed piece are not the same object, and this post does that job in ninety seconds with pictures and no jargon — exactly the register the program's non-designer audience responds to. The limit is equally worth holding onto: it proves one-shot prompting fails, not that AI cannot assist branding, and the residency's own workflow is supervised. Use it as a conversation piece with the program's leadership and as a reminder for internal work — if an AI output has not been through a system (grid, type, colour rule, application), it has not been designed; the "frontier commerce" test is the sentence to keep. Do not cite it as proof that AI cannot design; cite it as proof that a brief without art direction gets an average answer.

---

### Mixfont — generating a Chinese font

**Link:** [mixfont.com/blog/what-it-takes-to-generate-a-chinese-font](https://www.mixfont.com/blog/what-it-takes-to-generate-a-chinese-font) · **15 December 2026** · Eric Lu, Mixfont
**Type:** Tool

**What it is:** Mixfont's release of Chinese font generation: from a single image or prompt it produces an editable, supposedly production-ready TTF covering a 3,500-character set (framed as roughly 98% of everyday usage), with training notes about cross-character consistency and a roadmap toward Korean, Cyrillic and Japanese.

**What's good about it:** The post is honest about the arithmetic that makes CJK type hard: a Latin alphabet is 52 glyphs, a professional CJK typeface is 40,000+, and Typotheque's three designs covering ~40,000 characters across nine weights took five years. Framing generation as a *consistency* problem — each of 3,500 characters individually created and required to agree in size, shape, design and structure — is the correct framing for type design, and the direction-of-travel toward non-Latin scripts is real.

**Pros:**
- Confronts the actual hard problem (consistency across thousands of glyphs) rather than treating type as image generation.
- Concrete numbers: 3,500-character target, ~98% everyday coverage, explicit comparison to a five-year, nine-weight, 40,000-character professional effort.
- A generated TTF is more useful than a generated image of a word — text can be set, edited and shipped.

**Cons:**
- 3,500 characters is a coverage subset, not a typeface: no kerning system, no weights family, no hinting, no optical sizes described — "production ready" is the vendor's claim with no published evaluation.
- No licensing or ownership terms for an AI-generated font anywhere in the post; for a clinical or university brand that is disqualifying until it is settled in writing.
- "World's first and only" is marketing language, and the post's own evidence is a four-typeface specimen image.
- Irrelevant to Shareef's surfaces, which are Latin-only; adopting it now would be novelty, not craft.

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** The capability is real and the writing is better than most vendor posts, but a 3,500-glyph generated subset is where the word "font" stops meaning what a design director means by it: a typeface is a system with weights, spacing, kerning and a licence, and none of those exist here. For Shareef's work — Inter-backed platform, Latin marketing creative, Latin Sub-I materials — there is no use case, and the risk of the genre is the template-farm instinct at scale: one sentence in, a typeface out, with nobody accountable for the 3,500th character. File it as a horizon note for 2027 and skip it for the design program; if Mixfont ever publishes a per-glyph consistency evaluation and a licence, revisit.

---

## Slop Radar

- **One-prompt glass.** Figma's agent can now apply frosted, refracting glass to controls (15 Dec); as a material with a reason it is fine, as an agent verb it becomes the 2026 default texture — the blurred gradient card's successor.
- **The 3D typography poster pipeline.** `maobao-ai/banana3-3d-poster` hit 203★ in four days promising "ONE flat product photo → 60fps commercial 3D spatial typography motion poster… auto selling-point copy": template farm, extruded type and machine-written selling points in one package.
- **Film-title font recreation as content.** "Recreate the Avengers: Doomsday font" tutorials (Creative Bloq 14 Dec; freeyork 16 Dec) teach the method by chasing a franchise; learn the letterform logic, not the movie — and do not let it become the program's "we made a logo" post.
- **Counterfeit software as design search results.** The `design-tools`, `typography` and `font` repos on GitHub are still majority cracked-installer spam (Autodesk, Ansys, Synopsys, FontLab at 130★+), so any "new AI design tools" list built from GitHub stars is noise until it is checked by hand.
- **Plausible-but-wrong, measured.** Unlimited SVG Bench shows layout passing at 93% while attributes pass at 79% — the machine's native slop is a composition that looks right with the wrong number of windows. That is the failure mode to check for by hand in every generated asset.

## Overall Assessment

The week's real signal is that AI design is moving from *generation* to *control and verification*, and the good work is where the control is built into the medium rather than the prompt. Readout is the clearest case: a typeface whose OpenType features do the designing, so the value stays text and the gauge stays typographic. Starforge shows the same instinct in branding — the grid derived from the mark, the colour taken from a physical fact, the category's default imagery refused. Unlimited SVG Bench measures the failure that matters, and Artista's pelican admits the missing piece is taste, not ideas. The volume tools — 165 styles, nine agent features, 1,100 model calls — are getting cheaper; the discipline is what is scarce. The single highest-leverage move for Shareef this week: put Readout into one admin completion column on the Urology Unified Platform (bars only, one gauge style, inherit teal, test at 12px on dark), and while doing it write the three-line identity rule from Starforge into the program's next creative brief — derive the grid from the mark, take the colour from a verifiable fact, name what you will not use.
