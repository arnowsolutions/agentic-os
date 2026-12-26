# AI Design Intel — December 25, 2026
Sources scanned: X (unavailable — `site:x.com` queries returned only undated profile pages and 2023-era threads; no current design threads surfaced, so nothing from X is claimed), Reddit (JSON API blocked/429 on graphic_design, web_design, UI_Design, midjourney — all four fell back to web_search, which surfaced only evergreen "is AI worth it" threads, nothing dated this week), HN (Algolia API; hnrss.org returned 502 for all three queries), GitHub (search API, 5 topic queries + repo lookups), Google News RSS (2 queries). The `last30days.py` aggregator is no longer at `/workspace/last30days-pro/` — path missing this run; HN/News covered separately. Candidates considered: 31. Passed the bar: 7. Seen and excluded as already judged: **Good Rag** (19 Dec, adopted then — the HN thread on it from 19 Dec is discussion, not a new version; not re-run), TypeRoof (17 Dec), Phrase Sans and Najma 212 (24 Dec).

## Executive Summary

| Find | Type | Verdict | One-line why |
| --- | --- | --- | --- |
| vithree | Tool / Workflow (motion) | 👀 Watch it | Write three.js, get a frame-accurate film — deterministic motion craft instead of video-model luck, aimed at agents, but a coder's instrument |
| Stylus (visioncortex) | Tool (vector editor) | 👀 Watch it | An agent works the actual vector file: live booleans, branched history, local models — the opposite of "flat image, try again," but 1.0.0 and two days old |
| Anti Web Slop editor | Workflow (site tweaks) | 👀 Watch it | Lets you nudge the headline by hand on localhost and hands the agent a precise before/after request — solves the "no, a bit less" problem |
| design-dna | Skill / Workflow (motion) | 👀 Watch it | Learns motion continuity from samples you choose, so scenes transform into each other instead of cutting — taste as a supplied reference |
| Smart Fonts (Geist variants) | Tool (font engineering) | ❌ Skip it | Beautifully made OpenType trickery that renders hex chips and charts from plain text — a demo of the technique, not a system we can design with |
| "What AI should feel like" (Business Insider) | Idea (reporting) | 👀 Watch it | Google's UX leads name the real problem: designing AI's manner — how alive, how pushy, how it looks — not its features |
| The worst AI slop of 2026 (Creative Bloq) | Idea (anti-pattern library) | 👀 Watch it | Eleven named campaigns with the specific tell in each one — the most useful thing here is the checklist of what got approved |

---

### vithree
**Link:** https://github.com/dogukanerguner/vithree (gallery: https://dogukanerguner.github.io/vithree/)
**Type:** Tool / Workflow (motion)
**What it is:** A code-driven film studio: write three.js scenes (or a JSON screenplay) and vithree renders a frame-accurate mp4 with sound straight from WebGL — cartoons, motion graphics, promos. MIT, with an `AGENTS.md` written for AI agents, CI, and a template/pattern/prop library.
**What's good about it:** It treats motion as a document, not a roll of the dice: every frame is deterministic, the timing lives in a screenplay you can version, and re-renders match. For a studio, three things matter — (1) it addresses agents explicitly (`AGENTS.md`), so an agent can author or edit a scene and the output is reviewable as code diff rather than as "try again"; (2) a JSON screenplay separates timing and staging from scene construction, which is the closest thing to a real edit decision list in the AI-video space; (3) MIT licence, CI, and a curated gallery, so the register is shown up front rather than promised.
**Pros:**
- Frame-accurate and repeatable: revise one line, re-render, nothing drifts — the opposite of generative video's continuity roulette.
- Versionable: motion graphics become a diffable source file, which fits how we already ship the Chapter Player and platform pages.
- Explicitly designed for agent authorship (AGENTS.md, good-first-issue catalogue of characters, props and sets).
**Cons:**
- Eleven stars, one author, days old — no production track record, and no design-direction layer: taste is entirely on whoever writes the scene.
- It is a programmer's instrument: three.js fluency (or an agent that has it) is a prerequisite, not a nice-to-have; the JSON screenplay helps but does not remove that.
- The demo register skews cartoon/promo, which is exactly the cheerful-template look we are trying to leave behind; used without a brief it will produce polished, generic motion.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** The honest frame for AI motion right now is that video models give you luck and code gives you control, and vithree is on the control side: a scene you can diff, re-time and re-render with the same result every time. The natural fit on Shareef's surfaces is anything short and loopable — a Chapter Player intro title sequence, a Sub-I welcome loop for the programme's screens, a social cutdown whose type and timing are ours — where a frame-accurate render plus a versionable source beats a model's best guess. But it is a very young repo, it demands a coder-shaped workflow, and its own gallery shows the cartoon register that reads as template in institutional work; there is no type-scale, colour or layout discipline in it at all. Watch it, and if we test, test on a Title card only — one 4-second quiet type animation for the Chapter Player — judged against what a motion designer would sign.

