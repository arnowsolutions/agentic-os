# AI Design Intel — January 1, 2027

Sources scanned: X (5 `site:x.com` phrasings via web_search — every indexed craft thread that surfaced was dated 6–22 Dec, outside the window: @MrLarus' exhibition-poster prompt 1 Dec, @azed_ai's brand-identity grid 9 Dec, @matpuszczynski's editorial poster 9 Dec, @Just_sharon7's poster prompts 6–22 Dec, @EXM7777's agent-taste thread 9 Dec, @agusegui's "design with agents" 11 Dec; no in-window craft thread indexed, so X is empty today except the one in-window link used inside the Every item — @every's 29 Dec post about the Thesis talk), Reddit (JSON API blocked on all six subs — `hot.json` returned HTML, JSONDecodeError on graphic_design, web_design, UI_Design, midjourney, StableDiffusion, FigmaDesign; fell back to web_search `site:reddit.com/r/...` for graphic_design, UI_Design, midjourney, FigmaDesign, which returned undated or older threads — a Claude Design megathread, a job-market thread, an sref/`--sw` explainer from an earlier month — nothing verifiable in-window, so no Reddit item today), HN (hnrss `newest?q=AI+design` worked and returned one in-window item — a Tencent Cloud "Nano Banana 3" piece, 28 Dec, dropped for being model-prompt content; `?q=typography` and `?q=generative+design` both returned 502; HN Algolia `search_by_date` failed to return JSON on eight queries, rate-limited — so HN is hnrss-only today), GitHub API (unauthenticated calls hit the rate limit, so all searches ran through the authenticated `gh api`; core `ai design created:>2026-12-25` plus topic runs: generative-art, design-tools, typography, figma, image-generation, motion-design, ui-design), Google News RSS (4 queries, `when:7d`: AI design tool, AI typography, AI brand design, graphic design AI — ~48 headlines, filtered to 25 Dec onward). Note: `/workspace/last30days-pro/last30days.py` does not exist on this box, so the aggregator step ran as its three constituent sources. **Previously covered, not re-judged:** Sans AI (covered from 4 Dec onward; this week's CleanTechnica piece on 31 Dec is a re-report of the 2 Dec launch), Community Sans, Bleed, blooddesign/Designyard, ideogram-deforum, ui-motion, throwshade, Stylokit, Creative Bloq's 2027 typography-trends piece, GFlow4AI. **Dropped for being outside the window or being paid placement:** Frontify's "brand guidelines written for people fall short for AI agents" (9 Nov), Emmett Shine's "Brand World Models" essay and its 15 Dec X thread, the Little Plains/FLORA "intelligent brand systems" panel (17 Nov), and Digital Trends' "The Work Between an AI Image and a Finished Design" (30 Dec — a contributed advertorial for Hue AI, flagged as such at the foot of the page). Candidates considered: 52. Passed the bar: 7.

## Executive Summary
| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Emmett Shine, "AI Makes Your Brand Look Boring" (Every / Thesis 2027, 29 Dec) | Idea | ✅ Adopt it | The brand book was written for people; the fix is the same rules plus the reason behind each one, written for machines — and "slop gets caught, but mid looks competent, so it gets approved" |
| Anything, Anywhere (sarpstar) | Workflow | ✅ Adopt it | A four-minute film of 5,760 frames drawn by code, one deterministic frame at a time — the anti-slot-machine proof that taste can be written as numbers |
| Taste Lab | Tool | 👀 Watch it | Measures your taste in 12–24 comparisons and its own benchmark admits the honest limit: 96% taste match, 42% without, yet a blind judge preferred the plain page's craft in 8 of 12 pairs |
| ux-playbook | Tool / Skill | 👀 Watch it | A named, checkable rule set for calm screens — "one filled button, no boxes in boxes", "checked in light, dark and on a phone" — with the right escape hatch: your design system wins |
| Motion Decompiler | Tool | 👀 Watch it | Turns a screen recording into measured motion — sub-pixel tracking, fitted bezier or spring, copy-ready CSS/GSAP/Motion; a measuring tape for easing, not a teacher |
| Trato Fino | Tool | ❌ Skip it | 2,452 "anti-generic" designs sourced from real sites and 134 famous brands — a look catalogue when the scarce asset is the rule with a reason |
| DesignX (36,306 templates) | Tool | ❌ Skip it | Recommends a scraped template before generating, 46,104 reference images, no repo licence — the volume argument, now with a Hugging Face paper |
---

