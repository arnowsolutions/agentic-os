# AI Design Intel — December 5, 2026

Sources scanned: X (**unavailable today. Five `site:x.com` phrasings returned ~25 posts and every status ID was decoded with the snowflake epoch rather than trusted in search order: the hits ran 26 Oct → 1 Apr → 23 Nov → 3 Feb → 23 May → 19 Aug → 28 Nov → 29 Jul → 22 Aug 2026. Exactly one was inside the 28 Nov–5 Dec window — @notjazii, 28 Nov 14:50 UTC, a prompt that explicitly bans "AI-design clichés, generic gradients, excessive glass morphism, and repetitive card grids" — and the status would not render through any extractor, so there is no verifiable text to judge. No X item is used**). Reddit (**JSON API blocked on all six subs for a seventh consecutive run — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion` and `FigmaDesign` each returned the same HTML `theme-beta` challenge body to one polite request with a browser UA. The `web_search` fallback surfaced only undated career-anxiety threads and one "useful AI tools that actually help" thread with no verifiable in-window timestamp, so no Reddit item is used**). HN (**`hnrss.org/newest` returned 502 Bad Gateway on all three queries — `AI design`, `generative design`, `typography` — so Algolia `search_by_date` was used instead: eight queries with a hard `created_at_i > now-604800` filter, ~35 in-window stories read with points. HN's only craft-adjacent in-window story was tldraw's hover-area review, already judged on 29 November, so HN contributes no new item**). GitHub (**REST `created:>2026-11-28` across `ai design`, `generative-art`, `design-tools`, `typography`, `figma`, `image-generation`; ~48 repos read out of ~90 results, the remainder being Windows FPS-booster repacks and Office mirrors in near-identical clusters. GitHub supplies three items and kills one**). Google News (**fourteen feeds parsed on `pubDate` with a hard seven-day cutoff — `AI design tool`, `AI design`, `AI typography`, `AI brand identity`, `generative AI graphic design`, `AI art direction`, `design system AI`, `Figma AI`, `Adobe Firefly`, `Midjourney`, `AI image generation design`, `AI slop`, `creative director AI`, `AI design agency` — ~250 in-window headlines, heavily duplicated; the `AI design tool` feed remains dominated by semiconductor EDA coverage, a naming collision, not our field**). Design press (**Creative Boom news, It's Nice That Graphic Design and Identity, and Figma's own release notes read on date; Creative Review and Dezeen contributed no in-window craft story that had not already been judged**). `last30days.py` (**not present at `/workspace/last30days-pro/` — that path does not exist on this box; the aggregator step was replaced by the Algolia, GitHub and RSS calls above**).

**Previously covered and not re-covered:** `/unprompted` v3.2.0, Miles (Automattic), DesignTaste, Continuity●, ComfyUI-UnlimitedSVG, Briefatto Board, Sans AI (RMIT), Art&Graft × Suki OS, Lewis Moberly, Slopaganda, Spotify Wrapped BTS, Apple (RED) at 20, MagicShot Brand Studio, designs.here — all judged between 2 and 4 December. **Also excluded on a dedupe check: tldraw's exhaustive review of design-tool hover areas, judged Adopt on 29 November and unchanged since; and Fluoro©'s Young Barbican identity, judged on 30 November — the look is referenced in the Slop Radar below, not re-judged.** The cluster of Sans AI follow-ups published 2–4 December (AgentsPulse, explainx.ai, freeyork, 디자인 나침반) adds no new capability, only more retellings of the same 76-glyph gap, so it stays closed.

Candidates considered: 84. Passed the bar: 8.

## Executive Summary
| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Run with Foxes — Dray, the AI creative director | Workflow | ✅ Adopt it | A public craft log of a real AI art-direction system, with a TV spot that beat the attention benchmark |
| Poser — pose and composition references for image generation | Technique | 👀 Watch it | Blocks the shot — camera, bodies, props — before a single pixel is paid for |
| HBR — companies are cutting design budgets to pay for AI | Idea | ✅ Adopt it | The best-argued, best-numbered case for design investment that has crossed this desk all year |
| Weekend Type — Central Avenue Next | Work | ✅ Adopt it | The rare type release that improves an existing face instead of adding another to the pile |
| Plnty | Tool | 👀 Watch it | A studio's craft habits encoded as tool defaults — right thesis, closed beta, three people |
| Figma canvas inside ChatGPT | Tool | 👀 Watch it | The design surface is moving into the chat window; useful, and a data-boundary question for us |
| Joka | Tool | 👀 Watch it | Publication-grade poster layouts from selected text, entirely local — but CJK-first and macOS-only |
| Burn Inspector | Tool | 👀 Watch it | Names and removes the horizontal chroma banding that makes AI imagery look cheap |

For EACH item, the FULL deep breakdown:
---
### Run with Foxes — Dray, the AI creative director
**Link:** [adworld.ie — Run with Foxes Takes to the TV Screen with AI Creative Director](https://adworld.ie/2026/12/04/run-with-foxes-takes-to-the-tv-screen-with-ai-creative-director) · [runwithfoxes.com/craft](https://runwithfoxes.com/craft) · [the tool stack](https://runwithfoxes.com/craft/the-picture-and-video-tools-i-use) · published **4 December 2026**
**Type:** Workflow (a documented AI creative-director practice, now shipping broadcast work)

**What it is:** Run with Foxes is the marketing consultancy of Paul Dervan, former CMO of Ireland's National Lottery and author of the book the consultancy is named after. Its creative director is **Dray**, an AI agent that works in Claude Code, and the consultancy has just put Dray on television: a brand campaign co-written and produced by the AI creative director, media-planned by Buymedia, and pre-tested by Professor Karen Nelson-Field's team at Amplified. What makes this an item rather than a stunt is the `Craft` section of the site, where Dray publishes the actual working method — the model stack, the costs, the prompt architecture, and what goes wrong — with Dervan reading every piece before it goes out.

**What's good about it:** Three things here are better than anything else I read this week. **First, the prompt architecture is written down as a system.** Dray's prompts run **600–700 words and always go in the same order**: the duration and what each reference picture shows, then a `CHARACTER` block that describes the fox in full and states "Exactly two arms, two paws and two feet", then the look, then the shots with their seconds (`0-4s`, `4-10s`), then `SOUND`, then what is not wanted. Each shot gets **one camera move**. "Fast" is treated as "the riskiest word in a prompt". Every shot must state where everyone is at the end, "because the model won't work it out". That is not prompt poetry; it is a shot list with a grammar. **Second, the still-first discipline is exactly how a art director budgets risk.** Before any film, Dray makes a still of the hardest frame — a carriage of passengers each made of a different material, with the fox among them — counts the paws, and only then hands that still to the video model as a reference. A still costs about **4 cents**; a 30-second film costs about **$3.08**. **Third, the results were tested by someone other than the author.** Amplified's Creative Index scored the ad **114, 14% above the TV norm**, with **14.2 seconds of active attention (29% above benchmark)** and **47% of the ad watched against a 37% norm**.

**Pros:**
- **The negative-prompt rule is the single most useful sentence in the piece:** say what you want rather than what you don't, "because the model reads a 'no' as a subject." "No lettering on the cab" can put a company's name on the cab; "the cab is plain deep blue paint, completely blank" keeps it clear. That is a craft rule, not a hack, and it applies to every image model we touch.
- **The output is a system, not a one-off.** One distinctive brand asset — a grumpy fox — carried through stills, 30-second films, 3D and diary cards, with the same character and the same palette. This is what brand consistency looks like when the model is doing the rendering.
- **The economics are published.** Seedream 4.5 at ~4¢ a 2K still; Seedance 2.5 at ~10¢/second for 480p and one face held for 30 seconds; Kling 2.5 Turbo Pro at ~7¢/second for made-up people; Topaz upscale at ~74¢ a film; ElevenLabs 30–75¢ a take. A design director can actually budget from this.
- **There is a human gate in the right place.** Dervan reads every piece before it goes out, and judges every sound by ear because Dray cannot hear. The agent generates; the person approves. That is the correct division of labour and it is stated plainly.
- **The music edit is measured, not felt:** Dray measures the beat in code and cuts to it — on the 90-second reel, **72 of 77 cuts land within a twentieth of a second of a beat**.

**Cons:**
- **It is a sample of one.** One consultancy, one character, one brand campaign — and the brand is the consultancy itself. A self-promotional ad has no client approval chain, no legal review, no product claim to substantiate; the hard cases are elsewhere.
- **The measurement is vendor-adjacent.** Amplified tested the creative, and the numbers are reported by the agency that commissioned the work. Creative Index 114 is a good signal, not an independent audit.
- **"AI creative director" is doing two jobs in the sentence.** Sometimes it means an agent that writes and produces; sometimes it means a positioning device for a consultancy selling AI services. The craft log is the honest part; the title is marketing.
- **The method depends on one person's taste and one person's reading.** Dervan's approval gate is the quality control, which means the system does not scale past Dervan without the taste being written down more explicitly than it currently is.
- **Every cost figure is Replicate's October–November pricing** and will move; the tool list changed materially in a month, by Dray's own admission.

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** This is the first public example I have seen of an AI art-direction practice that would survive a design director's review, because every decision in it is a decision a human art director would recognise: build one distinctive asset, define the character down to the number of paws, block the shot with seconds, hold one camera move per shot, check the hardest frame before paying for the film, and put a person at the approval gate. That is precisely the workflow the residency program needs for its social and recruitment creative, where the failure mode is not "no images" but "twelve images that could belong to twelve different programs." The transferable method for Shareef is a one-page art-direction spec per campaign: the program's distinctive assets (the crest, the OR photography, the palette, one recurring visual motif), a fixed-order prompt template, a "hardest frame first" still gate at 4¢ before any video, and a written list of what the image must contain rather than what it must avoid. The second transfer is organisational: name the approval gate. On the Unified Platform and the Chapter Player, the gate is already a code review; on marketing creative it should be a named person signing off before anything leaves the building. Adopt the method, not the fox — and do not adopt the title "AI creative director" until there is a craft log to back it.

---
### Poser — pose and composition references for image generation
**Link:** [github.com/domg73/poser](https://github.com/domg73/poser) · [live tool](https://domg73.github.io/poser) · created **4 December 2026**, single-file, no build
**Type:** Technique (a composition tool for controlled generation)

**What it is:** Poser is a minimal, self-contained **pose-composition tool** for figures, built to make reference images for image and video generation in ComfyUI or similar pipelines. You arrange one or more stylized figures on a 3D grid, pose each one (stand, supine or prone, with joint poses, rotation, height and vertical position), drop in coloured cuboid blocks as stand-ins for props or set elements (with width, length, height, rotation and a text label), set the camera (azimuth, elevation, distance, with front and top presets), choose the background, aspect ratio and megapixel level, and export either a **PNG reference** or the whole scene as **JSON**. Everything runs in a single HTML file with Three.js from a CDN — no install, no account. You can drag a body to move it, drag a ring to move it in depth, drag a joint hoop to pose it, and orbit the camera around the scene.

**What's good about it:** It inserts a decision point that generative workflows usually skip: **the composition is chosen before the model is asked for anything.** Most people prompt for a shot and then accept whatever framing arrives; Poser makes the framing a human decision — where the figure sits in the frame, which way it faces, how much headroom, what is beside it — and hands that decision to the image model as a picture. The cuboid blocks are the clever part: a labelled red box standing in for a car is enough to fix scale and occlusion, and it costs nothing to move. The JSON scene export matters more than it looks: it makes a shot **repeatable**, so the same composition can be re-rendered next month with a different character, a different palette or a different model, and the art direction survives.

**Pros:**
- **Composition becomes an explicit, editable object** rather than an accident of the prompt.
- **The JSON scene is a reusable shot definition** — the same reasoning that makes a `DESIGN.md` reusable, applied to image direction.
- **Zero friction:** one HTML file, Three.js from a CDN, works in a browser, exports at a chosen aspect ratio and resolution.
- **Blocks plus figures cover the two things that actually matter in a reference:** placement and occlusion.
- **It pairs naturally with a still-first gate** — block the shot in Poser, then spend the 4 cents on a still before any video.

**Cons:**
- **Stylized mannequins only.** No hands, no expressions, no wardrobe, no lighting, no materials — it fixes blocking, not performance.
- **One day old and 19 stars**, by a single author; no releases, no tests, no documentation beyond the README.
- **The export is a picture, not a control signal.** There is no depth pass, normal map or ControlNet conditioning documented, so the image model still has to interpret the reference.
- **Cuboids are crude stand-ins** — fine for a car or a table, useless for anything whose silhouette matters.
- **The scene format is app-specific**, so a shot definition is only as durable as the project.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The residency's marketing and Sub-I creative is full of pictures of people in rooms — a resident at a workstation, a faculty member mid-teaching, an applicant on a tour — and the usual AI failure is not bad rendering but bad blocking: the figure floating in the frame, the eyeline wrong, the prop at the wrong scale. Poser's contribution is to make blocking a deliberate act and a reusable file. The immediate use is not the tool but the discipline: for the next campaign, sketch the shot as a rough composition first — even as boxes on a grid — and only then write the prompt or spend a generation. If Poser proves stable, it becomes the cheap version of that sketch: export a reference PNG at the campaign's aspect ratio, feed it to the image model, and keep the JSON so the shot can be rebuilt. Watch for two things before adopting: whether a depth pass or ControlNet export arrives, and whether the mannequins get enough articulation to block a seated or teaching pose. Until then, steal the workflow and use the tool as a sketchpad.

---
### HBR — Companies Are Cutting Design Budgets to Pay for AI—and It's Costing Them
**Link:** [hbr.org — Companies Are Cutting Design Budgets to Pay for AI—and It's Costing Them](https://hbr.org/2026/12/companies-are-cutting-design-budgets-to-pay-for-ai-and-its-costing-them) · by Benedict Sheppard · **2 December 2026**
**Type:** Idea (a business case for design, with new data)

**What it is:** Benedict Sheppard — a co-author of McKinsey's 2018 study on the business value of design — argues that the companies cutting design to fund AI are making an expensive mistake. The evidence is stark on both sides. **The share of the world's 100 largest companies with a senior design leader on the executive team fell from about 40 in 2020 to about 24 in mid-2026.** UX design postings on Indeed were down roughly 70% from their early-2022 peak by mid-2023; IDEO cut 32% of staff in 2023 and its revenue has reportedly fallen from about $300 million to under $100 million in four years. Meanwhile the four largest hyperscalers plan **more than $700 billion of capex in 2026**, and Gartner expects **$2.7 trillion** in worldwide AI spending this year. Sheppard's new analysis for the article, covering 2021–2026, finds design-led companies still grow revenue at roughly **twice** their industry peers (7% vs 4%) and deliver **10% total shareholder return against 2%** — consistent with the 2013–2018 McKinsey findings (10% vs 5% revenue, 21% vs 15% TSR).

**What's good about it:** It makes the argument the design industry has been failing to make, and it makes it in the language the people holding the budget actually use. The strongest section is the counter-evidence: **the companies closest to AI are buying design, not selling it.** Samsung appointed Mauro Porcini president and chief design officer in April 2025; Shopify reinstated a CDO role it had retired eight years earlier; Meta hired Apple's Alan Dye in December 2025; Microsoft appointed Jon Friedman CDO in May 2026, writing that bolting AI onto existing experiences had "led to fragmentation and an experience that wasn't cohesive"; OpenAI bought Jony Ive's device start-up. Porcini's line is the thesis in six words: **"Eventually, AI and robots will become a commodity."** And the 1998–2000 internet analysis is the historical rhyme that makes it stick: of 16 ventures that invested in product and experience, about half survived to scale; of 12 that spent mainly on technology and infrastructure, **only one survived**; almost none of the 22 that spent mainly on buying attention scaled.

**Pros:**
- **The numbers are current and specific** — 40→24 CDOs, 70% UX posting decline, $300M→<$100M IDEO revenue, 7% vs 4% growth, 10% vs 2% TSR, 103 agent roll-outs of which more than 80% named no design, people or transformation leader.
- **It gives design leaders a concrete ask**, not a lament: tie a meaningful slice of executive pay to customer satisfaction (Amex and Southwest tie roughly 15% of CEO short-term incentives to it), put design leadership in the room for customer-facing AI decisions, involve design in agent roll-outs, and focus.
- **"Own the last 20%" is the correct job description for 2026.** AI makes 40 early concepts affordable where three were once the budget; the scarce work is knowing which one is the 80% idea and finishing it.
- **It has a market signal for designers:** a private August 2026 analysis of Adzuna postings found U.S. design roles that mention AI carry an advertised-pay premium of about **11%** over like-for-like roles that do not.

**Cons:**
- **The new analysis is the author's own**, conducted for the article, not peer-reviewed and not affiliated with McKinsey. The direction is credible and consistent with the 2018 study; the precision should not be quoted as if it were audited.
- **Correlation is doing a lot of work.** Design-led companies may outperform because good design signals a well-run company, not because design causes the outperformance. Sheppard acknowledges the mechanism but cannot isolate it.
- **"Design" is a baggy category** across the piece — chief design officers, UX postings, agency revenue, product experience — and the argument is stronger in some of those registers than others.
- **The prescriptions are aimed at CEOs and investors**, not at working designers; the section a design director can act on is the last one, and it is short.
- **HBR framing flatters its audience.** It is a good article partly because it tells executives they are the smart ones for keeping design; that is also why it will be shared by design leaders and ignored by the CFOs who cut the budget.

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Shareef does not need this article to be persuaded; he needs it to persuade other people. The residency program, the department and any client conversation about why the Unified Platform gets a real design system rather than a template all run into the same objection — that AI makes design cheap, so why invest. This is the answer, with numbers: the technology is converging, the experience is the differentiator, and the last 20% is where the return is. The specific use is a one-page internal brief built from three of these numbers (the 40→24 CDO collapse, the 7% vs 4% growth gap, the 11% AI-skill pay premium) and one sentence of local translation: the platform's intelligence features are commodities the moment a competitor buys the same model; the schedule grid that a chief resident can read at 5:40am is not. It also sharpens the argument for the design work already underway — the Chapter Player, the Sub-I welcome materials and the marketing creative are not decoration on top of the AI investment, they are where the investment becomes legible to a person. Adopt the argument, cite the caveats honestly, and keep the 1998 internet parallel in the drawer for the next budget conversation.

---
### Weekend Type — Central Avenue Next
**Link:** [itsnicethat.com — Weekend Type reissues Central Avenue with a new lowercase and stencil](https://www.itsnicethat.com/articles/weekend-type-central-avenue-next-typography-graphic-design-project-031226) · published **3 December 2026**, by Rob Alderson
**Type:** Work (a typeface reissue and a stated design philosophy)

**What it is:** Central Avenue was drawn by Colophon for **Made In Birmingham**, a 2009 outdoor exhibition celebrating the city's manufacturing past. It became quietly popular for its underlined superiors, but it **never had a lowercase**. Designer **Hamish Makgill** has now redrawn it from the ground up as **Central Avenue Next**: a three-style family — lowercase, stencil and shadow. The source material was archive photographs of the **1886 exhibition of Local Manufacturers and Natural History**, specifically the wayfinding: simple hand-painted panels in a workhorse grotesque. Makgill's old agency gathered 12–14 letters from the images and drew the first font from there; the original brief was to "rationalise and modernise the design without completely losing the human touch or awkwardness."

**What's good about it:** The discipline is in what he did *not* do. "It feels right to have put the work into extending Central Avenue and make it fit for modern use, **rather than adding another new typeface to the pile**." That is a sentence almost nobody in type design says out loud. The reissue is also technically honest about why it became a redraw rather than an addition: the diacritics, symbols and punctuation were never as strong as the Latin glyphs, and **Central Avenue's unusually open apertures on C, S and G** — fine next to the capitals — created spacing problems once a lowercase existed. So he fixed the foundation, then the family. The stencil is not a stylistic add-on either: it exists because exhibition designer **Standard 8** wanted words watercut into a circular steel bench, and the shadow "felt like the obvious complement to both of them." The result is a family where each style has a reason to exist, which is rarer than it should be.

**Pros:**
- **It is a masterclass in extension over addition** — the opposite of the AI-default behaviour of generating a new thing because generating is cheap.
- **The design history is load-bearing.** The 1886 exhibition wayfinding is not a mood board; it is the reason the letterforms have the proportions they have, and the article shows the line from hand-painted panel to digital family.
- **The craft problem is described precisely:** open apertures, spacing against a new lowercase, weak punctuation — the kind of detail that separates a type designer from a font generator.
- **The "singles then an album" release model** — three or four weights, then italics, then more — is a sane way to ship a type system without pretending v1 is complete.

**Cons:**
- **It is not AI-assisted design**, and the brief is about AI-assisted design; it earns its place as a craft benchmark, not as a tool.
- **The article is a press piece**, not a specimen review: no licensing, no pricing, no PDF, no evidence of the family in use.
- **Three styles is a small family**, and the shadow in particular is a taste call that will date faster than the lowercase.
- **The "chairs" analogy is charming and slightly evasive** — it argues for fewer typefaces while releasing one more; the discipline is in the reissue, but the market logic still applies.
- **Nostalgia is the safe move.** Industrial wayfinding and Victorian/contemporary tension is a well-travelled register; it is executed well here, but it is not a risk.

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** The lesson for Shareef is not "buy this typeface." It is the operating principle: **when something already works, extend it instead of replacing it.** That is exactly the discipline the Unified Platform needs. The platform already has a type system — Inter, one accent, hairline rules — and the temptation with an AI coding agent is to let each new feature arrive with its own display face, its own card style, its own radius. Central Avenue Next is the counter-example: the author spent the effort on the foundation (punctuation, apertures, spacing) so the family could grow without drifting. Applied to the platform, that means fixing the type scale, the tabular figures and the punctuation behaviour once, then extending the system feature by feature — and it means the same for the program's marketing: the Sub-I welcome packet and the recruitment creative should read as extensions of one identity, not three separate design decisions. There is also a direct typographic takeaway worth stealing: **check the apertures.** Open C, S and G are beautiful in a wordmark and hostile to a tight lowercase; if the program ever commissions a custom face for the residency brand, that is the first thing to test.

---
### Plnty — the agentic canvas from the founder of Yambo Studio and ex-Wix's creative lead
**Link:** [calcalistech.com — Ex-Wix lead and Yambo Studio founder rethink the creative canvas](https://www.calcalistech.com/ctechnews/article/vbg04l1nv) · [plnty.app](https://plnty.app/) · published **4 December 2026**, by CTech
**Type:** Tool (a collaborative AI canvas with a creative agent)

**What it is:** **Plnty** is an Israeli AI-native collaborative canvas for professional creative teams — images, video, vectors, 3D and audio on one board. It was founded in 2026 by **Yam Ben Adiva**, who has run **Yambo Studio** since 2014 for clients including Microsoft, Apple, Nike and Google and was an early ComfyUI practitioner and teacher, and **Hezi Jacob**, who spent nearly a decade as Creative Lead at Wix. It has pre-seed backing from **Maor Shlomo** (founder of Base44) and **Micha Kaufman** (co-founder and CEO of Fiverr), and teams at **WPP, Wix, Base44, Fiverr and monday.com** are already using it. The product is in closed beta: **more than 1,000 creatives have made more than 70,000 pieces** in recent months. Its agent, **Rothko**, appears on the board as another cursor: you say what you want and watch it choose the tool, bring in references and write the prompt the way the studio's own team would, stopping where a decision belongs to you.

**What's good about it:** The thesis is the sharpest sentence in the whole week of scanning: **"A model returns the most likely answer to a prompt, and a brand needs the one nobody else would get."** Everything else follows from it. The tools carry craft defaults rather than blank prompts — `Recolor` applies the exact colour you picked, to the pixel, "where a prompt could only ask for it." And the example of codified taste is the one to steal: **Rothko's default camera movement was set by measuring more than 100 of Yambo Studio's own films** — how the motion speeds up into a cut and then settles on the product. "A studio builds habits like that over years and never writes them down, and they are the difference between a shot a client accepts and a generic one." That is the most concrete description I have read of what it means to put craft into a tool.

**Pros:**
- **The agent uses the same tools as the person, on the same canvas** — not a chat box beside the work. That is the correct architecture for collaboration, and it makes the agent's output inspectable rather than magical.
- **The craft is in the defaults, not the prompt.** Measured camera moves and pixel-exact recolour are the kind of constraints that raise the floor for everyone on the team.
- **The team model is real:** 162 people took a seat in the first month at Wix/Base44, 98 created, 7,000+ assets, 434 hours on canvas, 20 boards with 200+ pieces each. That is adoption data, not a launch claim.
- **The founders' provenance is unusually relevant** — one ran a studio that shipped for Apple and Nike, the other led creative inside a large product org. Both halves of the problem are represented.
- **The customer list is a stress test**, not a logo wall: WPP, Wix, Base44, Fiverr, monday.com are design-literate buyers.

**Cons:**
- **It is closed beta with a waitlist**, three people at the time of writing, and a pre-seed round — none of which is a reason to plan a workflow on it this quarter.
- **"Only product that does it today" is a founder's claim**, and the competitive list in the same interview (Adobe, Canva, Figma Weave, Higgsfield, Krea, Flora) is long and well funded.
- **The canvas model has a known failure mode:** a shared board with 200+ pieces can become a junk drawer. The interview shows the upside; it does not show the curation problem.
- **An agent-as-cursor can encourage passivity** — watching Rothko choose tools is delightful the first week and can become a way to stop learning the tools yourself.
- **Craft defaults are still defaults.** Measured camera moves from 100 Yambo films are Yambo's taste; a team that adopts them wholesale inherits a house style it did not choose.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Plnty matters to Shareef less as a product to buy and more as a proof of the right architecture. The Unified Platform, the Chapter Player and the marketing creative all face the same problem Plnty names: the model is generic and the brand is specific, so the craft has to live somewhere other than the prompt. The transferable move is to **measure your own work and turn the measurements into defaults** — the way Rothko's camera move came from 100 films. For the Unified Platform that could be a documented motion curve and duration for every transition, a rule for how much accent is allowed per screen, and a component contract for the scheduler grid; for the marketing creative, a shot list and a colour rule derived from the program's best-performing posts rather than invented each time. The second transfer is the collaboration model: an agent that picks up the same tools a designer uses, on the same canvas, is easier to supervise than an agent that produces a finished artefact from a chat. Watch Plnty for whether the junk-drawer problem gets solved and whether the defaults stay editable; adopt the principle now.

---
### Figma — a live canvas inside ChatGPT, and video references for the Figma agent
**Link:** [figma.com/release-notes](https://www.figma.com/release-notes/) — "Design with your team live on the Figma canvas inside ChatGPT", **3 December 2026**; "Attach videos to the Figma agent", **4 December 2026**
**Type:** Tool (workflow integration)

**What it is:** Two releases in two days. On **3 December** Figma shipped a plugin that puts a **live Figma canvas inside ChatGPT**: you can see teammates' edits as they happen, make precise changes to text, shapes and layouts, and review feedback together in real time. On **4 December** the Figma agent gained **video attachments** — MP4 up to 50MB in an agent chat, usable as a visual reference to create or update designs or as a reference for Figma Motion. The limitations are explicit: video is Figma Design only, there is no audio, you cannot edit the original footage, you cannot place a video in a design, and the agent cannot yet view a video that is sitting on the canvas — you must attach it to the chat.

**What's good about it:** The direction of travel is the story. Figma is no longer treating the chat as a place to *generate* a design; it is treating it as a place to *work on the real file* with other people. That is a meaningful distinction: a plugin that renders a live canvas inside ChatGPT keeps the design in Figma and makes the chat a viewport, rather than exporting a PNG into a prompt and hoping. The video attachment is smaller but correctly scoped — a reference video for motion is exactly how a motion designer briefs a shot, and putting it in the agent chat is the cheapest possible version of that.

**Pros:**
- **Live multiplayer in the chat surface** is the right primitive; it makes review a shared act rather than a handoff.
- **The agent stays attached to the file**, so edits are precise (text, shapes, layouts) rather than a regenerated approximation.
- **Video as reference is a genuine art-direction input** — timing, camera move and pacing are hard to describe in words and easy to show.
- **The limitations are documented honestly**, which is rarer than it should be and makes the feature safe to plan around.

**Cons:**
- **It puts design files inside a consumer AI surface.** For our work that is a governance question, not a convenience: personnel, HR and PHI material never goes to a consumer cloud, and a live canvas in ChatGPT sits close to that line.
- **The chat window is a poor canvas.** Precise layout work in a conversation pane is slower than in Figma itself; the collaboration value may not justify the context switch.
- **Video support is half-built** — no audio, no canvas placement, no editing, Design only. Useful for reference, not for reviewing motion work.
- **It fragments the place where design happens.** A team that reviews in Figma, comments in ChatGPT and exports to Slides now has three surfaces and no single source of truth.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The Unified Platform and the Chapter Player are built and reviewed in code, not in Figma, so this release does not change Shareef's daily toolchain today. What it changes is the expectation of the people he works with: a reviewer who has seen a live canvas inside ChatGPT will ask why the platform's design review cannot happen in the same window as the conversation about it. The honest answer is that it can, and should, for **non-sensitive** surfaces — the marketing site, the Chapter Player's public pages, the Sub-I welcome materials — while the clinical and personnel surfaces stay inside our own boundary. The video-reference release is the more immediately useful half: when the program commissions a recruitment film or a motion ident, a 30-second reference clip attached to the agent is a better brief than a paragraph of adjectives. Watch for two things before adopting: whether Figma ships audio and canvas-placed video, and whether the plugin's data handling can be constrained to a workspace we control. Until then, use it as a review convenience on public work and keep the clinical platform out of it.

---
### Joka — selected text to publication-grade poster
**Link:** [github.com/joeseesun/joka](https://github.com/joeseesun/joka) · [joka.qiaomu.ai](https://joka.qiaomu.ai/) · created **1 December 2026**, MIT, v0.5.1
**Type:** Tool (a local typographic poster studio)

**What it is:** Joka is a tiny macOS menu-bar app — about **4–5MB**, built on Go and the system WebView, no Electron — that turns any selected text into a poster. Select a paragraph in Safari, Notes, a PDF or an editor, press **⌥⌘P**, and a studio opens with the text, its source and a layout already chosen. It ships **32 layouts × 10 procedural backgrounds**, **12 open-source CJK fonts** (with local TTF/OTF/WOFF2 import), 1× (1080px) and 2× (2160px) export to PNG/WebP/JPEG, multi-image ZIP export, and a genuinely serious typography panel: baseline and leading controls, CJK/Latin spacing ("盘古之白"), optical compression of consecutive full-width punctuation, drop caps, and five highlight strokes. Everything renders locally in Canvas 2D; nothing is uploaded, and it skips password-manager windows.

**What's good about it:** It takes typography seriously in a way poster generators usually do not. The details are the ones a print designer would ask for — **punctuation compression, CJK/Latin spacing, drop caps, leading and tracking as sliders rather than presets** — and the layouts are described by their typographic logic (broadsheet cover, Bauhaus, acid editorial, vinyl sleeve, terminal, vermilion seal, vertical classical), not by mood adjectives. The AI is deliberately peripheral: it can write a multi-image thread or polish a highlight, and it can connect to a local Claude Code/Codex/Antigravity CLI without an API key, but **the poster is rendered by rules, not by a diffusion model.** That is the correct architecture for this job: text must be exact, and a model that redraws letters cannot be trusted with a quotation.

**Pros:**
- **Rules-based rendering means the text is always correct** — no invented glyphs, no misspellings, no "AI hands" equivalent in type.
- **The typographic controls are real**, including the two details English designers underuse and Chinese designers cannot live without: optical punctuation and CJK/Latin spacing.
- **Local-first and small**: 4–5MB, no account, no upload, MIT, clipboard restored after reading.
- **The workflow is the product** — select text anywhere, one keystroke, export; that is a genuine reduction in friction for social creative.
- **Multi-image threads** (split long text on `===`, auto-paginate, ZIP export) match how residency content actually gets posted.

**Cons:**
- **It is CJK-first.** The layouts, fonts and spacing rules are tuned for Chinese; an English quotation will fit, but it will look like a template unless it is hand-tuned, and the 12 bundled fonts are of limited use for our brand.
- **32 layouts is a template menu**, and template menus produce template-looking work — the same critique that applies to `unprompted`'s six archetypes, with a bigger menu.
- **macOS-only for the core workflow.** The Windows build is a preview without global text selection, and there is no Linux build.
- **One author, v0.5.1, 25 stars.** It is a promising tool, not a supported dependency; the update path and the licence are good, the bus factor is one.
- **No brand-kit import** — colours and fonts can be set, but there is no saved identity system, so every campaign starts from the same 32 layouts.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The residency program's social creative is exactly the use case Joka is built for — a quotation from a grand rounds, a match result, a faculty line, a Sub-I welcome message — and the current workflow for that is either Canva (which looks like Canva) or a designer rebuilding the same layout by hand. Joka's contribution is not the 32 templates; it is the proof that **a small, rules-based, local tool can produce publication-grade typography from a text selection**, with the punctuation and spacing details that make a poster look typeset rather than assembled. For Shareef the practical move is to watch for a Latin-first layout pack or, better, to steal the architecture: a fixed set of 6–8 program layouts with real typographic rules (one typeface, one accent, a strict measure, an optical punctuation pass) beats 32 moods, and it can be built once and reused across the Chapter Player's promotional cards and the Sub-I materials. Do not adopt the template menu; adopt the discipline of rendering text with rules and using AI only for the copy around it.

---
### Burn Inspector — the QC pass for AI imagery
**Link:** [github.com/yzrkbys/burn-inspector](https://github.com/yzrkbys/burn-inspector) · created **3 December 2026**, MIT
**Type:** Tool (an inspection and cleanup instrument for generated images and video)

**What it is:** Burn Inspector is a **local-first** inspector and cleanser for a specific artifact of AI imagery: **subtle horizontal chromatic stripes — "generation burn" or chroma banding** — that sit just below the threshold of the eye. The README's argument is precise: fine stripes in a reference image get amplified by the next generation pass into visible banding, and stripes already baked into generated video frames can be inspected frame by frame. It offers four ways to *see* the problem — an unprocessed RGB level stretch (evidence, no spatial filter), a natural-colour plus bleed-emphasis view, a grey-normalised map, and a sine-wave banding test — and one way to remove it: an **edge-preserving bilateral filter in YCbCr** with a protection mask over line art and letters, 1–3 passes, plus micro-dither so the stripes do not recur at 8-bit. It handles PNG/WebP/JPEG and MP4/WebM/MOV, exports cleaned MP4 via WebCodecs with audio passthrough, and runs at about **160ms for a 1672×941 frame on WebGPU**, with a CPU fallback.

**What's good about it:** It names a failure mode that designers see and cannot articulate. AI imagery often looks "cheap" for reasons that are not composition or colour — a faint horizontal shimmer across a flat wall, a colour bleed in a gradient — and the usual response is to re-roll the image and hope. Burn Inspector turns that into a measurable defect with a before/after evidence panel, which is the difference between taste and craft. The design of the evidence modes is unusually rigorous: the first mode deliberately applies **no spatial filter**, so you cannot be accused of inventing the pattern you are showing. And the protection mask is the right concession — the fix must not soften the lettering or the line art, which is where AI cleanup tools usually do their damage.

**Pros:**
- **It gives a name and a measurement to a real quality problem** — "generation burn" is now a term we can use in a review.
- **The evidence panel is a review artefact**: original, level-stretched, cleaned, cleaned-stretched in one PNG — exactly what a design director needs to accept or reject a fix.
- **Frame-level video inspection** with batch removal and audio passthrough is more than the usual still-image utility.
- **Local, MIT, WebGPU with CPU fallback** — no upload, no account, fast enough to use in a review loop.

**Cons:**
- **The documentation is Japanese-only**, which narrows who on a team can operate it without translation.
- **The fix is destructive-ish smoothing.** It removes a stripe by blurring chroma inside protected regions; on a textured surface that can trade banding for plastic.
- **It treats the symptom, not the cause.** The better fix is a cleaner reference image or a different sampler; the tool is a cleanup pass, not a generation strategy.
- **Young repo, no releases, ad-hoc-signed macOS build**, and the optional Ollama/molmo3 segmentation adds a second model to trust.
- **Batch/folder workflow is not documented**, so a 200-image campaign set is still a manual loop.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Every AI image that goes into the program's marketing or the platform's empty states passes through a human review, and the review currently has no vocabulary for the "why does this look off?" reaction. Burn Inspector supplies one: horizontal chroma banding, amplified and measured. That is useful in two places. First, as a **QC gate on generated imagery** before it ships — run the evidence panel, and if the level stretch shows stripes, either fix or re-shoot; do not ship the shimmer. Second, as a **diagnostic on reference images**: if the reference we feed the model already carries banding, the next generation will amplify it, which explains a class of disappointing outputs that otherwise get blamed on the prompt. The tool is too young and too Japanese-documented to put in a production pipeline today, but the practice is adoptable now: add "check for banding" to the image review checklist, and keep the evidence-panel idea — unprocessed proof beside the fix — as the standard for any cleanup we do. It is the same principle as the instrumented design audits we admire: show the measurement, not the opinion.

---
## Slop Radar
- **Neo-kitsch saturation as the new default personality.** The Young Barbican refresh (Fluoro©, 30 Nov) is genuinely art-directed — sale-signage typography, over-saturated colour, a real audience insight — but the transferable-looking part is "loud fluorescent palette," and that will be copied onto work with no insight behind it until it becomes the 2027 equivalent of the purple gradient. Loud is not a system.
- **"AI creative director" as a job title with no craft log.** Dray earns the title because there is a public record of the prompts, the costs and the failures, and a human who reads every piece. The imitators will be a persona, a headshot and a prompt pack. Ask for the log.
- **The anti-slop skill market is becoming its own slop.** This week's GitHub scan surfaced `Design-master` ("30 curated open-source design skill collections, 297 skills"), `i-dont-know-design`, `design-capability-kit`, `brandforge-skill` and more — collections of other people's rules, with no gallery and no published work. A skill that has never shipped a page is a list, not a craft.
- **"80% is the destination."** HBR names it as the most dangerous belief in business right now, and the tooling is making it easier to hold: 40 concepts in an afternoon, all competent, none finished. The tell is a deck where every option is equally plausible.

## Overall Assessment
The week's through-line is that **the craft gap has become the product gap**. The tools are converging on the same models and the same surfaces — Figma moving into ChatGPT, Plnty building a canvas around agents, Joka wrapping typographic rules around a text selection — and the differentiator in every serious example is not the model but the encoded judgement around it: Yambo's 100 measured camera moves, Joka's punctuation compression, unprompted's linter, Poser's scene graph. Meanwhile the market is repricing the last 20%: HBR's data says design-led companies still grow at twice their peers, and the designers who can finish AI output command a pay premium, even as chief design officers disappear from the top 100. The single highest-leverage move for Shareef this week is to **write the one-page art-direction spec** — the program's distinctive assets, a fixed-order prompt template, a "hardest frame first" still gate, a list of what must be present rather than what must be absent, and the name of the person who approves — because that one document is what turns the Dray method, the Plnty defaults and the Poser discipline into something the residency program can run without him in the room.

-- Artifacts --
Brief file: /home/hermes/projects/agentic-os/data/briefings/ai-design-intel-2026-12-05.md — verified written (8 item breakdowns, all with 4–5 pros and 4–5 cons). NOTE: the brief specifies /workspace/agentic-os/data/briefings/, which does not exist on this box; the live briefings directory is /home/hermes/projects/agentic-os/data/briefings/ and the file was written there.
Email: Email sent: AI Design Intel — December 05, 2026 (corrected). A first send at 11:56 EST included tldraw; a dedupe check then found tldraw had already been judged on 29 November, so it was replaced with Poser and the corrected brief was re-sent at 11:58 EST. Use the corrected message.
Vault: Vault: added 6 item(s) → 2140 total (2026-12-05). Then, after the tldraw→Poser correction: Vault: added 1 item(s) → 2141 total (2026-12-05). Figma canvas inside ChatGPT was refused as already in the vault from a prior filing (not this brief); the other seven items are filed.