---

### Stylus (visioncortex)
**Link:** https://stylus.dev/ (Show HN, Dec 24: https://news.ycombinator.com/item?id=51039976)
**Type:** Tool
**What it is:** A cross-platform vector editor — "the Cursor for graphic design" — where Codex or Claude works on the same canvas as you. Version 1.0.0 shipped this week, by visioncortex, the people behind VTracer.
**What's good about it:** Its premise is a direct rebuke of the generate-and-pray loop: everything the agent does stays vector and stays editable — live booleans, offset, variable-width strokes, mesh gradients, charts, traced art. Four details separate it from hype: the agent edits real artwork in the project so changes can be selected and undone like your own; branched history records each edit and who made it, so trying a direction never destroys a version you liked; you can point at a canvas region or share a selection instead of describing it in words; and a thread can be given read-only access to another project (an existing identity) to stay on brand. It also ships VTracer for raster→curve with live comparison, local FLUX.2 Klein for fill/generation, and self-contained project files.
**Pros:**
- Structured, reversible edits with provenance — the control surface is a vector document, not a prompt.
- Cross-project reference read-only against an existing brand identity is the right primitive for keeping a family of assets consistent.
- Local models and self-contained files, so personnel or clinical source imagery never has to leave the machine.
- Built by a team with a real tooling track record (VTracer), not a thin wrapper.
**Cons:**
- 1.0.0, released two days ago, repo at 1 star with no licence stated and the app labelled Beta — no track record, and licensing for commercial work is unclear.
- Local generation requires downloading FLUX.2 Klein and signing in to activate VTracer; not a five-minute dry run.
- Agents in a vector editor can produce confident, tidy, generic "clean icon" work — craft discipline is still on the designer, not guaranteed by editable paths.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** This is the correct architecture for AI in design: the agent is a collaborator inside a real document with an undo tree, rather than an oracle that hands back a flattened picture. For the Unified Platform's SVG icon set — currently a coherent but modest single-accent family — the ability to ask for a variant, keep the edit if it works, and revert if it doesn't, is precisely the controlled loop we want, and read-only brand-project access would let a thread hold the accent/neutral palette steady across a whole campaign. But it is 1.0.0 and unlicensed as a repo, with a sign-in step for its main model; installing a brand-new desktop app as a dependency is not something a design director does on day one. Watch for a month, test it on a disposable icon set, and only adopt once the licence and export fidelity are clear.

---