### Emmett Shine, "AI Makes Your Brand Look Boring" (Every, Thesis 2027)
**Link:** https://youtube.com/watch?v=-wikZCyALUg — published **29 December 2026**, 21:30; @every's post: https://x.com/every/status/2137911522852741344 ; the talk's essay-length sibling (out of window, 15 Dec): https://brandworld.littleplains.com ; transcript summary: https://finance.biggo.com/podcast/dd8c21af31848c2c

**Type:** Idea

**What it is:** Little Planes founder Emmett Shine (New York, ~20 years in brand) takes apart the brand-book-to-prompt workflow: a brand book is written for humans, an agent has to infer the reasoning, so teams should build an "agentic brand system" — markdown rules with the *why* attached, tokens, components — and let every expression (deck, site, ad, product screen, email) be generated from it.

**What's good about it:** The line worth keeping is the diagnosis: *"Slop gets caught, but mid looks competent, so it gets approved. But it's not good."* That is the actual failure mode of AI-assisted design in a professional shop — not the purple gradient, the confidently average page that passes review. His prescription follows from it: document the reason behind every rule and when it applies, because a strategist's nuance ("this brand only talks this way in this situation") never reaches the agent, which then defaults to "mean, median and mode". Three more that hold up: **"fix the system, not the outputs"**; **"consistent doesn't mean identical"** (talking to your mother, your wife and your colleagues the same way would be strange); and drift is compounding — AI compresses the timeline so a team ships forty artifacts in week one and the brand splits into versions. He is also candid about the cost: going all-in on this position in August 2026 lost him more pitches than his entire 20-year career, and the agency still keeps a salaried brand designer on the work.

**Pros:**
- Names the real enemy precisely — competent mediocrity passing review — rather than the obvious slop everyone can already spot
- Practical structure: rules carry reasons and scope, verbal and visual live together, the system is platform-agnostic, and it ships into the tools people already use (Figma, Codex, Claude Code, Airtable)
- Honest about the commercial cost and about what still needs a human; the 24-client test base is at least a real sample
- The format is already the thing this brief has been asking Shareef to write — a rules file — with the one addition that makes it work: the reason column

**Cons:**
- It is a 21-minute conference talk (plus a summary page); no template, repo or example file was published, so the artifact is still yours to invent
- The speaker is selling the service and the position — the agency bundles the system "for free" into every engagement, which is a lead magnet as much as a method
- The "why" gets expensive: writing reasons for forty rules and keeping them current is a maintenance job with no tooling shown
- Physical output is admitted unsolved — door stickers, wayfinding, print-ready files ("bits and atoms") are still the gap, and he offers 2027 as a prediction rather than an answer

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** This is the design director's argument for the file that has been pending for three weeks, delivered with the missing ingredient. Shareef's surfaces are exactly the ones that fail quietly: the Urology Unified Platform is premium dark, one accent, Inter, SVG icons — and an agent extending it makes forty small calls (a 28px icon, a second grey, a shadow nobody chose) that all look "competent" and pass. The installation for this week is small and specific: write the platform's rules as markdown with three columns — the rule, the value, and the reason it exists — so a future agent inherits the judgement and not just the hex code. The same file governs the residency's marketing and Sub-I welcome materials, where "one brand for your team and your agents" is the only way a non-designer producing a flyer stays inside the program's visual language. The talk's sharpest sentence belongs above the file: mid looks competent, so it gets approved — which is why the rules have to be written before the draft, not argued after it.

---

### Anything, Anywhere
**Link:** https://github.com/sarpstar/anything-anywhere — created **26 December 2026**, 32★, MIT; thirty-second reel in the README; watch-it-being-drawn section; "What the code did not draw" section

**Type:** Workflow

**What it is:** A four-minute animated film — a sheet of paper that folds into anything, and the woman who folded it — where all 5,760 frames across twenty scenes are drawn by JavaScript and WebGL2 written by Claude Opus 5.6. No video model, no image generator, no graphics library.

