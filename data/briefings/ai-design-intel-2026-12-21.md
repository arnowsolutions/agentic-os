# AI Design Intel — December 21, 2026

Sources scanned: X (**index stale** — four `site:x.com` queries returned posts, and every status ID decoded against the snowflake epoch landed months old: the newest, @seeconvm's "18 GitHub repos" thread, **23 Nov**; @MSchwaibold profile only. No in-window post, so X contributes nothing today), Reddit (**all six subs blocked** — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion`, `FigmaDesign` each returned HTML to one polite JSON request (`JSONDecodeError`); the `web_search` fallback for r/graphic_design returned only standing threads on AI fatigue, "AI design spotted in the wild" and the perennial is-AI-a-fad argument — none in-window), HN (**Algolia `search_by_date` with a hard 7-day `created_at_i` filter across eleven queries** — `AI design`, `generative design`, `typography`, `design tool`, `Figma`, `design agent`, `typeface`, `brand identity`, `motion design`, `logo`, `creative direction`; `hnrss.org` returned 502 on all three queries and was abandoned), GitHub (**REST `created:>2026-12-14` on `ai design`, plus thirteen topic/keyword searches — `design-tools`, `typography`, `figma`, `generative-art`, `design-system`, `image-generation`, `graphic-design`, `design agent`, `design skill`, `art direction`, `font`, `ui skill`; note the `generative-art`, `design-system`, `image-generation`, `graphic-design` and `figma` topics are again dominated by counterfeit installers — "Photoshop Premium Suite 2026" 61★, "Zynewave Podium 4" 388★ — all discarded on sight**), Google News (**nine filtered RSS queries, 5-day window: `AI design tool`, `graphic design AI`, `brand identity AI`, `typography design`, `design studio AI`, `type design`, `creative director AI`, `design system`, `AI art direction`, `Cinetic motion design`, `design rules AI agents`**). Plus direct reads of twelve candidate repos and their READMEs/SKILL.md files.

**Previously judged and deliberately not re-run:** Type Drives Roadway Safety, Irogasane, Simple Icons Standard, Dis, PosterMaker 2000, design-guard, Fold.page, Good Rag, Social Media Ad Design Skill, Internet Aesthetics, sansgloss, app-design-md, Community Sans, Spot the Slop, Elyx 1.0, Origami Studio open source, Guardian takeaway posters, TypeRoof, Turtleneck, Craft Flow, non-slop-components, social-post-polish, God's Eye in Design, Adobe's generative-AI off switch. Also seen and dropped this run: "I though AI could build anything and I was happy to be wrong" (HN, 12pt — a software-engineering thread, no design content), the Elia Kuratli "$95K UI library" story (a Starter Story video rewritten by a finance aggregator; the thesis — "agents need design rules, not more components" — is right but there is nothing verifiable to adopt), Higgsfield Soul 2.0, Creative Bloq's agentic-AI explainer, and the Cultured/LBB year-in-AI retrospectives.

## Executive Summary

| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Cinetic v3 | Tool / Workflow (agent skill) | ✅ Adopt it | A director's playbook written as code — with a never-list that explicitly bans purple, gradients, generated stills and eyebrow labels |
| Iris (JLSteenwyk) | Tool (17 agent skills) | ✅ Adopt it | Scientific figure-making with the review discipline built in: vector proof, caption, alt text, colorblind check |
| Saer | Tool | 👀 Watch it | Finds design-system drift in AI-written code against your real tokens — the exact failure mode of the platform |
| human-craft-ui | Tool / Idea | 👀 Watch it | Composition-before-tokens workflow plus a zero-dependency UI audit script; Chinese docs and a heavy process |
| FigureAtlas | Tool | 👀 Watch it | Agent-drawn scientific figures that stay editable; the reference board is the real idea |
| calma | Tool (type) | 👀 Watch it | An Ubuntu Sans fork with a barred capital I and weight-matched underlines — typographic detail, not a system |
| Elucidate | Tool | 👀 Watch it | A presentation editor whose file format is plain text, with onion-skinning and real constraints — but 1★ and alpha |
| Cupertino Collection Fonts | Idea / asset | ❌ Skip it | Unlicensed Apple font revivals — good history, impossible to ship |

---

### Cinetic v3

**Link:** [github.com/Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) · [SKILL.md](https://github.com/Leonxlnx/cinetic/blob/main/skills/cinetic-studio/SKILL.md) · [CHANGELOG](https://github.com/Leonxlnx/cinetic/blob/main/CHANGELOG.md) · the launch film itself is in the repo (`media/cinetic-v3-launch.mp4`)

**Type:** Tool / Workflow — a motion-design skill for coding agents

**What it is:** A MIT-licensed agent skill (v3, released this week) that takes an agent from a one-line brief to a scored, colour-checked film with editable source. It ships as one portable folder (`skills/cinetic-studio`) installable with `npx skills add Leonxlnx/cinetic --skill cinetic-studio`, or as Codex / Claude Code plugins. Repo created 28 September; **7,899★ as of this scan**, up from the 4,837★ two days ago that the aggregator coverage reported — one of the fastest-climbing design repos of the month.

**What's good about it:** The skill is not a prompt, it is a director's method with numbers, and its refusals are explicit. The v2 rules carried into v3 include: a story of five lines before any concept; one beat every 0.8–2.2 s; a hard join rule (every join carries the subject; a hard cut lands only on a musical event; never a cross-fade or empty frame); a frames checker that **fails a film with more than 15 still frames in a row or more than 15% still frames overall**; one sans voice — "Inter with its display optical size", weight 430–550, sentence case, one line on screen at a time; emphasis by colour in at most two statements; **"no purple, no green, no purple-to-blue gradient"**, no vignette or grain on a flat ground, "never a generated image", "no eyebrows, no uppercase mono labels", no card laid over a picture to make text readable; palettes where the accent's hue is derived from the product's own object and covers **a tenth of the frame or less**; a 20-point rubric where one open bug caps a film at 14 and the final needs 17. It also ships the tools to enforce its own claims: `tempo.py` for pacing, `fx_preview.py --sheet` for contact sheets, a local listening room that matches two scores at equal loudness, and export checks on the decoded file (cadence, tags, loudness target −15 to −14 LUFS, below −1 dBTP). v3 adds a portable renderer path (Python 3.10+, Skia, FFmpeg) and eight compositing effects that move a contour, ink or light across a cut.

**Pros:**
- The never-list is a finished slop radar: it names the gradient, the purple, the generated still, the eyebrow label, the decorative loop — the same tells we are trying to excise, written as build failures rather than advice.
- Every constraint is measurable and checked by a script, so "premium" is a test, not a vibe: still frames counted, type measured by frame height, accent coverage capped, loudness verified post-encode.
- Delivery is honest about the craft part — a playable movie plus rebuildable source, credits, rights notes, and a stated limit on what was reconstructed.
- Works with whatever renderer the user has; the skill folder is portable and the renderer is the agent's choice.

**Cons:**
- Enormous surface: the main `SKILL.md` alone is a book, backed by a dozen reference files plus a 192-piece motion library from v2. As an agent skill that is a lot of context to load for a 20-second clip.
- Real dependencies (Python 3.12+, Skia, HarfBuzz, OpenCV, FFmpeg, Node for the Remotion kit) and a render that can tax a workstation; nothing here is a one-click experiment.
- The star surge went from 4,837 to 7,899 in two days and was amplified by aggregator sites of the "stock ticker" school — treat the popularity as partly promotional, not as an aesthetic verdict.
- A codified house rulebook risks producing its own template; the same critique designers now make of "taste skills" applies the moment everyone runs the same never-list.
- Music and SFX are licensed separately and the skill explicitly pushes that check onto the user — in a hospital marketing context that is a real approval step.

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** The Chapter Player and any launch or welcome film for the residency programme are the surfaces where Shareef is most exposed to the motion equivalent of AI slop — the slow-degrading "animated UI demo" with a purple gradient, a giant stacked display word and an eyebrow label. Cinetic v3 is the first agent skill I have read that attacks that with a director's grammar instead of effect presets: it makes the agent earn the running time, put the strongest idea in the move rather than the artwork, keep one place to read, and then check whether the viewer can actually read it before the cut. It also gives a design director something rare — a written rubric with numbers that can be quoted in a review ("the accent is on more than a tenth of the frame", "that sequence has sixteen still frames", "the type is at 3.4% of frame height, it will not read at phone width"). Two honest limits to keep it from becoming its own slop: adopt the **method and the never-list**, not the house style, and when the skill says the film must be 22–32 seconds, treat that as a default to argue with, not a law. For Shareef specifically the highest-value pieces are the type-in-motion section (baselines held while surrounding material travels — exactly the Chapter Player's problem), the sound-before-lock workflow, and the export review, which is a model of what review should look like on any surface, film or UI.

---

### Iris (JLSteenwyk)

**Link:** [jlsteenwyk.com/iris](https://jlsteenwyk.com/iris/) · [github.com/JLSteenwyk/iris](https://github.com/JLSteenwyk/iris) · created **18 December 2026**, **213★**, MIT · formerly "Scientific Visualization Skills" (v2 renamed)

**Type:** Tool — 17 agent skills for scientific visualization

**What it is:** A collection of 17 open-source skills for Claude Code, Codex and OpenCode (one main "iris" skill plus sixteen specialists, including a `colorblind-friendly` one) that turn data into publishable figures: plotting, drawing the anatomy behind a measurement, graphical abstracts, infographics, figure review. Installed with `npx skills@latest add JLSteenwyk/iris`. The site documents 22 editable projects and three published studies redrawn as interactive figures.

**What's good about it:** It is the rare design skill whose proof is a published argument rather than a screenshot. The headline example takes the same 342 penguin records and shows how the pooled association between bill length and depth is negative while it is positive within each of three species — the figure is doing reasoning, not decoration, and the page lets you trace an individual record. Each worked example ships with a prompt, source files and a check you can repeat; the return is code, a vector proof, a caption and alt text, which is the complete deliverable a figure actually needs. The three redrawn studies (Opulente & LaBella 2024 yeast carbon breadth; Gill et al. 2009 godwit migration; Agol et al. 2021 TRAPPIST-1 transits) are shown as interactive figures with source notes and reproduction instructions, plus a print-ready PDF of all three. A dedicated color-accessibility skill in the set is exactly the kind of discipline the brief keeps asking for, and "89 mm" appears as a literal width in the example prompt — print and column measure matter here.

**Pros:**
- Review discipline is built into the pipeline: `review-figure` as a command, and every example ends in a caption and alt text rather than a PNG.
- Demands an argument, not a chart: the pooled-vs-species example is a teaching case for Simpson's paradox that could open a journal club.
- MIT, a real named researcher behind it (the repo previously shipped under the author's name for scientific-visualization skills), a live site with a gallery, and an offline kit release.
- The `colorblind-friendly` skill can be lifted on its own with `--skill colorblind-friendly` — no need to adopt all seventeen.

**Cons:**
- Python 3.12+ or R dependencies must be installed separately into a venv; this is not a no-setup skill.
- The examples sit in evolutionary genomics and astronomy. Nothing in the gallery demonstrates a clinical or regulatory figure — no CONSORT-style flow, no lab range, no patient timeline.
- Seventeen skills is a choice tax, and the worked exemplars are the author's own taste; there is little stated about typography for dense panels at print size.
- A scientist's correctness bar (accuracy, transparency) is not the same as an agency's craft bar (sophistication, restraint); figures can be right and still look like a default matplotlib theme.

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Shareef's residency materials are full of quantitative claims rendered as 2×2 bar charts and traffic-light tables — journal club slides, abstracts, the Sub-I welcome pack's programme data, research posters — and the failure there is quieter than an AI gradient: it is a chart that answers the wrong question and looks like every other hospital deck. Iris is the first scientific-visualization skill set that treats the figure as an argument with a reviewer attached, and the penguin example alone is worth stealing as a rule: plot the pooled result and the grouped result on the same page, and if the sign flips, that is your figure. Adopt the main skill plus `colorblind-friendly` and `review-figure`; skip the specialist skills until a task needs them. Concretely, on the next journal-club or abstract figure, run the prompt shape it prescribes — state the question, demand the measurement diagram, the missing visits, the outlier, and the return of code, vector proof, caption and alt text — and hold the output to the platform's own typography rather than to matplotlib's defaults. The honest caveat: this raises the *rigor* ceiling faster than the *beauty* ceiling, and a design director still has to art-direct the result.

---

### Saer

**Link:** [saer.app](https://saer.app) · [github.com/Sammii-HK/saer-cli](https://github.com/Sammii-HK/saer-cli) · [docs](https://saer.app/docs) · created **17 December 2026**, **14★**, MIT (CLI), `npm install -g saer-cli`

**Type:** Tool — design-system drift detection for AI-written code

**What it is:** A CLI plus MCP server that reads your actual codebase to work out the tokens, components and variants you really use (no AI model in the scan), serves those to Claude Code / Cursor / Codex, and checks what the agent writes against them — in the agent loop and as a GitHub Action on pull requests.

**What's good about it:** The findings are the ones that actually degrade a premium interface, and they are written the way a design director would write them: `InvoiceRow.tsx:5` — `#1f7a4d` *is* the value of colour token `success`, use `var(--color-success)`; `#5c4cd8` is *close to* `brand` (`#5b4bd6`) but not equal; a raw `<button>` styled by hand where a `Button` exists; `Button` defined twice; an input with `outline-none` and no visible focus; a token declared and never used. Three tiers (Act, Advisory, Inventory) and a local HTML report with a line, a fix and a copy button — nothing uploaded during the scan. Narrow scope is the point: this is the opposite of yesterday's `design-guard`, which substituted ecosystem breadth for judgment. Limits are stated (macOS Apple Silicon today, Linux next), and there's a one-page agent-setup prompt.

**Pros:**
- Catches the specific failure of agent-written UI — near-miss hex values, hand-rolled components, missing focus rings — which is exactly how "one accent, one icon set" quietly dies.
- No model in the scan: deterministic token analysis, so the report can be argued with rather than trusted.
- Real workflow placement: inside the agent loop over MCP, and as a blocking PR check.
- Findings are falsifiable and each carries a fix; the report is local.

**Cons:**
- `saer login` "installs the full analysis engine" — the valuable analysis is not in the MIT repo, and the free tier is a preview. That is a trust decision on a hospital codebase.
- macOS Apple Silicon only today (Linux "next"), which rules out the Linux build box on the old VPS.
- 14★, released this week, one vendor, npm binary — no track record, and it wants a login before it does the real work.
- Drift detectors cannot tell a deliberate exception from an accident; every one of these tools needs an allowlist or it becomes noise the team mutes.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The Urology Unified Platform's look is held together by a single accent and one icon family, and the fastest way that is lost is not a redesign — it is forty small agent-authored commits, each with a hex value that is *nearly* the teal. Saer describes precisely that threat and proposes the right enforcement point (the agent loop and the PR), which is why it is here rather than in the skip bin with `design-guard`. It is Watch, not Adopt, because the engine sits behind a login, it does not run on Linux today, and the codebase in question is a production clinical system. The cheap test this week: run `saer scan` (the free, offline preview) against the platform's front-end and read the Inventory tier — if the tokens it infers do not match the ones in the CSS, the tool has misunderstood the codebase and the decision is made. If they do, the value is obvious, and the same check can be done by hand in an afternoon with a grep for hex literals, which is the honest fallback.

---

### human-craft-ui

**Link:** [github.com/a1271981054/human-craft-ui](https://github.com/a1271981054/human-craft-ui) · created **15 December 2026**, **28★**, MIT · v5.0 (README: 5.0.1) · Chinese-language docs

**Type:** Tool / Idea — a composition-first UI art-direction skill with a static audit script

**What it is:** A UI design and art-direction skill for agents that deliberately inverts the usual order: produce three 2D composition drafts and pick the single visual subject *before* deriving colour, type scale and tokens. Ships with five "visual art engines" (riso poster, tape collage, deconstructed duotone, Soviet cold-war, plus a named director engine), a motion section, and `scripts/audit_ui_craft.py` — a zero-dependency Python script that scans HTML/CSS/SCSS/JSX/Vue/Svelte for AI-template traces.

**What's good about it:** The audit script is the part worth stealing, and its checks read like a list written by someone who has reviewed a lot of generated UI: pure `#000` backgrounds, type under 10 px, thin weights at small sizes, **data areas missing `tabular-nums`**, fixed bottom bars without safe-area insets, emoji standing in for icons, a title stacked over a decorative English subtitle, over-rounded bordered card stacks. The workflow also names the thing most design skills miss — that a page which defaults to one vertical `flex-col` of white cards is a compositional failure before it is a colour failure — and offers six non-vertical layout grammars (Z-depth sandwich, polar/bubble clusters, negative-margin stacked cards, extreme scale contrast, bleed with off-centre negative space, scattered playground) to break that default on purpose. Motion rules quote real craft norms (strong ease-out, under 300 ms, `:active scale(0.97)`, interruptible springs) and the state machine covers six states, including offline and restricted, rather than the usual three. The engineering red lines — contrast, minimum size, 44×44 px targets, no accidental text collisions — are separated from the "creative freedom" zone, which is the correct structure.

**Pros:**
- `audit_ui_craft.py` is runnable in an afternoon with stdlib Python and no install; it greps for the tells rather than asking a model to have taste.
- Composition first, tokens second is the honest order, and the six layout grammars are an actual alternative to the card stack.
- Six interaction states and the motion numbers are specific enough to argue about.
- MIT, and the 4–6 round blind-review loop with a named creative-director veto is at least a described process.

**Cons:**
- Chinese-only documentation — readable by an agent, not by a faculty collaborator, and the prose carries the nuance.
- The five art engines are poster aesthetics (riso, collage, Soviet cold-war) aimed at marketing pages; they are actively wrong for a premium dark clinical dashboard.
- The workflow assumes the agent can open and screenshot Mobbin / 美叶 / 站酷 and will stop for a login — an external-dependency step that fails silently in a headless run.
- 28★, unknown author, four days old, and "4–6 rounds of three-role blind testing" is a process nobody sustains on a weekly commit.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The Unified Platform is already past the stage these skills attack — it has a real palette, one accent, Inter, SVG icons — so the risk is not that it looks like slop; it is that the next new screen quietly adopts a vertical card stack because that is what agents default to. That makes the audit script the relevant artifact and the style engines irrelevant. It is Watch rather than Adopt for the boring reasons: the docs are in Chinese, the author is anonymous, and the poster engines would have to be turned off wholesale before use. The concrete move is to run `audit_ui_craft.py` against the platform's `src/` and see whether the flagged categories — `tabular-nums` in numeric tables, emoji in UI, type under 10 px, `#000` backgrounds — appear at all. Every hit is a real defect at essentially zero cost, and every miss is free confirmation of the discipline. Then decide whether the composition-first workflow earns a permanent place; my guess is the six layout grammars are interesting for a marketing page or a Sub-I welcome screen and a distraction for a data console.

---

### FigureAtlas

**Link:** [github.com/AlanYu04/FigureAtlas](https://github.com/AlanYu04/FigureAtlas) · [AGENT_GUIDE](https://github.com/AlanYu04/FigureAtlas/blob/main/docs/AGENT_GUIDE.md) · [gallery](https://github.com/AlanYu04/FigureAtlas/blob/main/docs/GALLERY.md) · created **19 December 2026**, **3★**, Node 22, licence not yet chosen · Chinese-language docs

**Type:** Tool

**What it is:** A local system for having an agent draw scientific illustrations that stay editable. A planner turns a brief into an outline; a drawer creates named layers for each draft; a reviewer checks text, bounds, contrast and grouping; then two layouts compete and three reviewers (content, layout, style) recommend one. Outputs are SVG, PowerPoint, layered JSON and a Figma import, plus a `figure.scene.json` you can hand back to the agent for the next revision.

**What's good about it:** The reference board is the strongest idea in the repo and it is an art-direction idea, not an engineering one: you open `board.html`, swipe through candidates with ← / →, and select *what specifically* you want to borrow — "only the first one's composition, the second one's palette". If you pick only a palette, the palette enters the prompt and the composition and type do not. Then the chosen references are scoped to that one task, and, after you accept a revision, `accept` records the layout, colour and icon associations for the next similar task (`--memory`). That is a controlled-generation loop — references with explicit scope, revisions that are accepted rather than averaged, nothing left to seed luck. It also ships 1,849 SVG vectors (1,767 supporting layered export) and a documented edit path (`tools/edit.js` on `figure.scene.json`) so "change the upper route to #7650B2, keep the dashes" is a real command.

**Pros:**
- Scope-limited references (composition from one, palette from another) is the correct answer to "style references that actually stay on-brand".
- The output stays editable in three places the programme already uses — SVG, PowerPoint, Figma — rather than flattening to a PNG.
- Local-first: offline editing and export with no model key and no npm install; the model is optional, for review.
- 1,849 vector assets with layered export is a genuine starting library for scientific diagrams.

**Cons:**
- No licence chosen on the code ("项目代码许可证尚未选定"), which disqualifies it from anything institutional until that is fixed.
- 3★, one author, five days old, docs in Chinese only; the review-council design sounds better than three judgements made from summaries of a canvas can be.
- The offline path is a JSON scene format with its own learning curve; the Figma route is a plugin you would have to trust with an import.
- Nothing validates scientific correctness — a clean, well-layered figure can still be anatomically wrong, which in a medical programme is the whole risk.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The residency pushes out a steady stream of diagrams — anatomy for the Sub-I welcome pack, mechanism sketches for journal club, graphical-abstract figures for abstracts — and the current choice is between stock illustration, a hand-coded SVG, or an image model that cannot be edited afterwards. FigureAtlas proposes the only credible third path: an illustration that is built as layers, judged twice, revised by command, and then remembered. The reference board in particular is the idea worth taking even if the tool is never installed — it solves the thing that makes generative imagery unusable in brand work, which is that a "style" arrives as a single undifferentiated blob. The reasons to watch rather than adopt are concrete: no licence, tiny adoption, Chinese-only docs, and a review step that cannot know whether the anatomy is right. Park it, and if a real figure need arrives, test it against one diagram with a hard requirement (same type as the platform, same teal, three labels that must not collide) and check the licence situation first.

---

### calma

**Link:** [github.com/n3ptune-plan3t/calma-fonts](https://github.com/n3ptune-plan3t/calma-fonts) · created **19 December 2026**, **15★**, Ubuntu Font Licence v1.0

**Type:** Tool — a type family (fork)

**What it is:** A small personal fork of Ubuntu Sans and Ubuntu Sans Mono with deliberate typographic fixes, plus a new low-contrast serif. Calma Sans: **barred capital `I`** with aligned accents, tighter line spacing, weight-matched underlines, arrow glyphs `← ↑ → ↓`. Calma Mono: some letters trimmed horizontally by 5% and recentred, a descending lowercase chi, a slightly wider hyphen, weight-matched underlines. Calma Serif: Regular–Bold with italics, merged single outlines, vertical beaks.

**What's good about it:** These are the corrections a type designer makes after living with a face, not a rebrand: the barred capital `I` is the direct answer to the `1`/`I`/`l` ambiguity that came up in yesterday's road-safety paper, and "weight-matched underlines" means the rule under a link no longer reads heavier than the text above it — a detail almost every web UI gets wrong because the browser draws the default underline at one weight. Tighter line spacing is a size-specific decision, arrows as glyphs keep icons in the same stroke as the text, and the serif's "merged single outlines" is the unglamorous work that makes a text face hold up at 11 px. Four weights, installs into `~/.local/share/fonts`, licensed under the Ubuntu Font Licence. Fifteen stars for a personal fork suggests type people recognised the work.

**Pros:**
- Barred `I` plus weight-matched underlines solves two real legibility failures at once, in a face that is already designed for screen text.
- The details are the kind that never get budgeted for in a brand project — arrows, hyphen width, descending chi — and here they are done.
- Free, properly licensed (Ubuntu Font Licence), trivially installed, and a serif companion exists for editorial use.
- The diff is small and legible, so it can be read as a teaching document about what "polish" means in a typeface.

**Cons:**
- It is a fork of Ubuntu Sans and it still reads as Ubuntu Sans — using it means a UI that looks like Ubuntu, which is a brand problem for a premium product.
- Only Regular–Bold plus italics; no variable axis, no display optical size, no tabular figures mentioned — and tabular figures are what the platform's tables need.
- 15★, one person, five days old, no test of rendering at small sizes and no indication the metrics survive the 5% mono trims in code editors.
- A barred `I` is a strong opinion: it fixes ill/l but it changes the texture of every word with a capital I, and it clashes with Inter's unbarred design if the two are mixed.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The platform is set in Inter, and the correct move is not to replace it with a fork of Ubuntu. What calma contributes is a checklist and a reminder of how much of "premium" lives below the size of the letterform: weight-matched underlines, arrows drawn at the text's stroke, line spacing set for the size it is read at, and the `I` problem handled on purpose. If any of the marketing surfaces or the Chapter Player uses a serif for editorial pull-quotes, the low-contrast Calma Serif is a credible free candidate to test against Newsreader. Keep it on the watch list as a specimen to learn from, and if the platform ever needs a secondary face for headers or numerals, test calma's barred `I` and mono against the real tables before pulling it in — with the explicit note that mixing it with Inter without a deliberate rule will look like an accident.

---

### Elucidate

**Link:** [github.com/Shabang-Systems/elucidate](https://github.com/Shabang-Systems/elucidate) · [Show HN, 20 Dec 2026](https://news.ycombinator.com/item?id=50980501) · [manual](https://elucidate.shabang.io/manual.html) · v0.1.0 release (macOS arm64 DMG), **1★**, AGPL-3.0

**Type:** Tool

**What it is:** An offline presentation editor that treats a deck as a canvas of Figma-style frames you connect, not a linear stack of slides. Animation mode uses onion-skinning the way a traditional animator does, so you drag a thing and the system interpolates; anything can morph into anything; HTML elements are supported with Framer Motion transitions; and there is a SAT solver with a constraint system (handles, locked angles) so a pulley can actually swing. The storage format is plain text: an Emacs Org file plus a LISP-ish layout and keyframes dialect.

**What's good about it:** Every decision here is a craft decision with a lineage stated honestly — the constraint solver and the onion skins nod to Ink and Switch's Inkling design system and to Disney — and the plain-text format is the part that matters for AI work, because it means the deck is a file an agent can read, edit and diff rather than a binary. Onion-skinning is the right model for motion that has anticipation and follow-through instead of easing presets, and a constraint solver is the correct way to get motion that looks physically plausible without hand-keyframing every frame. The interface type is Switzer, embedded under the ITF licence, and the app is offline by default with a manual built into the bundle.

**Pros:**
- A plain-text, agent-editable deck format — Org plus a Lisp-ish scene description — with a documented reference for the storage format.
- Constraint-based animation is a different idea from timeline easing, and it is aimed at believable motion rather than spectacle.
- Offline, local, background is the page; morph anything-into-anything like Manim, with real HTML elements allowed.
- Documented manual, tutorials and a runnable storage-format reference; the project is clearly built by someone who knows the history.

**Cons:**
- Alpha: v0.1.0, macOS Apple Silicon DMG only, built with Bun/Rust/Tauri; no Windows or Linux build, single developer, 1★, three days old.
- AGPL-3.0 — a hard no for embedding in anything client-shipped without legal review.
- It is not an AI tool. The agent angle is the file format, and you would be writing the Lisp or having an agent learn it; there is no verified agent workflow.
- Onion-skinning and constraints are powerful and slow to learn; the realistic use is a 20-second motion study, not a department deck.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Shareef's presentation surfaces — Sub-I welcome materials, teaching decks — are the place where "default slide" slop lives: centred bullet, three boxes, a stock photo. A deck you compose as frames with real transitions, kept in a text format that a coding agent can edit and a person can read, is a genuinely different direction, and the constraints idea is the first animation concept I have seen this month that comes from physical reasoning rather than a library of curves. It is Watch rather than Adopt because it is a v0.1, arm64-only, AGPL project with one star and no evidence that an agent can productively author the Lisp-ish format. The interesting experiment is small: take one Slide that currently exists as a static welcome slide and rebuild it as two connected frames with one motion in Elucidate, and judge whether the "onion skin" workflow is faster than the keyframes you would write by hand. If it is, this is a tool to keep an eye on; if not, the idea of frames-you-connect is still worth borrowing in Figma.

---

### Cupertino Collection Fonts

**Link:** [github.com/DylanMcD8/Cupertino-Collection-Fonts](https://github.com/DylanMcD8/Cupertino-Collection-Fonts) · [cupertinocollection.com](https://cupertinocollection.com) (site is a "coming soon" page listing the 9:41 Archive and other projects) · created **15 December 2026**, **47★**, no licence

**Type:** Idea / asset (type revival)

**What it is:** An archive project that "updates" Apple's classic typefaces from the original font files rather than the copies online: **Apple Garamond Pro** (adds a Medium and a Semibold between the original Light, Book and Bold, combines all weights into one `.ttc`, keeps the original Apple-logo glyph and the "Book" naming), an **Apple Garamond Pro Variable** interpolating 300–700, **Podium Sans**, and **San Myria Pro**. The site links to 9:41 Archive, Respring and nanochromatic — an iOS history preservation family.

**What's good about it:** The research is real and the craft decisions are informed: building the new weights from the original files rather than the circulating copies, and assembling a variable axis out of five predefined weights, is proper type-engineering work, and the "Book" naming plus the Apple-logo glyph show someone who read the original spec rather than a Reddit thread. As a piece of design history — how Apple set its own voice from Garamond through the Podium era — the collection documents a period of brand typography that is otherwise scattered across archive CDs. The disclaimers state the limits plainly.

**Pros:**
- Genuine archival work on Apple Garamond's weight progression; the variable axis is a considered addition, not a gimmick.
- The repo documents what changed and what it was based on, with a showcase per family.
- Useful as a study specimen for what a brand face's proportions do for a product (spacing, wordmark integration, the logo glyph).
- Part of a larger, coherent preservation project (9:41 Archive, Respring) rather than a one-off.

**Cons:**
- **Unlicensed.** "No additional licensing rights are granted" — Apple's original designs and trademarks remain Apple's. Nothing here can be shipped in client work, in marketing, or on any Shareef-facing surface.
- The README says the files and site were "created with the assistance of GPT-6.3 Astra" — a red flag for the legal review any revival already needs.
- 47★ is archive curiosity traffic, not adoption; the site itself is still "coming soon".
- A revival of a 30-year-old face invites the wrong look for a 2026 premium dark UI; the value is historical, not operational.

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** This is not bad work — it is careful work with a real archive behind it — and it is still unusable, which is the point. A design director's first discipline is rights: if the licence says no additional rights are granted, the font is a museum object, not a tool, and the honest use is to study it, not to set a wordmark in it. The reason to write it up rather than ignore it is the lesson it encodes: type is the one part of the brand system that cannot be revived from a backup — a Garamond with a new Medium weight can look like Apple and cannot legally be Apple, and an AI-assisted edit to original Apple files does not change who owns the design. Read the specimens, learn how Apple Garamond's letterforms carried a whole product language, then return to Inter (which already carries the platform) and to licensed faces for the marketing surfaces. Skip the download entirely; if a historical Garamond is needed for an editorial piece, licence one (EB Garamond, Garamond Premier) and get the same weight range with a clean chain of title.

---

## Slop Radar

- **The "`*-kit`" star farm.** Created in a single day (21 Dec) with near-identical READMEs and 60–215 stars each: `tailwind-shadcn-kit` 215★, `design-tokens-accessibility-kit` 214★, `clickhouse-analytics-kit` 214★, `frontend-design-ai-sdk-kit` 80★, `react-ui-design-kit` 79★. Repo star counts are now meaningless as a quality signal for agent skills — check the first commit date, the author's history, and whether the README has any actual file in it.
- **Counterfeit design-software installers.** Still the bulk of `image-generation`, `graphic-design` and `figma` topic results: "Photoshop Premium Suite 2026" 61★, "Zynewave Podium 4" 388★, "Maxon Redshift" 396★ — all created this week, all looking like pirated studio tools with a fake star count. Never a find, never a link worth opening.
- **Resume-inflated skill titles.** "Principal Human UI Designer & Art Director Agent Skill (v5.0)", "Production Agent Skills for … Kit", "art-direction skills by oddy.ink" — version numbers and seniority words standing in for a portfolio. One author's real repo is worth more than ten of these.
- **End-of-year AI retrospectives with no method.** "AI Kind of Won" (Cultured, 18 Dec), "It's Been A Good Year For… Filmmaker-Led AI" (LBB, 21 Dec), "Trey Farley's 2027 predictions" — well-written, quotable, and useless to someone trying to make a screen look better on Thursday.

## Overall Assessment

The direction this week is unmistakable: the strongest work is no longer "an AI design tool" but **a written director's method packaged as an agent skill**, with the rules turned into checks. Cinetic v3 publishes a never-list that bans the purple gradient, the generated still and the eyebrow label, then ships a script that fails a film with sixteen still frames; Iris demands a figure that states its own question, with caption and alt text; Saer and human-craft's audit script both point at the same truth — that the enemy of a premium interface is now forty small, well-meaning, near-miss commits rather than one bad screenshot. The weak end of the market is equally consistent: star-farmed `*-kit` repos, counterfeit installers, and skills with a seniority word in the title. For Shareef the single highest-leverage move this week is to **stop relying on taste to protect the platform and put a check in the build**: run the free `saer scan` (or the zero-dependency `audit_ui_craft.py`) against the Unified Platform front-end, look at what it says about hex literals, hand-rolled buttons and `tabular-nums` in the eval and reimb tables, and fix whatever it finds. That is an hour's work, it is auditable, and it protects the one thing that makes the platform look expensive — the discipline of a single accent on a dark ground. Second move of the week, if there is time: run Iris's `colorblind-friendly` and `review-figure` skills on one journal-club figure and compare it with what was shown last week.