### Anti Web Slop editor
**Link:** https://github.com/antiwebslop/editor (live demo: https://antiwebslop.com/en/editor)
**Type:** Workflow
**What it is:** A local proxy (`npx antiwebslop editor`) that opens an editing layer over your own dev site; you move things, change size, spacing, corners, colour, order and text by hand, leave notes (typed or dictated with in-browser Whisper), and send a single request file your coding agent implements.
**What's good about it:** It targets the exact failure of prompt-driven design — the words "a bit bigger", "no, a bit less" are un-promptable, and this converts them into direct manipulation on the real page, then a structured handoff: `.antiwebslop/pedido.md` with selector, component, and before/after for each change, which the agent writes "the way your project already does things". Nothing is installed in the project, hot reload still works, and it attaches to Next/Vite/Astro/Remix/Angular/Django/Rails. Comparing before and after on a live page is the review mechanism a design director actually uses.
**Pros:**
- Hands the agent a specification, not a vibe — selectors and before/after states, which is why the change lands in code as the project's own style.
- Zero project intrusion: a local proxy plus one injected script, so it can be tried on the marketing site or the Chapter Player without touching the build.
- Free for the editor itself, MIT code, dictation stays in-browser, telemetry is documented and disable-able.
**Cons:**
- The interesting half — named "Anti Web Slop" design library and the Slop Score — lives in a separate MCP service behind an account, so the repo alone is a nudge tool, not a design system.
- It is a nudge layer: there is no grid, scale or token concept, so a page with an inconsistent type scale stays inconsistent, just more to your liking.
- Young project, small star count, Spanish-language internals and docs mixed in English; expect rough edges.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** The honest use case here is the last 5%: the spacing between a card's eyebrow and headline, the corner radius that is "close" but not right, a line of copy that needs to sit two pixels lower. That work currently happens in our loop by describing edits in prose, which is lossy and slow. Putting the tweak on the actual page and sending a precise request is better workflow discipline, and the name signals the right posture (anti-slop, not anti-design). It does not raise the ceiling though — it speeds up adjustments within a system someone else has to define. Recommend watching, then trial it on a marketing landing page (not the Unified Platform) as a nudge tool while keeping all spacing decisions in our own documented scale.

---

### design-dna
**Link:** https://github.com/iPythonezta/design-dna
**Type:** Technique / Workflow (skill)
**What it is:** A Claude skill that takes samples of design you love, extracts the techniques (with frame-by-frame timelines and motion timings) into a reference library, and applies them to websites, apps, Figma files and animated decks — explicitly toward continuity: "makes things turn into each other, instead of fading from one screen to the next."
**What's good about it:** It is a style-reference pipeline, which is the only honest way to get specific results from a model: give references, get an analysis file per sample, then generate. The demo is a real A/B — two Claude sessions, same prompt, one with the skill — and the visible difference is choreography: an eye becomes a logo, group chats fold into a table, a detail follows the object onto the road. The repo structure is disciplined (SKILL.md, references/, analysis/ with frame-by-frame timelines, demos/ with both decks' source), it credits its first samples, and it openly calls the pair "unfinished drafts, not a benchmark."
**Pros:**
- Encodes motion design principles — transformation and continuity between states — rather than transitions as decoration.
- Reference-based and MIT, so the taste is inspectable and editable rather than baked into a model.
- Sample notes are written per reference, so the same library can be reused across projects instead of re-prompting each time.
**Cons:**
- Four stars, one author, no independent results — and the author's own caveat is that the comparison is a draft, not evidence.
- Frame-by-frame timelines imply a lot of token/work per sample; unproven at team scale or on dense content.
- Motion continuity is the easiest thing to overdo; a skill that rewards transformation will make everything slide into something else if not disciplined by a brief.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** The Chapter Player and any animated Sub-I welcome piece are exactly where "fade from one screen to the next" reads as template. Teaching an agent from chosen references — the way we'd hand a junior a folder of frames — is the correct substitute for adjectives, and the specific technique it optimises for (objects persisting and transforming between states) is a genuine motion-design principle, not an effect. But it is a young skill with a single draft demo and no external validation, and the risk of transformation-for-its-own-sake is real in a clinical-education context where calm continuity matters more than flourish. Watch it; if we trial it, do so on a Chapter Player intro or a Sub-I deck, with the brief constraining motion to one purposeful transformation per transition.

---