**What's good about it:** The architectural decision is the design decision: *"No movement depends on the frame before, so any frame can be drawn on its own, in any order."* That is the opposite of a generation — it is a clock (`engine/zaman.js` holds every shot with its first and last frame), so any frame of the film can be addressed, re-rendered, kept, and directed. The craft is in the shaders rather than the prompt: one crisp shadow, gouache, ink lines with pressure, the grain of print; a fold engine that creases a sheet layer by layer and closes any object into a packet that opens as something else; figures whose clothes are cut from the body's own surface and posed by where the hands and feet have to be. Performance is stated plainly: 4K at about 0.4 s a frame, forty minutes for the whole film on an M4; the browser player runs at 720p/24fps and the busiest scenes drop to ~19. And the README closes with a section most people would omit — the bodies start from Blender Studio's CC0 base meshes, twelve frames came from elsewhere, the sound is a cloned voice plus ElevenLabs. Provenance is disclosed instead of hidden.

**Pros:**
- Deterministic and frame-addressable — the same shot, the same frame, every time; art direction becomes literal numbers that can be changed and re-rendered
- Real rendering craft in code (print grain, gouache, ink pressure, a paper-fold engine), not a model's impression of craft
- Honest credits and MIT; the staged approach — still frame, then 25-second cut, then full film — is exactly how a title sequence should be pitched to a client
- Renders locally with Node, Chrome and ffmpeg; no vendor, no credits, no queue, 4K output

**Cons:**
- It is one person's bespoke engine (Turkish file names, comments in English) — nothing here is a reusable library you install
- Character work is the weak link: poses and faces are placed procedurally and the busiest shots drop to ~19fps, so it reads at times as motion-graphics more than animation
- A four-minute film is a big bet; the repo proves a method, not that the method is cheap for a 15-second social loop
- The sound pipeline is out of scope and the credits show why — the one part that is not code is the part you still have to buy

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Everything Shareef has been offered this month is a slot machine with better odds. This is the other thing: an animation whose every frame is a function of a number, which means a title card, a logo resolve or a Chapter Player transition can be art-directed down to the easing and the grain, re-rendered at 4K, and kept consistent across a hundred social cuts without a single model rolling a dice. The transferable rules are concrete: build the clock first (shot, first frame, last frame); make every element a function of time so any frame can stand alone; put the texture in shaders — one shadow, paper grain, ink pressure — because that is where the "premium" actually lives. For the residency's marketing creative this is the clean path to motion that looks made rather than generated, and the README's honesty section is a model for how the program should label what a machine made and what a person did.

---

### Taste Lab
**Link:** https://github.com/faizm10/taste-lab — created **30 December 2026**, 4★, MIT; live: https://tastelab.faizm.ca ; benchmark: https://tastelab.faizm.ca/showcase · docs/benchmark.md

**Type:** Tool

**What it is:** You pick favourites in 12 or 24 side-by-side design comparisons; a tiny local model predicts the choices you have not seen yet; the output is a `TASTE.md` plus design tokens that Claude Code, Codex and Cursor read before they design anything. A "Taste Studio" then lets you set exact colours, type and spacing on live pages and export profile plus tokens, and something called Drop will build a profile from your own references.

**What's good about it:** The elicitation method is the right one — pairwise comparison ("which of these two?") beats adjectives, which is exactly what the brief has been arguing about "warm" and "premium" for weeks. The output is a portable file with confirmed and guessed kept apart, and it explicitly separates what you picked from what the model inferred. But the benchmark is the reason to keep it on the list: six sites built with and without a profile, matching 96% of the stated taste versus 42% without, and then the sentence no vendor writes — *"They were not better made: a blind model judge preferred the craft of the plain page in 8 of 12 pairs. A profile gives an agent your taste, not more skill."* That is the cleanest statement yet of the difference between compliance and craft, and it is published by the tool's own author.

**Pros:**
- Pairwise comparison instead of prompt adjectives; the result is checkable rather than vibed
- Separates confirmed picks from guesses, and exports a reviewable file plus tokens rather than a hidden setting
- Publishes a negative result about itself (craft unchanged, judge preferred the plain page in 8/12 pairs) with the pairs visible
- Runs locally with no account; picks stay on the device

**Cons:**
- 4★ and two days old; the benchmark is self-run, n=6 sites and 12 pairs, judged by a model
- "Taste" here means preference over looks, not judgement about them — it cannot tell you a layout is wrong for the content
- Sixteen of its looks come from a library of other companies' sites (Vercel, Linear, Nike, Ferrari), which is a fast route to looking like someone else
- A profile can freeze a style: the same mechanism that stops drift also stops the occasional deliberate break

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** This is the missing measurement for the written-rules-file project, and its own numbers say how far to trust it. Run the 12-comparison version on Shareef's own surfaces — premium dark, one accent, Inter, the Chapter Player's light theme — and see whether the profile it produces matches what he actually picks when he is editing by hand. If it does, the file has a second half: not only the rules he wrote, but the preferences he could not articulate. The 8-of-12 craft result is the guardrail. Which is the same lesson as yesterday's: a profile raises likeness, not quality; the judgement still has to be supplied by a person with a wall, a print and two metres of distance.

