# AI Design Intel — December 31, 2026

Sources scanned: X (4 `site:x.com` phrasings via web_search; one in-window craft post cleared the bar — Thariq Shihipar, 26 Dec — confirmed by extracting the status URL and its embedded text; the rest were either out-of-window — @notjazii 28 Nov, @chalaska 17 Dec, @newincreative 11–13 Dec — or prompt-account filler, e.g. @RockGrokAI's isometric "design sheet" prompt), Reddit (JSON API blocked on all six subs — `hot.json` returned the HTML "Blocked" page instead of JSON, datacenter IP; fell back to web_search for r/graphic_design and r/UI_Design, which returned undated threads and nothing verifiable in-window, so no Reddit item today), HN (hnrss newest "AI design" — the "typography" feed returned 502 — plus HN Algolia `search_by_date` inside a 7-day window, `points>3`, across design / typography / figma / generative art / AI design / brand / motion design), GitHub API (repos created after 2026-12-24; core search plus topic runs: generative-art, design-tools, typography, figma, image-generation), Google News RSS (10 queries, filtered programmatically to items from 24 Dec onward). Note: `/workspace/last30days-pro/last30days.py` does not exist on this box, so the aggregator step ran as its three constituent sources. **Not re-covered:** Community Sans (already judged in the 20–24 Dec runs; today's news is only a 1 Jan release date), Bleed (30 Dec — but its open-source self-hosted sibling is covered here as an update), Astryx and the Creative Bloq typography-trends / best-logo pieces (29 Dec), the Guardian bakers story and Stylokit (30 Dec). **Dropped for being outside the window:** "When UI design actually cared" (HN 28 Dec, 4 pts — but the article's own image paths date it to early 2026, so it is a re-surfacing, not a new piece), the "one image → 3D city in Blender with Claude" demo (GameGPU, 30 Dec — asset-generation megashowcase with no art-direction control), and Figma's stock/CEO-forecast coverage (business news, not craft). Candidates considered: 44. Passed the bar: 7.

## Executive Summary
| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Thariq Shihipar's "list the taste decisions you didn't ask for" prompt (X) | Prompt / Technique | 👀 Watch it | One sentence that turns a finished draft into a reviewable menu of forks — the measured catch is that the draft itself does not get better |
| OpenGame's scrape of the Game UI Database (Kotaku) | Idea | ✅ Adopt it | Six years of real screens, doctored by AI into fake games with unsearchable fake tags — the cleanest proof that a fake reference destroys the thing it was copied from |
| Canva Cut Through report, via Inc. (74% / 79% / 78%) | Idea | ✅ Adopt it | The number to put in front of anyone who asks why craft matters: 74% lose interest in brands that feel overly AI-generated, 79% are drawn to handcrafted |
| "The best designs I saw this year weren't on screens" (Creative Bloq) | Technique | ✅ Adopt it | The cheapest anti-sameness move available: print it, pin it to a wall, walk past it — because screens are where everyone's references converge |
| blooddesign / Designyard | Tool | 👀 Watch it | The MIT, self-hosted, Git-folder edition of the Blood-language design canvas — with contrast, overflow and spacing checks built in |
| "2026 was a strange year to be a digital artist" (Creative Bloq) | Idea | 👀 Watch it | Supplies the test to apply to every tool: does it give you another way to make something, or does it make the decision for you? |
| GFlow4AI | Tool | ❌ Skip it | 2,142 stars in two days for a Chrome-driving queue that rotates Google accounts and can strip the Gemini watermark — throughput machinery aimed squarely at more of the same |

---

### Thariq Shihipar's design-decision prompt (X)
**Link:** https://x.com/trq212/status/2136923689232855137 — posted **26 December 2026**, 8:34 PM; ~23.5K likes, 1.77M views; follow-up thread with an example output at https://x.com/trq212/status/2136923893533376975 · tested independently by Sulat: https://news.sulat.com/2026/12/27/design-decisions-prompt/ · re-run on Opus 5.6 by Baoyu (e-acc.ai item, 28 Dec)

**Type:** Prompt / Technique

**What it is:** A single instruction Shihipar (now at OpenAI, previously the Claude Code team) appends to a coding-agent prompt: *"while implementing this, keep a running list of the taste and design decisions you run into that weren't in my prompt. Output them for me at the end, along with the other options you considered for each one."*

**What's good about it:** It names the actual failure mode of agent-made design — the model makes hundreds of small calls (name, town, price, palette, caret colour) that are never externalised, so the result is "correct" and subtly off-taste, and you have no vocabulary to critique it. Converting the draft into a numbered menu of forks moves the review up one level: you critique decisions, not pixels. The independent test is unusually honest about both halves. Sulat ran three briefs four times each way: the first drafts came out *much the same* with or without the line (honey farm in Vermont 4 of 4 in both; named Clover Hill 3 of 4 without, 4 of 4 with). What changed was the reply — 12 to 16 decisions listed with alternatives, vs. zero; the late-fee answer surfaced a $380 charge that the unprompted version had also assumed but not shown; adding "number the decisions and letter the options" reduced the human's next message to `1b, 9b`, which took a script's total from $426 to $56. Baoyu's Opus 5.6 re-run found the list is always written at the end, not during, and that thinking tokens rise ~70% and cost ~36% for it.

**Pros:**
- One sentence, no harness, no install — works in any agent that can produce a page today, and can be dropped into an AGENTS.md so it runs on every job
- Turns subjective design review into a numbered decision log with the rejected options written down — which is the same artefact an architecture-decision record is, applied to taste
- Forces the model to state what it assumed about *facts* too (names, places, prices), which is where the embarrassing errors live
- Independent measurement exists, both for and against, so the claim is checkable rather than vibed

**Cons:**
- The draft does not get better. Eight first drafts across two briefs were near-identical with or without it — this is a review instrument, not a taste upgrade, and anyone selling it as an anti-slop fix is overselling
- The list is self-reported. A model that makes a choice it did not notice will not list it; Baoyu found only about a fifth of listed alternatives had been weighed before acting
- Costs ~70% more thinking tokens and ~36% more money per run, and adds a long table to read at the end of every task
- It moves the work to the human: if nobody reads and answers the list, it is pure overhead

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The strongest form of this idea is not the prompt, it is the habit it forces: never accept a screen from an agent without a written list of what it decided on your behalf. That is exactly the Urology Unified Platform's exposure — premium dark, one accent, Inter, SVG icons, dozens of screens extended by agents, where the failure is never "no design" but an agent quietly picking a 28px icon, a new shadow or a second grey and nobody noticing until review. The measured evidence says the line will not make the screen better; it will make the *review* possible, which is what a design director is for. Put the numbered version in the platform's agent instruction file with the rule the test ended on: check the list for facts before taste. Then, once a week, keep the answers — the list of forks Shareef picks from is the raw material for the written rules file this brief has been circling for three days.

---

### OpenGame's scrape of the Game UI Database
**Link:** https://kotaku.com/vibe-coded-website-steals-6-years-of-work-from-beloved-game-ui-database-i-wont-lie-this-felt-like-a-knife-in-my-chest-2001014812 — Kotaku, Ethan Gach, **30 December 2026**; original: https://www.gameuidatabase.com/ ; creator's post: https://bsky.app/profile/eddcoates.bsky.social/post/3n5tbzinwlc2p (29 Dec, 4.9K likes)

**Type:** Idea

**What it is:** OpenGame, an AI-forward web-games platform that launched in early November, published a "Game UI Database" that has the same name as Edd Coates's six-year-old Game UI Database — scraped from it, with the screenshots run through AI (Nano Banana 2 for images, Veo 3.1 Fast for video) so that real games became invented ones, and tagged by hand-waving instead of by a controlled vocabulary.

**What's good about it:** The specifics make it the best-documented anatomy of an AI-rewritten reference library yet. Look up *Balatro* on the real database and you get tagged, searchable, cross-referenced screens with colour palettes, visual properties and alt text. On the copy you get *Joker Hand Decision*, a game that does not exist, an unsearchable description, Balatro's deliberately lo-fi art called "minimalist", its viewpoint called "mixed", and a "Hypnotic CRT-warped neo-retro pixel-card minimalist arcade" word salad with no tags on any of it. Every element is inaccurate or a dead end, which defeats the one purpose a database has. And the motive is stated in the output: the generated screens say which model made them. Coates's line is the one to keep — "Six years of work stolen from me without my consent, because theft is all they know" — and Kotaku's framing is the design lesson: "Generative AI devalues creative labor in favor of unserviceable design."

**Pros:**
- Gives a named, checkable example of what "the model redrew it" costs: a reference that is no longer evidence of anything
- Shows the specific corruptions — fabricated game names, wrong descriptor words, tags that cannot be searched — so the failure is diagnosable rather than a general complaint
- The original is free and excellent, so the comparison is available to anyone in ten seconds
- Quotes Don Norman to close: it is not our duty to understand the arbitrary dictates of machines

**Cons:**
- Games-industry tabloid framing; a reader could dismiss it as a plagiarism spat rather than a craft argument
- The remedy offered is "use the real site and these two alternatives" — no method for how to vet a reference you did not make yourself
- No statement from OpenGame beyond the original announcement, so the intent (sloppiness vs. deliberate capture) is unresolved
- It is a screenshot database: the argument transfers to mood boards and icon sets, but the article never makes that jump

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Every AI-assisted design failure in this operation has the same root: the reference and the artifact stop being the same object. Shareef's platform already runs on references he trusts — an SVG icon family drawn to one weight, screens that were tested, a token list. The moment an agent "improves" a reference by redrawing it, the evidence is gone and nobody can tell what the original was. The working rule this article earns is short enough to put in the agent instruction file: **a reference is never regenerated.** Crops, annotations and side-by-side comparisons are fine; a re-rendered, upscaled, restyled or "cleaned" version is a fabrication and must be labelled as one. It applies directly to the Sub-I welcome materials and residency social creative, where a faculty member's photo or a department's logo may be the reference — and to the icon review, where the test is the original 16/24/32px render, not a model's impression of it.

---

### Canva's Cut Through report, via Inc. (74% / 79% / 78%)
**Link:** https://www.inc.com/jason-aten/canva-just-confirmed-what-everyone-already-knew-people-hate-stuff-that-looks-like-ai/91460556 — Jason Aten, **28 December 2026**; primary source: https://www.canva.com/newsroom/news/cut-through-report-1/ (30 November 2026, with The Harris Poll, n=2,827 across seven markets)

**Type:** Idea

**What it is:** The number-and-sentence version of the anti-slop argument: 74% of consumers say they lose interest in brands that use too much AI-generated content, 79% are drawn to content that feels handcrafted and human, 78% would pay more for a brand that feels authentic. Inc.'s column puts it bluntly — "people hate stuff that looks like AI, and it reflects poorly on your business" — and the report behind it adds the part that matters for anyone running a design system.

**What's good about it:** Aten's framing is the useful one: the "Jurassic Park Problem" turned around — just because you can generate a flyer in a chat window does not mean you should, and the coffee-shop example lands because the shop has actual coffee to photograph. But the report's governance numbers are the stronger find: 92% of C-suite call brand consistency critical for the next 24 months, yet only 51% say clear brand guidelines exist, 54% approved templates, 42% a central asset library; only one in four organisations is design-led; two-thirds of the people now making visual content have no design training and are using tools that "default to generic". The report's own conclusion is the brief's thesis in a vendor's words: "Scaling what people can create without scaling the brand and craft underneath risks turning more into more of the same, a race to the middle."

**Pros:**
- A large, named, citable study (2,827 people, seven markets, Harris Poll) — usable in a faculty or leadership conversation without sounding like an aesthetic opinion
- The 74 / 79 / 78 trio is the whole case in three numbers, and the pay-more number turns craft into money
- The governance gap (92% say it matters, ~half have the basics) is an argument for written rules rather than more tools
- Independently useful: "brand consistency" read as *distinctiveness* rather than *sameness* reframes the usual complaint about guidelines

**Cons:**
- Published by Canva, whose product is the thing doing the defaulting; the incentive is to sell governance, and the report is a lead magnet behind a download form
- The "overly AI-generated" question is a feeling, not a definition — nobody in the study is telling you which tell they noticed, so the finding cannot be operationalised directly
- Inc.'s column is a 600-word opinion piece that adds one analogy to a month-old report; nothing here is new after the first paragraph
- Survey-of-consumers methodology: stated preference about "authenticity" is a well-known weak predictor of actual purchase

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** This is the ammunition, not the method. Shareef's marketing and social creative for the residency programme, and every Sub-I welcome packet, are judged by people who have been trained by two years of feed content to smell a template — and 74% is the first number that says so out loud. The single practical use is a plain-language line in the materials themselves and in any brand conversation: we make the artwork we can actually stand behind, and the difference is visible. But the report's real gift is the 51%: the thing almost nobody has is a written system that lets non-designers produce work that still adds up to one brand. That is precisely the file for the Urology Unified Platform — accent colour, Inter, icon weight, shadow values, the five things agents get wrong — and a vendor study now supplies the business case for writing it.

---

### "The best designs I saw this year weren't on screens" (Creative Bloq)
**Link:** https://www.creativebloq.com/news/the-best-designs-i-saw-this-year-werent-on-screens-and-we-can-all-learn-something-from-that — Tom May, **31 December 2026**

**Type:** Technique

**What it is:** A year-end essay arguing the most memorable design of 2026 was all physical: Simon Weisse's 1,500-hour miniature De'Longhi coffee-shop machines at Milan Design Week, Nazareno Biondo's life-size marble Vespa in an Ibiza club garden, a gallery wall of volunteer work at Ostend's Crystal Ship festival, a peeling-walled artist collective in Reggio Emilia — and none of it would have survived a scroll.

**What's good about it:** The diagnosis is one sentence and it is aimed at everyone reading a design brief on a laptop: "Typically, we find our references on screens, make our work on screens, present it on screens, and judge everyone else's work on screens too. Then we wonder why so much of it looks the same." The examples are chosen to prove the point rather than decorate it — Weisse admits that on a film set "we cheat all the time", supergluing what breaks, but in a public window there is nowhere to hide; a marble scooter held the attention of a 3am club crowd. And the prescription is free and specific: go to a degree show, a museum, the sign-painter down the road; print your work out, stick it on a wall and walk past it; pick up the packaging you are competing with and see how it feels in your hand.

**Pros:**
- Names the mechanism behind visual sameness — shared reference pool, shared tools, shared screen — rather than blaming AI
- Costs nothing and can be done this week: print a screen, pin it, look at it from a metre away, then again in the morning
- The physical examples are real and attributed, with hours and materials attached (1,500 hours; solid marble), so craft is measured in labour rather than asserted
- A rare design piece that prescribes an *action* instead of a posture

**Cons:**
- Same author, same outlet, same week as his 22–23 Dec graphic-design trends and 29 Dec typography-trends pieces — three year-end essays with overlapping quotes
- Sentimental in places: "you can't cheat in person" is a claim about attention, not evidence, and press-trip anecdote is doing a lot of work
- No method for the screen-bound reality of the job — Shareef's platform is a screen; the essay offers no bridge beyond "go outside"
- Says nothing about AI at all, in a brief about AI-assisted design; the link is inferred, not argued

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** The brief's whole purpose is escaping the generic look, and the least fashionable cause of that look is that every reference everyone has is the same ten thousand images in the same feeds. The one-hour version for Shareef is exact: print the Unified Platform's dashboard and a Sub-I welcome card at 100%, pin them to a wall, and look at them from two metres — where a premium dark UI either reads as composed or as a screenshot of a template, and where Inter at the wrong scale is obvious. Do the same with the Chapter Player's light theme, which has to survive the same test on paper. Then make the balancing move: the residency's social and marketing creative should be built from something physical that was actually looked at — a printed proof, a real sign, a real instrument, the OR's own materials — because that is the one input a room of competitors cannot copy.

---

### blooddesign / Designyard
**Link:** https://github.com/anything-that-has-blood/blooddesign — live: https://designyard.app/try (no account) · docs: https://anything-that-has-blood.github.io/blooddesign/docs/ · created **26 December 2026**, pushed 30 Dec, MIT, 5★; Show HN **30 December 2026** (6 pts) · **previously covered, new:** Bleed (30 Dec) — this is the open-source, self-hosted edition in the same Blood-language estate, plus a hosted service and a checks layer

**Type:** Tool

**What it is:** A design tool where you and an AI model work on the same canvas. Full editor — layers, auto layout and grids, pen, boolean shapes, components with variants, shared values for colour and size, your own typefaces — plus phone/tablet/desktop frame versions that keep only their differences, click-through "Play" with transitions, and checks that find text with too little contrast, text that does not fit, and uneven spacing.

**What's good about it:** Three things yesterday's Bleed write-up could not promise. First, **checks**: contrast, overflow and uneven spacing flagged inside the tool, which is the machine-readable taste that the platform actually needs and the one thing neither Figma nor an agent review reliably catches. Second, **a design is a folder of text files in Git** — branches, merges, and review in a pull request — so the design and the code live in one history and no one works from a stale copy. Third, it is genuinely self-hostable: `blooddesign local` on one machine, no account, no key for the agent, and `claude mcp add --transport http blooddesign http://localhost:8080/mcp` to connect Claude Code, Codex or Cursor; or a container for a team. Figma import, web-page import, export to responsive HTML, React with your own components, or a Godot 4 scene; PNG/JPG/WebP/PDF/SVG and editable slides.

**Pros:**
- Contrast, fit and spacing checks ship in the editor — the rare AI-era feature that enforces a rule rather than producing an option
- Git-native with pull-request review; the design file and the production code cannot drift
- Self-hosted and local-first, MIT; designs stay on the machine, no account, no vendor lock
- Agent layer is model-agnostic (Anthropic, OpenAI, Gemini, Mistral, OpenRouter, or local) and the same layers the agent draws are the ones you edit

**Cons:**
- Written in Blood on Bloodline, a language nobody else uses, and the README says plainly that the language is early and its cryptography unaudited — an adventure for a production system
- 5★ and a Show HN with 6 points; the hosted Designyard is "without limits for now", which is not a business model or an SLA
- The checks are three rule types, not a design system: nothing about type scale, grid alignment, token usage or icon weight
- Import/export fidelity against a real Figma library and a React codebase is unproven; "Import from Figma, with components and values" is a claim, not a test report

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The design-director case for this family is not "replace Figma", it is that the file should carry written taste. blooddesign is the first version of that idea Shareef could actually read: MIT, self-hosted, a folder of text in Git, and checks that fire on the exact three things that break a dark, single-accent, Inter-based UI — grey on dark falling under contrast, a label that overflows a fixed card, and spacing that stops being a rhythm. For the Urology Unified Platform it is a 20-minute experiment, not a migration: open designyard.app/try with the platform's accent, Inter and one dashboard screen rebuilt at desktop and mobile, and see whether the contrast and fit checks catch what the design review caught last month. Whatever happens to the tool, the checks list and the Git-folder idea are worth stealing — and the icon-set review, with its 16/24/32px discipline, already has a home for it.

---

### "A year in review: 2026 was a strange year to be a digital artist" (Creative Bloq)
**Link:** https://www.creativebloq.com/news/a-year-in-review-2026-was-a-strange-year-to-be-a-digital-artist-and-ai-wasnt-the-only-reason — Ian Dean, **30 December 2026**

**Type:** Idea

**What it is:** Creative Bloq's Digital Arts & 3D editor looks back at a year in which the conversation moved from "what can AI do" to what happens to the people who make things: AI-generated client references, a D&AD report warning that studios are cutting away the junior training ground, Adobe Illustrator's Turntable turning one vector illustration into up to 74 editable views, and concept artist Daniel Porto arguing AI amplified his twenty years rather than replaced them.

**What's good about it:** It supplies a test Shareef can apply to any tool in one breath: "there's a difference between a new tool that gives you another way to make something and one that makes decisions for you, and I want to see more of the former in 2027." That single sentence sorts almost everything this brief has covered in December — Turntable, MotionMaker, a motion skill that measures its own film, a prompt that decides the caret colour. The D&AD point about juniors is the uncomfortable one worth keeping: the first jobs are the production tasks, and removing them removes the path that produces experienced designers. And the closing line — "the more technology we get, the more I find myself looking at the work that doesn't feel technological at all" — is the year's most honest mood.

**Pros:**
- A usable criterion for adopting or rejecting a tool, stated in plain language rather than jargon
- Concrete named examples with numbers: 74 editable views from one illustration; the D&AD report on the junior pipeline
- Quotes a working concept artist who uses AI deliberately and still insists he directs and fixes it — a position most coverage refuses to allow
- Balances the excitement with the costs named plainly (scraping, energy, the possibility of being replaced) without turning into a sermon

**Cons:**
- A year-in-review roundup: several of the items it cites were covered in this brief months ago and there is nothing new in it
- Broadcaster's overview rather than a technique; no instructions, no workflow, nothing to try this week
- The D&AD finding is reported second-hand — the numbers that would make it usable are in the report the piece links to, not the piece
- Ten paragraphs of mood where two would do; the "hope we don't lose sight of that in the rush" ending is a wish

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** An idea, not a tool — so "watch" means keep the test. Shareef's surfaces are extended by agents all week: a skill generates an animation, a tool proposes a palette, a prompt names a brand. The single question that keeps the work art-directed is Dean's: is this giving me another way to make something, or choosing for me? Applied to the Urology platform, it argues for tools that propose and let him pick (the decision list above) and against anything that just ships a screen. Applied to the residency's marketing and Sub-I materials, it is the argument for keeping the frame, the type and the final composition in his hands while agents handle the drudgery. It also pairs with yesterday's highest-leverage move: the written rules file is what turns "makes decisions for you" into "decides inside bounds I set".

---

### GFlow4AI
**Link:** https://github.com/andrew-babo/gflow4ai — site: https://gflow4ai.andrewbabo.com/ · created **29 December 2026**, 2,142★ in two days, MIT, Windows 10/11 x64 + Chrome; public beta 0.5.15, unsigned installer

**Type:** Tool

**What it is:** A Windows app that turns your own Google Flow accounts into a creative studio — prompt box, durable queue, local library — and lets Claude, ChatGPT, Cursor or any MCP/REST agent drive it. Each "profile" is one Google account with its own real Chrome and optional proxy; the app submits the job through the Flow website, downloads the finished image or video, and can rotate batches across profiles.

**What's good about it:** It is not a thin wrapper, and the engineering is more honest than most: 700+ tests, CI, credit estimates and per-job/per-day caps that stop a job at zero credits spent, a queue that survives restarts and never double-submits a job Flow already accepted, and 14 MCP tools. It closes Chrome between jobs and reopens it on demand. The README also states its own risks without being asked — the unsigned installer, the fact that it drives the Flow site and breaks when Google changes it ("It did in December 2026; 0.5.13 followed"), and that "Google may restrict accounts that use automation."

**Pros:**
- Genuinely well-built plumbing: queue, retries, credit guards, per-profile isolation, CI, documentation
- Model-agnostic on the agent side — anything that speaks MCP or REST can drive it
- Honest about fragility and account risk rather than promising an API that does not exist
- Cheap way to get an agent to produce 3–15 second clips from your own existing account credits

**Cons:**
- It is throughput machinery. Nothing in it improves a frame, a palette or a composition; its whole value proposition is volume — "twenty signed-in accounts should not mean twenty open browsers"
- Multi-account rotation behind optional proxies, plus a switch that "removes the visible Gemini logo from downloaded files", is an integrity problem before it is a design problem — it exists to make machine output look less machine-made
- Windows-only, unsigned, public beta, and it breaks when the vendor's website changes
- 2,142 stars in 48 hours measures how many people want more images cheaply, not whether the images are any good

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** The numbers say people hate work that looks AI-generated — that is the item three sections up — and this tool's best feature is the ability to produce far more of it from twenty accounts at once, with the visible watermark optionally removed. For Shareef's surfaces the failure mode is never too few options: the Unified Platform is a premium dark system with one accent, and the residency's marketing needs three or four art-directed frames, not four hundred generations. A tool that hides provenance is also unusable for anything faculty or applicants will see, at a time when the professional move is to label the machine's part plainly and stand behind the rest. Skip it; if agent-driven image generation is ever needed for a Sub-I moodboard, a single account and a handful of prompts beats a queue.

---

## Slop Radar
- **"The reference, regenerated."** OpenGame's AI-doctored screens turned *Balatro* into a game that does not exist and made every entry unsearchable. Any reference that has been re-rendered, upscaled or "cleaned" by a model is no longer evidence.
- **Throughput sold as craft.** 2,142 stars in two days for a queue that rotates accounts and strips watermarks; the market's default question about AI design is still "how do I make more", not "how do I make it better".
- **Self-reported taste.** A model's list of the decisions it made is useful and it is a claim, not a record — five of six months ago it could not produce one at all, and today it writes the whole list at the end, possibly after the fact. Trust it as a menu, verify it as evidence.
- **"Overly AI-generated" as a feeling.** The 74% finding is a mood with no anatomy: consumers cannot name the tell, which is why the work of naming it — hex values, type scale, shadow tokens, icon weight — has to be done by the designer in writing.
- **The year-end sameness essay.** Three Creative Bloq year-end pieces in nine days, all landing on "everything looks the same" without a method. The diagnosis is now free; the prescription is still the scarce part.

## Overall Assessment
Three weeks of this brief have converged on one argument, and this week it arrived from four directions at once: the problem is not generation, it is the disappearance of the constraint. OpenGame redrew its references and produced something useless; 2,142 people starred a tool for making more images faster; a measured test found that asking an agent to list its taste decisions does not improve the draft, only makes the draft reviewable; and a Canva study reports 74% of people losing interest in brands that feel generated while half of companies have no written guidelines at all. Meanwhile the most useful design writing of the week is not about AI: print it, pin it to a wall, look at it from two metres — because a shared reference pool is why everything on a screen converges. The highest-leverage move for Shareef this week costs an afternoon and requires no install: write the platform's rules down (accent, Inter, icon weight, shadow values, the five things agents get wrong), put the numbered decision-list line in the agent instructions, and print one dashboard and one Sub-I card to judge them off-screen. Tools like blooddesign become worth an hour only after that file exists — the file is the design direction, and everything else is enforcement.