### Smart Fonts (Geist variants)
**Link:** https://github.com/blakecyze/smart-fonts (demo: https://cyze.dev/projects/smart-fonts/)
**Type:** Tool (font engineering)
**What it is:** Eight reworked versions of Vercel's Geist whose OpenType rules render typed text as graphics with zero JavaScript: hex codes become colour chips, `[2,4,3,6,8,9]` becomes a bar chart, shortcuts draw as keycaps, Markdown formats as you type, hedging shrinks and passive-aggression turns red.
**What's good about it:** The craft is real and worth admiring — 4,096 colour dots packed into a font to approximate any hex, all state carried in the text layer so it stays copyable and searchable, an in-browser mixer to combine any selection, and a test suite that types thousands of real strings and checks the ones that should be left alone. It continues a line of work that started with Shu Ding's Geist Mono Highlight, credited properly, under SIL OFL.
**Pros:**
- Genuinely inventive use of OpenType as a layout engine — no JS, no DOM, plain text in and out.
- Well-documented, tested, openly licensed, and the mixer is a nice piece of product thinking.
**Cons:**
- A demo of a technique, not a design decision: a chart in a font cannot be styled, accessed, localised or trusted, and the "humour" pair (Subtext) is a joke typeface.
- Its visual language (programmer-doc illustrations) is the opposite of the premium, restrained look we are building — it invites quirk into surfaces that need authority.
- Same category as the Phrase Sans font we passed on yesterday: elegant engineering, wrong problem.
**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant
**Why:** Its slop status is not about quality — the work is careful — it is that it mistakes a font for an interface. Charts and chips rendered as glyphs cannot be governed by our design system, cannot be restyled to the Unified Platform's single accent, and read as inside-joke developer branding, which is a register we don't want anywhere near a residency brochure or a Sub-I welcome packet. The one thing worth keeping is the principle that OpenType can do more than ligatures; note it, and move on. Skip.

---

### "What AI should feel like" (Business Insider)
**Link:** https://www.businessinsider.com/inside-googles-user-experience-team-gemini-agent-ai-app-intelligence-2026-12
**Type:** Idea (reporting)
**What it is:** An interview-based look at the UX team shaping Gemini — VP of UX Jenny Blackburn and Adam Polselli (who led Instagram Reels) — on the hardest design question in the field: not what AI does, but how alive it should feel, how often it interrupts, how its images should look, and when it should get out of the way.
**What's good about it:** It names the craft problem precisely: people are trained to type a question and receive an answer, and designing for delegated tasks requires a new vocabulary of trust — tone, frequency of interruption, restraint. The detail that Google has brought in people from Adobe, Apple, comedians and an aquascaper to inform this says the discipline is being treated as art direction (manner, timing, taste) rather than interaction patterns. Polselli's observation that "the vast majority of people still use these tools to ask questions and get answers" is the same gap our platform's AI-off default sits in.
**Pros:**
- Frames AI interface work as a design-manner problem (feel, restraint, trust) — exactly the axis that separates premium from slop.
- Concrete and quotable from named practitioners, not a vendor announcement.
- Directly relevant to our own "should this feel like a chatbot?" decisions.
**Cons:**
- Reporting, not a method: no artifacts, no principles you can apply tomorrow.
- Google-scale PR framing — figures and successes are theirs to characterise, and the advice is not tested outside their ecosystem.
- Nothing specific to typography, grid or visual identity — it's interaction philosophy.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** The premium/slop line in AI product design is drawn in manner, not features — an assistant that is quiet, deliberate, correctly sized and never chirpy reads as expensive; one that is eager and talkative reads as a wrapper. Our Unified Platform is deliberately AI-off at runtime, but if any assistant surface returns (knowledge answers, guidance), the tone rules should be authored the way a brand voice is authored: how often it speaks unprompted, how it looks when uncertain, how it defers. Nothing here changes a pixel of the Chapter Player, but it is the right conversation to have before we ever switch anything back on. Watch.

---

