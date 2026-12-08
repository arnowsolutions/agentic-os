# AI Design Intel — December 6, 2026

Sources scanned: X (**partially available. Five `site:x.com` phrasings returned ~45 posts; every status ID was decoded with the snowflake epoch rather than trusted in search order, which killed most of them — the hits ran 2 Jun → 1 Apr → 23 Nov → 28 Nov → 5 Dec → 27 Oct → 19 Aug → 4 Jun → 22 Apr. In-window: @MrLarus 4 Dec (poster series, judged below as a Skip), @jonson_coder 5 Dec (Google design-skills thread), @achxvi 5 Dec (design-skills tier list), @TheMoneyBadger_ 5 Dec (10 repos listicle), @beginnersblog1 3 Dec (7 repos listicle), @ksa8Turky 3 Dec (portrait-vector prompt), @hakimieiqbal 1 Dec (Blade Runner in UE5). Four of those are listicles or prompt-dumps and were dropped as engagement bait; the two that pointed at real artifacts (Google's stitch-skills, Anthropic's frontend-design) were followed to the primary repo instead of judged as posts. Individual statuses did render through `x.com/i/web/status/...`, which is how the one X item below was verified**). Reddit (**JSON API blocked on all five subs attempted — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `FigmaDesign` each returned an HTML challenge body rather than JSON to one polite request with a browser UA; `StableDiffusion` was not attempted after the pattern held. The `web_search` fallback returned only undated threads, so Reddit contributes no item**). HN (**`hnrss.org/newest` works but its "newest" index for `AI design` is stale — the top hit is 6 November — so Algolia `search_by_date` was used with a hard `created_at_i > now-604800` filter across eight queries: `AI design`, `generative design`, `typography`, `design system`, `art direction`, `AI slop`, `Figma`, `image generation`. ~40 in-window stories read with points; the highest-scoring craft-adjacent one was a Figma engineering post, which is infrastructure, not design. Two Show HN launches are judged below**). GitHub (**REST `created:>2026-11-29` across `ai design`, `generative-art`, `design-tools`, `typography`, `figma`, `image-generation`, ~60 repos read; the `design-tools` and `ai design` queries are now dominated by Windows CAD/crack repacks in near-identical clusters, so topic and name searches were used to recover real work. GitHub supplies two items and kills one**). Google News (**six feeds parsed on `pubDate` with a hard seven-day cutoff — `AI design tool`, `AI typography`, `AI brand identity`, `AI art direction`, `AI slop`, `generative AI graphic design` — ~250 in-window headlines, heavily duplicated; the `AI design tool` feed remains mostly semiconductor EDA, a naming collision, not our field**). Design press (**Creative Boom, Creative Review, Dezeen and It's Nice That read on date; It's Nice That's RSS is HTML-only and Brand New returned 429, so both were read through their index pages instead. font.io and The Font News were checked for type releases and produced nothing in-window that clears the bar**). `last30days.py` (**still not present at `/workspace/last30days-pro/` — that path does not exist on this box; the aggregator step was replaced by the Algolia, GitHub and RSS calls above**).

**Previously covered and not re-covered:** Impeccable (judged repeatedly 2–14 Nov and again 4 Dec — this week's Loop 0.2.5 is a card-layout patch, not a capability), Taste Skill (11–14 Nov and 4 Dec; v2.5.1 shipped 7 Nov, not this week), Anthropic's `frontend-design` skill (last changed 3 Sep), Figma Weave itself (node canvas covered 27 Nov), Pantone Aqua Splash (1 Dec) and Monotype's BioPlasm pairing (same 1 Dec story), Google Stitch and Claude Design (1 and 4 Dec), `/unprompted`, Miles, DesignTaste, Continuity, ComfyUI-UnlimitedSVG, Briefatto, Sans AI. **Also excluded on date: Fontwerk's Pangea Mono (24 Nov — two optical sizes for a monospace is a genuinely good argument, but twelve days old), Chill Type's Scepter (1 Dec — a single-weight flared display face with alternate forms; pleasant, not consequential), Vendôme Nouveau (released 12 Nov; only its Paris launch night fell this week), and Dr Martens' rebrand (Creative Review, 2 Dec — the body is paywalled and the standfirst is all that is verifiable, so there is not enough to judge honestly).**

Candidates considered: 68. Passed the bar: 6.

## Executive Summary
| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Figma Weave — Lior Albeck on systems, taste and creative infrastructure | Idea | ✅ Adopt it | The clearest rule yet for telling craft from slop: if you scale before you build the system, you are manufacturing slop |
| Magpie Moodboard | Tool | 👀 Watch it | Puts real references and a "what to borrow" note in front of the build — the missing step in every AI design workflow |
| Stitch Skills v2 | Workflow | 👀 Watch it | Google makes `DESIGN.md` a design-system object, not a text file — the pattern to copy even if you never use Stitch |
| VisualCI | Tool | 👀 Watch it | A pixel gate an agent can read: PDF pages and screenshots approved or failed before merge |
| ASCII Reef | Work | 👀 Watch it | Constraint as art direction — a clownfish simulated in a character grid, and the cleanest anti-slop artifact of the week |
| GPT Image 2.6 Japanese exhibition poster series | Prompt | ❌ Skip it | Beautiful art-direction block, and the type is probably gibberish — the exact trap |

For EACH item, the FULL deep breakdown:

---
### Figma Weave — Lior Albeck on systems, taste and creative infrastructure
**Link:** [MTS — One-Shot AI Content Is Creating Endless Slop | Lior Albeck](https://www.youtube.com/watch?v=8nxt5UY2PN8) · published **5 December 2026**, 17:53, 178 views · supporting: [Figma release note — run Weave tools from your favorite agent](https://www.figma.com/release-notes?title=figma-mcp-run-weave-tools-right-from-your-favorite-agent)
**Type:** Idea
**What it is:** An 18-minute interview with Figma Weave's co-founder (formerly Weavy, acquired by Figma a year ago) arguing that one-shot generation is structurally slop, and that the creative's real deliverable is now a reusable system that colleagues, programs and agents can run. It previews the Weave agent and the MCP/API surface that lets an agent execute a published Weave tool from ChatGPT, Claude or Cursor.
**What's good about it:** The argument has a mechanism, not just a mood. Albeck's line — *"if you try to go from zero to 100, like you want to scale it before you built a system, then it's meaningless and it's slop"* — converts a vague quality complaint into a testable rule about sequence: was there a system before the scale? That is the single most useful sentence a design director can carry into a review this month. The second half is the better half: he describes the creative's role shifting *"from the person that's delivering the output to a person that's delivering… creative infrastructure"*, and points at the concrete plumbing for it — Weave workflows consumable through a simple interface, an MCP, or an API. Figma's own release note confirms the direction: a published tool like a brand-mockup pipeline can be invoked from an outside agent, which finds it, runs it, tracks it and returns the result in the conversation.
**Pros:**
- It gives you a review-grade rule ("system before scale") that works on a single piece of work without any tooling — you can apply it to a poster, a deck or a screen.
- It names the commercial shift correctly: agencies and in-house teams are being asked to sell infrastructure, not assets, and the MCP/API surface is how that infrastructure gets consumed rather than demonstrated.
- The mechanism is portable and already shipped — Weave tools run from ChatGPT/Claude/Cursor via Figma MCP, so a system built once is not trapped in one canvas.
- Albeck's definition of taste is unusually concrete for this genre: a knowledgeable point of view *plus the discipline to escape the average* — both halves are trainable, and the second is the one most teams skip.
**Cons:**
- It is a founder interview with a product to sell, and it shows: no client work on screen, no numbers, no before/after, 178 views. The evidence is rhetorical, not exhibited.
- The "taste" section is earnest but soft. "Have a point of view, avoid the mean" is a posture, not a method — there is no exercise, no reference list, no way to audit whether you have taste or merely opinions.
- Weave is a paid standalone product with credit consumption, and the MCP path costs credits per run; the "infrastructure" argument only pays for itself at volume.
- The biggest unexamined risk: encoding a mediocre art direction into a system doesn't fix it, it industrializes it. A bad system scales faster than a bad prompt.
**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling
**Why:** Adopt the rule, not the subscription. The Urology Unified Platform does not need another screen; it needs the thing Albeck is describing — one accent, Inter, a documented type scale, spacing, radius, component rules and a written point of view — packaged so that any agent or teammate produces the same platform instead of a plausible cousin of it. The same audit applies to the residency program's marketing: a Sub-I flyer that was scaled from a template before anyone wrote the system is slop by definition, however clean the gradient. Where Weave earns a place in the toolkit is as the reference for how to expose that system: a published tool with named inputs, runnable from an agent, returning a finished asset in the conversation — which is exactly the shape Shareef's Chapter Player and marketing pipeline should eventually take.

---
### Magpie Moodboard
**Link:** [github.com/raoufb3n/magpie-moodboard](https://github.com/raoufb3n/magpie-moodboard) · [magpiemoodboard.tech](https://magpiemoodboard.tech/) · created **4 December 2026**, v0.6.0, MIT, 5★
**Type:** Tool
**What it is:** A Claude Code plugin and skill that turns a one-line brief into a curated moodboard of real UI references pulled through your own Mobbin, Refero, Lazyweb and Awwwards connections, with a "what to borrow" note on every tile, then writes a design direction you can hand to code generation — plus a DESIGN.md/token export and a Figma board recipe.
**What's good about it:** It inverts the default order of AI design. Instead of prompt → pixels, it is brief → references → borrowed principles → constraints → build. The "what to borrow" note per tile is the part that matters: it forces the agent, and the designer, to say *why* an image is on the board, which turns a collage into an argument. The output is not a pretty picture but a set of constraints — a design direction, tokens, a DESIGN.md, a Figma plan — which is the correct artifact for a design system. The implementation is honest about its limits too: no backend, no hosted content, ships no boards or reference images, uses your own accounts.
**Pros:**
- Reference literacy before generation is the single biggest missing step in AI design workflows, and this is the first tool this desk has seen that enforces the sequence rather than describing it.
- Every tile carries a reason, so the board can be reviewed and argued with — an actual art-direction conversation instead of "I like this one".
- Exports to DESIGN.md, tokens and a Figma board, which means the moodboard survives into the build instead of dying in a slide.
- Local, MIT, no backend, and it keeps you inside tools you already pay for rather than scraping Pinterest or Dribbble.

**Cons:**
- It depends on paid Mobbin and Refero subscriptions and their MCP connections; Mobbin's terms explicitly restrict caching and re-hosting and cover derivative works, so commercial use of downloaded tiles needs a legal read, not a vibe.
- Five stars, one author, v0.6.0 renamed from "magpie" two days ago after a directory collision — this is a very young tool with no track record.
- "Real references" means other people's interfaces, and the taste skew is whatever Mobbin indexes — a lot of fintech and SaaS. That is the same average Shareef is trying to escape, and a moodboard of it will produce a well-sourced version of the average.
- Awwwards source needs Node 22.13+; the directory edition drops PNG export and embeds nothing, so the version that is easiest to install is the weaker one.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** The Unified Platform's problem is not "can AI draw a card" — it's "is this the right card, and can we say why". Magpie puts that argument in front of the build, which is exactly where a design director wants it: references chosen and annotated before a single token is spent. But its reference pool is the industry's median, and a moodboard is only as good as the eye that curates it — right now the "eye" is a search across four subscription libraries. Watch until someone publishes boards made with it that look like a studio's work rather than a component library's catalogue. If that happens, it becomes the first step of every UI engagement.

---
### Stitch Skills v2
**Link:** [github.com/google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) · [Stitch MCP setup](https://stitch.withgoogle.com/docs/mcp/setup) · PR #139 merged **5 December 2026, 20:55 UTC**, 16.8k★, Apache-2.0
**Type:** Workflow
**What it is:** Google Labs' library of Agent Skills for its Stitch design tool — 16 skills in three plugins (`stitch-design`, `stitch-build`, `stitch-utilities`) — updated on 5 December for the new Stitch MCP V2 canvas API (`project_*`, `canvas_*`, `file_*`, `conversation_*`), with dual V1/V2 support so installed skills don't break at cutover, and first-class handling of `DESIGN.md` through `create_design_system_from_design_md` and a `taste-design` skill.
**What's good about it:** This is the reference implementation of "design rules as agent skills" from the company that owns the canvas, and the skill names read like a design director's checklist: `design-md`, `extract-design-md`, `manage-design-system`, `enhance-prompt`, `taste-design`, `a11y`-style guidance. The v2 merge is plumbing, but the plumbing is the news: `DESIGN.md` is now an object you can create a design system from, not a markdown file that decorates a repo. It works across Antigravity, Gemini CLI, Claude Code, Codex, Cursor, Copilot and OpenCode, which means the same rules travel with the designer rather than with one vendor's chat window.
**Pros:**
- `taste-design` and `design-md` are exactly the constrain-the-agent move that separates controlled generation from slot-machine luck — and they are free, Apache-2.0, and readable.
- Dual V1/V2 MCP support with installed-skill compatibility is the kind of unglamorous engineering that decides whether a design workflow survives a platform migration.
- DESIGN.md becomes a design-system object via `create_design_system_from_design_md`, which is a meaningful step up from "paste your tokens into the prompt".
- Cross-agent compatibility means Shareef can use the same skill bundle in Claude Code and in whatever the team uses next, without rewriting the rules.
**Cons:**
- It is plumbing for Stitch's API, not new design thinking. The skills wrap workflows; they do not supply judgment, and `taste-design` is not a published standard of taste.
- It requires a Stitch API key and pushes work into Stitch's canvas — away from the code-first Unified Platform, which already has a real component library and does not need a second source of truth.
- The 16.8k stars accumulated since January 2026 and say nothing about the quality of the December v2 merge; star counts in this category are a popularity contest, not a craft signal.
- Google's own documentation is fragmented (the repo README warns that docs links redirect incorrectly), and the V2 cutover is explicitly unannounced — expect breaking changes.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** The important part is not Stitch. It is that a top-tier vendor now treats `DESIGN.md` as a first-class design-system input and ships the skills to read it, which validates the pattern Shareef should copy inside his own repo: a DESIGN.md the agent must read before it draws, with the accent colour, the type scale, the spacing rhythm, the component rules, and a short statement of the point of view. Steal the file structure and the skill discipline; skip the canvas. If the team ever does adopt Stitch for exploration, this is the bundle to install on day one — but it is not the tool that will make the Unified Platform look better this week.

---
### VisualCI
**Link:** [visualci.com](https://visualci.com/) · [github.com/DocSpring/visualci](https://github.com/DocSpring/visualci) · Show HN **6 December 2026** · Apache-2.0, self-hostable
**Type:** Tool
**What it is:** Visual and snapshot testing built for AI agents: it ingests the PDFs, browser and mobile screenshots, JSON, HTML and text your tests already produce, fingerprints each file, and lets an agent review base/head/diff over MCP — approve as the new baseline, or fix the code and push again. CI stays green; the merge is blocked until a human or agent decides.
**What's good about it:** It treats the render as the source of truth, which is the only check that catches the failures that actually embarrass a design team — a clipped headline at 390px, a QR code that vanished, a line pushed to the next PDF page. The PDF handling is unusually serious: each page is fingerprinted by content rather than position, so an inserted page reads as one inserted page instead of every later page changing; it extracts per-page text so you see added and removed lines, not just pixels; and it pins one renderer with its fonts so a Mac and a Linux CI machine produce the same baseline. Every approval is recorded on the build, so you can audit what the agent accepted.
**Pros:**
- Directly applicable to the two places Shareef's work actually breaks: the Sub-I welcome PDF pack and the Unified Platform's rendered UI. Both are documents/screens where "it looked fine in Figma" is not evidence.
- Page-level PDF fingerprints plus per-page text diffs catch moved lines and page-break bugs, which is the class of error a visual designer cares about most.
- Apache-2.0 and self-hostable (Postgres, S3-compatible bucket, sandboxed renderers), with a free tier of 25,000 credits and free open-source hosting.
- The review model — pending check, agent approves, baseline updates — is the enforcement layer that the last month of briefs kept asking for, applied to pixels rather than tokens.

**Cons:**
- Two GitHub stars and a Show HN with 3 points, launched today. This is unproven software from a small team (DocSpring), and the product page is doing a lot of work that a track record should do.
- Credit pricing is per operation — 20 credits for each PDF page drawn, 10 for an image diff — which gets expensive on a 40-page document pack and punishes iteration.
- It verifies regressions, not quality. It will happily baseline an ugly page and call the build green; it is a guardrail against drift, not a design review.
- Another CI surface, another set of credentials, another thing that can page you at 2am. The self-hosted path is real work.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** The Unified Platform is a live product with a design system, so its failure mode is drift, not absence — and drift is exactly what a screenshot gate catches. For the Sub-I materials, where the deliverable is a PDF that someone will print, a page-level text-and-pixel diff is worth more than any amount of prompt discipline: it catches the line that jumped a page and the table that lost a column. Watch it for a week, then pilot it on the Sub-I PDF pack and the Unified Platform's four core screens, where a clipped element is a real cost. If the credits hold up on a long document, it becomes the enforcement half of the DESIGN.md story.

---
### ASCII Reef
**Link:** [github.com/a0s/ascii-reef](https://github.com/a0s/ascii-reef) · created **3 December 2026**, 108★, MIT, macOS 13+, Homebrew cask
**Type:** Work
**What it is:** A macOS screen saver with two scenes drawn entirely in text characters: on the reef, a clownfish lives in a sea anemone while a crab keeps to the sand; in the aquarium, the crab gets a tank with sea grass, a giant clam and air bubbles. The fish, crab and anemone are simulated every frame into a grid of character cells and drawn with Metal, with a slow ambient underwater loop. It was built with Claude Code.
**What's good about it:** There is no video inside. The fish never swims the same way twice because it is a simulation, not a loop — it sometimes comes up to the glass, looks at you, and goes back. The crab picks at the sand, runs sideways, and raises its claws when the fish gets too close; with several displays, each gets its own fish and crab. The craft is in the constraint: one character grid, a limited palette, a single ambient track, and a signed, notarized build that installs through Homebrew. It is a small, complete, deliberate object in a week of gradients.
**Pros:**
- It proves the point the whole brief is about: AI-assisted work can be deterministic and systemic rather than slot-machine luck. The simulation is the art direction, and every frame is generated from rules rather than sampled from a model.
- The constraint is legible. A character grid forces hierarchy, spacing and rhythm to do all the work — there is nowhere to hide behind chrome, blur or fake 3D.
- It is shipped properly: Developer ID signed, notarized, Homebrew cask, MIT, a README with a demo GIF and per-scene screenshots.
- It is literally a reef, and Big Reef's identity could use a brand-native ambient artifact — a Chapter Player interstitial, a loading state, a conference loop — rather than another gradient mesh.
**Cons:**
- It is a macOS screen saver, not a design tool. There is nothing here to adopt into client work except the method.
- A charming one-off, not a system: no reusable engine, no documentation of the art-direction decisions, and the README's craft story is mostly "it was built with Claude Code".
- ASCII and CRT aesthetics are currently a trend, so it can read as nostalgia rather than invention — the same risk as every "retro terminal" portfolio this year.
- 108 stars in three days is a nice signal but not a body of work; the author has no design track record visible from the repo.
**Should we...**
- 👀 **Watch it** — promising, not proven yet
**Why:** As a reference rather than a product, this is the cleanest example this week of constraint-as-art-direction: one character grid, two creatures, one ambient loop, and no effect that isn't doing a job. That is the discipline Shareef is trying to install in the residency program's creative and in the Chapter Player — decide the system, then let it run. If Big Reef ever wants a brand toy or an ambient interstitial, this is the model to copy: simulated, monochrome, quiet, and specific to the subject. Do not copy the nostalgia; copy the restraint.

---
### GPT Image 2.6 Japanese exhibition poster series
**Link:** [x.com/MrLarus/status/2128881860638036263](https://x.com/MrLarus/status/2128881860638036263) · **4 December 2026**, 78 likes, prompt in a reply
**Type:** Prompt
**What it is:** A four-poster series prompt for GPT Image 2.6: Japanese art exhibition posters under the series title 造物の美 / THE ART OF MAKING, bilingual Japanese and English, 9:16 vertical, four themes (Karesansui, Woodblock, Shō, Clockwork), with a long art-direction block naming Japanese museum design, traditional arts and contemporary editorial layout.
**What's good about it:** The prompt is genuinely art-directed, which is rare in this genre. It names a series logic (one visual language, four subjects), fixes the ratio and the language pair, separates visual direction from subject matter, and includes restraint instructions instead of "8k hyperdetailed". As a template for a poster family — which is the correct unit for a campaign, not a single image — it is better than most of what circulates.
**Pros:**
- The series structure is the right one: four subjects sharing a visual language is how you build a campaign, a menu of Sub-I covers, or a residency poster family.
- The prompt separates direction from content, which is how you get consistency across generations rather than four unrelated pretty images.
- It is short enough to adapt: swap the series title and the four subjects, keep the structure, and it works for any cultural or academic programme.
- The output is presented as a series with named themes, so it invites art-direction critique rather than "looks cool".
**Cons:**
- The only question that matters is asked in the replies and never answered: *"is the japanese text actually readable or is it fake kanji?"* Image models still cannot set type, so a bilingual poster promise is almost certainly decoration — glyph-shaped noise standing in for language.
- 78 likes, prompt buried in a reply, no process, no client, no print proof. This is a model demo, not a piece of design work.
- It is the third such series from the same account in three days (microscopic-world posters on 3 December, Japanese exhibition on 4 December). Volume is not a body of work, and the formula is already visible.
- Judged from thumbnails at feed size; there is no evidence of how it holds at A2, in ink, or with a real printer's margins.
**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant
**Why:** This is the exact trap the brief exists to name. The prompt does everything a design director would ask for — references, a series, a ratio, a palette, restraint — and the model still cannot set a line of Japanese type, so the most prominent element on the poster is a costume. For the residency program's print materials, type that isn't real is a defect, not a style: a Sub-I cover with illegible script would be worse than a plain one. Steal the series logic and the prompt structure; do not use the output, and do not let anyone put a bilingual deck through an image model and call it typography.

---

## Slop Radar
- **Fake bilingual type.** Poster prompts that specify "Japanese and English" while the model draws glyph-shaped noise. If the type isn't readable, the art direction is a costume — and the tell is that nobody in the thread can answer the readability question.
- **Handwriting as proof of humanity.** Creative Bloq's 5 December piece on handwriting fonts making a comeback "thanks to AI" is the signal: the authentic scrawl is becoming its own template. Human touch chosen by trend is still a trend.
- **Unverifiable benchmark claims.** An HN front-page title — "Designs by Gestalt, the AI model that beat professional designers" — pointing at a buildathon community homepage where no such comparison exists. If the link doesn't show the work, the claim is the product.
- **Series-prompt volume as portfolio.** Same account, three "cohesive series of four posters" in three days. The format is now a content schedule, not a body of work.

## Overall Assessment
The week's centre of gravity moved from *generate* to *govern*. Figma shipped the ability to run a published Weave tool from an outside agent and its co-founder spent an interview explaining that scaling before the system exists is the definition of slop; Google merged a Stitch skills library that treats `DESIGN.md` as a design-system object rather than a text file; Magpie put annotated real references in front of the build; VisualCI put the rendered pixel in the approval loop. None of these are glamorous, and none of them produce a beautiful image on their own — which is the point. The tools that will separate premium work from slop over the next quarter are the ones that encode judgment and then enforce it. The single highest-leverage move for Shareef this week is correspondingly unglamorous: write the Unified Platform's `DESIGN.md` as an enforced artifact — one accent, Inter, the type scale, spacing, radius, component rules, and the point of view in a paragraph — then wire one gate that fails a render (VisualCI on the four core screens and the Sub-I PDF pack). A day of work, and it is the difference between a design system that exists and one that merely gets described.