---

### ux-playbook
**Link:** https://github.com/mys1erious/ux-playbook — created **29 December 2026**, 50★, MIT; live demo: https://mys1erious.github.io/ux-playbook/ ; install: `npx skills add mys1erious/ux-playbook`

**Type:** Tool / Skill

**What it is:** An agent skill (also a Claude Code plugin) that changes what a coding agent builds: "your coding agent builds screens that are calm, clear and fast." It ships as rule files — structure, starting, slow work, review and results, look, motion, checks — each with a one-line principle and a picture, plus a set of demo apps made with it.

**What's good about it:** The rules are named and checkable rather than aspirational: *"What needs you comes first"*, *"One box to start, instead of a form"*, *"Watch it being made, instead of a spinner"*, *"Click on the problem, instead of describing it"*, *"One filled button, no boxes in boxes"*, *"Icons over sentences"*, *"Undo over 'Are you sure?'"*, and the closing check — *"Checked in light, dark and on a phone."* Each links to its own reference file, and the whole thing is short enough that an agent can hold it. Two honest design decisions stand out: the canonical "before" example is 34 boxes becoming 2 on a booking page, and the skill says plainly that if your project has its own design system, *that one wins* — which is the correct hierarchy, and rare in a taste skill.

**Pros:**
- Rules with names, one-sentence justifications and before/after pictures — readable by a person and enforceable by an agent
- Bakes the three-viewport check (light, dark, phone) into the workflow instead of leaving it to review
- Defers to the project's existing design system, so it does not fight a platform's tokens
- One-command install; works as a skill or a plugin across Claude Code, Cursor, Copilot, OpenCode, Windsurf

**Cons:**
- A consumer-product worldview ("calm, clear and fast") that assumes the answer is fewer elements; a urology dashboard needs dense tables, trend lines and status colour, and none of that is the skill's subject
- 50★ in three days is attention; there are no measured outcomes, only demo apps whose content is invented
- Single-author, no version history, no changelog; rules are opinions presented as rules
- Its visual defaults (one filled button, no boxes in boxes) can flatten exactly the intentional hierarchy a clinical screen needs — an accent that means "abnormal" is not decoration

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The useful half is the checklist, not the defaults. Shareef's surfaces split cleanly: the Sub-I welcome materials and the Big Reef Chapter Player are consumer-facing pages that would benefit from "one box to start", "watch it being made" and the light/dark/phone check; the Urology Unified Platform is a dense clinical tool where most of these rules would be wrong and the project's own system must win — which the skill itself concedes. The move this week is to read the eight rule files as a vocabulary, steal the three "clear" ones (no boxes in boxes, icons over sentences, undo over are-you-sure), and leave the consumer minimalism behind. Anything installed should be pinned and reviewed, because an unattended skill that "makes screens calm" will also strip the information density the program needs.

---

### Motion Decompiler
**Link:** https://github.com/DhruvGondaliya05/Motion-Decompiler — created **26 December 2026**, 3★, MIT; live: https://dhruvgondaliya05.github.io/Motion-Decompiler/

**Type:** Tool

**What it is:** A browser-only tool that turns a short screen recording of a UI animation (2–5 s, MP4/MOV/WebM) into measured motion data: you box the moving element on a resting frame, it tracks position, then fits a Bézier curve or a spring, and exports CSS, GSAP, Motion or JSON code. No uploads, no account, no API key.

**What's good about it:** It measures instead of guessing. Position tracking is benchmarked at 0.01–0.05 px average error across linear, CSS ease, custom overshoot Béziers, bouncy and critical springs, and holds through 30 fps captures, uneven frame timing, a 24 px element, textured backgrounds and 140 kbps compression; the fit uses Nelder–Mead with a Huber loss, and the app shows the residuals per frame so you can see where it slipped rather than trusting a number. Output goes to CSS `linear()`, GSAP and Motion, plus a "Screen scale" and "Slow-mo" control so the preview matches the recording. Local and offline: WebCodecs decode in a worker, nothing leaves the machine.