### The worst AI slop of 2026 (Creative Bloq)
**Link:** https://www.creativebloq.com/news/the-worst-ai-slop-of-2026-from-colgate-to-samsung
**Type:** Idea (anti-pattern library)
**What it is:** Eleven named 2026 campaigns — from the London Eye's festive "bubble carriage" with no way in or out to Samsung and Colgate — each with the specific incoherence or tell that gave it away, published against the backdrop of Oxford making "slopaganda" its word of the year.
**What's good about it:** It is a labelled dataset of failure, by brand and by failure mode: impossible geometry, physics that don't resolve, limbs and seating arrangements that don't cohere, and — the interesting part — the observation that big budgets with approval chains still signed these off. Read as a design director, it is a pre-flight checklist: if a composition's logic can't be described out loud (how do you enter that bubble?), the image is not art direction, it is a render. The article's own disclaimer — detection is not proof, many jurisdictions have no disclosure rules — is the right caveat, and it points at the deeper issue: provenance is now a brand-safety matter.
**Pros:**
- Named, concrete, and current; each entry has a specific tell rather than a general complaint.
- The tells generalise into review questions for our own images — geometry, access, coherence, hands, seating, text.
- Useful pressure on vendors and on our own approvals: "how did this get approved?" is a question worth asking in our marketing review.
**Cons:**
- A round-up, not research; selection is editorial and some entries are suspected rather than proven.
- Focused on obvious hallucination tells, not the subtler slop that survives scrutiny (the warm-oak, soft-light, Inter sameness we flagged yesterday).
- Nothing actionable beyond caution — no counter-practice offered.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** Our real exposure is not a floating bubble — it's a stock-looking photograph in a recruitment post that nobody flags until a candidate says it looks fake. The value of a list like this is that it trains the eye to inspect composition logic rather than gloss: does the space make sense, does the light agree, would a person be able to sit there, would our own program director recognise the room. It is the review discipline that grades a design director's assets, and it maps onto the approval step for residency program social creative and Sub-I mailers. Watch it, and mine it into a short "critique questions" list for our marketing reviews.

---

## Slop Radar
- **"Feels AI" is now a trust verdict, not an aesthetic one.** The 2026 round-up and the Google piece agree: audiences read incoherence as deception, not as a style — so any image where the logic can't be explained aloud is a liability, however polished.
- **The tell has moved from fingers to plausibility.** Obvious tells (hands, text) are mostly solved; this year's failures are architectural and physical — impossible access, dissolved furniture, light that doesn't agree between subject and background.
- **Data-as-glyph fonts and "clever" OpenType are spreading** (Phrase Sans yesterday, Smart Fonts today). Beautiful engineering, wrong register: gimmick fonts asked to carry professional information.
- **Urgency/roundup framing still dominates AI-design content** ("worst of the year", "11 examples", "top 5 apps") — treat any source that leads with a count as a lead generator until it names a technique.

## Overall Assessment
This week's signal is convergence on one idea from three directions: the machines are getting out of the picture and into the instrument. Stylus puts an agent inside an editable vector document with branched history rather than at the far end of a prompt; Anti Web Slop puts the designer's hand on the live page and hands the agent a written specification; vithree and design-dna both make motion a document you can diff and re-time instead of a roll of the dice. Meanwhile the reporting side (Business Insider on Google's AI "feel", Creative Bloq's slop ledger) says the market is grading AI work on manner and plausibility rather than novelty — eleven campaigns with budget and approval chains, each undone by a composition that couldn't be explained aloud. No item today earns an unconditional adopt: the best two are 1.0.0 and four-star projects, and the one fully proven tool of the week is Good Rag, which we already adopted on 19 December and which still has not been run over the Sub-I welcome letter. So the single highest-leverage move for Shareef this week is to give Stylus one hour: install it, import the Unified Platform's SVG icon family into a scratch project, and ask the agent for three variants of one icon with the accent colour locked. If the result is editable, on-brand and better than the current glyph, we have an agentic vector loop worth a real trial; if not, we've spent an hour and learned where the ceiling is.