**Pros:**
- Publishes per-case error tables and per-frame residuals — evidence, not vibes
- Exports to the code you will actually ship, with live preview at real screen scale
- Works offline with no upload, which is the correct default for anything screen-recorded from a program's own interface
- Lets you hand-edit a slipped frame and re-track — the drag-to-fix correction is the right UX

**Cons:**
- 3★ and three days old; one element per clip, 2–5 seconds, and the README's own advice (hold still, one animation per clip, 60 fps) means real-world use needs a disciplined capture
- Its benchmarks are synthetic H.264 clips generated by its own Test Lab; it admits real phone recordings are harder, so treat the numbers as a ceiling
- A measuring tape, not a teacher: it cannot tell you that an easing is wrong for the brand, only what easing was recorded
- Reverse-engineering someone else's animation is a fine way to learn and a poor way to source a design system

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The Unified Platform will eventually need one motion vocabulary — two or three durations, one or two easings, a spring for the one thing that should overshoot — and the way that goes wrong is that every card gets its own guess. This tool is how you turn that vocabulary from adjectives into numbers: record a transition you already trust (a sheet, a drawer, a toast), measure it, and write the fitted curve into the token file beside the colours and the shadow values. On the Big Reef Chapter Player's lighter theme it is the same job in reverse — check that the animation on screen is the one that was specified. It does not decide anything; it makes the decision inspectable, which is what the platform's handoff has been missing.

---

### Trato Fino
**Link:** https://github.com/ailsonjrf/trato-fino — created **28 December 2026**, 29★, MIT; live: https://ailsonjrf.github.io/trato-fino/ (interface in Brazilian Portuguese, with an English note in the README)

**Type:** Tool

**What it is:** "The end of generic design: 2,452 designs ready to send to your AI." You pick a design, see it applied to a finished site, download a `.zip` containing a `DESIGN.md` and design tokens plus a ready-written prompt, and paste it into Claude, ChatGPT, Cursor, Lovable or v0. Collections: 1,161 real websites, 738 Japanese sites, 200 phone apps, 134 famous brands, 127 theme presets (Hallmark, tweakcn, daisyUI) and 92 named styles such as neobrutalism, aurora and Bauhaus, sorted into ten shelves.

**What's good about it:** The deliverable format is right and worth copying: `DESIGN.md` plus tokens plus a prompt, previewed on a composed page rather than a thumbnail — not a screenshot to imitate but a written specification. The live previews (site, dashboard, store, magazine, app) show a design doing a job rather than sitting in a grid, and there is no signup. It also proves demand: this is the third "anti-generic" catalogue to appear in a week, which says the default look is being felt by people who cannot name it.

**Pros:**
- The output is a file plus tokens plus a prompt — the correct handoff format for an agent
- Previews are shown on finished pages, so you judge the design in context
- Free, MIT, no account, and generous about how many designs you take
- Ten shelves and search ("café", "advogado", "azul escuro") make a large library navigable

**Cons:**
- It is a look catalogue with a marketing line attached: the mechanism is "pick one of 2,452", which is the generic process with better options
- 1,161 "real websites", 738 Japanese sites and 134 famous brands with no provenance or permission model stated in the README — for a hospital program, "apply the Linear look" is a brand and legal hazard, not a shortcut
- No reasons: you get the values, not why this weight, this spacing, this accent — the exact thing the brief says is scarce
- A firehose invites browsing; 2,452 options is how a designer stops directing and starts shopping

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** The pitch is anti-generic and the method is the generic one in a bigger box: choose a style, apply it. The tell is the collection list — real websites, Japanese sites, famous brands — which is a scraped corpus of other people's design decisions, offered as a way to look less like everyone else. Shareef's work does not need a catalogue of 2,452 looks; it has one brand, one dark platform with a single accent, and a Chapter Player with a light theme. What it needs is the reason each rule exists, which no library can supply. Worth stealing: the `DESIGN.md` + tokens + prompt packaging, and the live-preview-in-context idea — both of which belong in the platform's own rules file rather than behind a browser of other companies' sites.

---

### DesignX
**Link:** https://github.com/Aixio-AI/DesignX — created **20 December 2026**, 47★, no licence stated, pushed **1 January 2027**; paper: "DesignX: Coding and Generation for Recommendation-Based Visual Design", Hugging Face daily paper 30 Dec (18 upvotes); write-up: https://explainx.ai/blog/designx-aixio-agent-skill-36306-design-templates-editable-pptx-decomposition-github-december-2026

**Type:** Tool

**What it is:** An agent skill and searchable design library: 36,306 templates across 163 design types, 46,104 reference images and 1,560 multi-page templates. You describe audience, format and copy; the agent returns ten matching layouts with a reason for each; you paste a template ID; the agent applies its composition, typography and colour instructions to render your content. It also splits flat images into editable PowerPoint.

**What's good about it:** The inversion is legitimate: retrieve first, generate second. Each suggestion carries an ID, previews and a reason to choose it, and the agent is told to exclude templates already shown or to work from the brief after the catalogue search — which is a more honest UX than a prompt box pretending to invent. The engineering is tidy: code on GitHub, templates on Hugging Face and ModelScope, because a million templates at ~5 MB each would be five terabytes, and preferences kept in a local SQLite file.

**Pros:**
- Recommendation-first with reasons and IDs is a defensible model: you choose the composition, the model executes it
- Preference memory and a local template registry; search works without an image generator
- Real infrastructure — catalogue, coarse-to-fine retrieval, a paper with a benchmark
- The code/data split is a pattern worth copying for any large asset library

**Cons:**
- 46,104 reference images from unnamed sources, no repository licence, and the write-up itself warns to check that output "does not copy a recognizable design too closely" — that is a rights problem, not a footnote
- 36,306 templates is the volume argument again — the third such library in a week, after Stylokit and Trato Fino
- Recommendation against a scraped corpus optimises for the median of the corpus; "proven layouts" is how every deck starts to look the same
- Flat-image to editable-PPTX is a reformatting trick, not craft, and it is the part most likely to land in a faculty meeting

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** A hospital residency program's marketing cannot rest on a template whose rights are unstated, and the tool's own documentation concedes the copying risk. Set the licensing problem aside and the design problem remains: recommendation from 36,306 scraped layouts is a faster route to the same deck, the same poster and the same social card, which is the sameness Shareef is trying to leave. The one idea worth keeping is the interaction — show ten options with a reason, let a person choose, then generate — because that is the decision-list habit from 31 December with a preview attached. Build it against six layouts you know are right, not thirty-six thousand you do not.

---

## Slop Radar
- **The catalogue returns.** Stylokit (7,644 icons, 30 Dec), Hemoglyph (10,431 animated icons, 29 Dec), DesignX (36,306 templates, 30 Dec) and Trato Fino (2,452 designs, 28 Dec) all landed in one week. A number in the headline is a volume argument, and volume is the one thing a careful designer never lacks.
- **Recommendation as a substitute for direction.** "Shows ten matching layouts with a reason" sounds like art direction and functions like a menu; the median of a scraped corpus is still the median.
- **The advertorial in editorial clothes.** Digital Trends' 30 Dec "the work between an AI image and a finished design" reads as a craft essay and is paid contributor content for Hue AI — check the footer before citing it anywhere.
- **Prompt-post polish, still.** The in-window X index (Dec 6–22) is full of 900-word "editorial art poster" prompts with mandated ivory, champagne and museum-style typography. The specification is elaborate and the result is identical: the same serif, the same grain, the same "intelligent visual essay".
- **Model-release chirp.** "Nano Banana 3" prompt threads are already circulating; a new model is not a new design idea, and the brief's question stays "does this give you another way to make something, or decide for you?"

## Overall Assessment
The last three weeks of this brief converged on a file, and this week the argument arrived from the industry's own mouth: a brand book is written for people, an agent has to infer the reasoning, and the failure that follows is not slop — it is competent mediocrity that gets approved. The week's best finds all say the same thing from different directions. Shine's talk supplies the format (rules with reasons, one brand for the team and the agents, fix the system not the outputs). Anything, Anywhere shows the ceiling of the approach — 5,760 deterministic frames, print grain in shaders, no video model anywhere — and is honest about what a person still drew. Taste Lab publishes the sharpest evidence of the limit: 96% taste match, but a blind judge preferred the craft of the plain page. Motion Decompiler turns "smooth and premium" into a residual chart, and the two skips — 2,452 designs and 36,306 templates — are the same reflex from the other side, buying an option instead of writing a rule. The single highest-leverage move for Shareef this week is unchanged and now has its missing column: write the platform's rules file with the *reason* beside every value, then put three numbers into it that came from measurement rather than adjectives — the accent hex, the one easing, the shadow — and run one Taste Lab session to see whether the file already knows what he would have picked.
