# AI Design Intel — December 17, 2026

Sources scanned: X (**available, index stale** — three `site:x.com` phrasings plus one keyword search; every status ID decoded against the snowflake epoch: @froessell **3 Feb**, @OpenDesignHQ **2 Jun**, @pbakaus **29 May**, @dashiAIxz **3 Nov**, @DanJCleary **16 Dec**. The only in-window posts surfaced were reactions to today's Slop Bench release — @shin11227, **17 Dec 09:45 UTC**, and @DanJCleary — neither a standalone find, so X again supplies confirmation, not items). Reddit (**all six subs blocked** — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion`, `FigmaDesign` each returned HTML rather than JSON to one polite request (`JSONDecodeError`); the `web_search` fallback returned only standing career/doom threads — "AI was supposed to replace designers…", "AI Tools", "Is graphic design worth studying in 2026?" — none in-window, no items). HN (**Algolia `search_by_date` with a hard `created_at_i > 1796600000` (7 Dec) filter across thirteen queries** — `AI design`, `generative design`, `typography`, `font`, `design tool`, `branding`, `logo`, `motion design`, `Figma`, `identity`, `icon`, `website design`, `SVG`; ~300 titles read). GitHub (**REST `created:>2026-12-10` on `ai design`, `generative-art`, `design-tools`, `typography`, `figma`, `image-generation`, `design-system`, `design skills ai`, `slop design`, `font generator`, `ui design agent`; the unauthenticated search endpoint hit its rate limit after nine queries and the last two were abandoned rather than retried; the `design-tools` / `typography` / `design-system` topics remain almost entirely counterfeit installers — "Siemens Solid Edge 2024", "Ansys Icepak", "Autodesk Alias Surface 2026", "FontForge", "Glyphs", all at 180★+, discarded on sight**). Google News (**five RSS queries filtered to 9–17 Dec: `AI design tool`, `graphic design AI`, `brand identity AI`, `typography font design`, `design studio AI workflow`**). Plus direct feeds: **Creative Boom, Design Week, Figma release notes and help centre, Brand New (index returned an empty body today), It's Nice That (nav only)**. Note: `last30days.py` is not present at `/workspace/last30days-pro/` — HN and GitHub were queried directly instead. Candidates considered: **68** after stripping stale, counterfeit, sponsored and already-judged. Passed the bar: **8**.

**Previously judged and deliberately not re-run:** design-hillclimb (14 Dec — re-found today at 213★ after the 51★ scan; no new capability, so not re-covered), Manual × The Social Hub (10 Dec), Color Schemer Desktop Studio (12 Dec), Design Week's trend-forecast piece (10 Dec), the 15 Dec Figma agent blog (16 Dec), and the "Figma adds GPT-6.3 Astra to Make" vendor swap already dismissed in yesterday's Slop Radar. Three of these were dropped from this brief mid-run when the vault refused them as already filed.

## Executive Summary

| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Slop Bench — daily.dev | Technique (evaluation) | ✅ Adopt it | 1,100 AI-built pages, 20 setups, 1,956 tells counted — and one sentence in CLAUDE.md beat 11 of 18 design skills |
| RepoCard | Technique | 👀 Watch it | An LLM picks layout, palette and type from a curated system, then code draws the card — no garbled AI lettering, ever |
| Awesome Tested Design Skills (Stringers) | Tool | 👀 Watch it | 881 skills run twice on the same brief, 218 worth installing, 31 named as duds — the buyer's guide nobody had |
| TasteLab — PostHog | Tool | 👀 Watch it | The human stays the taste authority: A / M / R verdicts, inline copy edits, a canvas you can draw on |
| non-slop-components | Tool | 👀 Watch it | Curation plus method instead of a ban list — with a gray test and a blur test that assume a human is checking |
| Adobe's generative-AI off switch | Idea | 👀 Watch it | A checkbox in Photoshop and Lightroom that makes the AI boundary visible — and keeps C2PA off clean photography |
| Figma Sites is closing, folded into Make | Idea | 👀 Watch it | A design tool admits that shipping a site needs SEO, a CMS and version history — and kills its own site builder |
| banana3-3d-poster | Tool | ❌ Skip it | Competent RGBA layer work, but the output is the 2026 template: floating 3D type over a product shot |

---

### Slop Bench — daily.dev

**Link:** [github.com/dailydotdev/slop-bench](https://github.com/dailydotdev/slop-bench) · browse the pages at [daily.dev/slop-bench](https://daily.dev/slop-bench) · dataset on [Hugging Face](https://huggingface.co/datasets/dailydotdev/slop-bench) · repo created **9 December**, pushed 16 Dec, Show HN **17 December 2026** (2pt) · MIT (code) / CC BY 4.0 (data)

**Type:** Technique (evaluation)

**What it is:** daily.dev had agents build **1,100 websites** — 20 setups (18 named design skills, no skill, and a single line of prompt text) × 5 page types × 5 runs × 2–4 models — then scored every page with the open-source Design Slop Cop, which counts 14 specific AI tells and returns a percentage (lower is better).

**What's good about it:** It is the first study in this space with a denominator. 1,956 tells were counted, 2.0B tokens spent, $1,250 of API cost booked — and the result overturns the whole "stack of skills" economy. Six of the 18 skills made Claude **worse** than installing nothing. Five did the same on GPT-6.2 Sol. The #1 setup on Opus 5.5 was *unslop* at 5.4; Impeccable — the most-recommended skill on X — ranked #16 on Opus (14.1 vs. a 12.5 baseline) while costing $141 for 25 pages. And the single highest-leverage intervention in the entire dataset was one sentence: "Avoid unnecessary secondary labels and descriptions. Let the layout do the explaining." With it, Opus went 12.5 → 8.5; Fable 5.2 went 7.8 → 5.3, the best result in the test, with zero invented claims. A newer model beat 13 of the 18 skills. The caveats are printed on the label: no human vote, one checker with a 5–10% false positive rate, medium effort only, single static sites — which is exactly how a research note should be written.

**Pros:**
- Every page, screenshot, agent transcript and score is public (Hugging Face + `reports/prod-1/`), so any claim here can be checked against a specific HTML file.
- It separates *taste* from *theatre*: 18 skills, 20 setups, 5 repeats each, one checker, one pinned commit — and it publishes the skill versions because six changed upstream during the three-day run.
- The most useful output is one sentence you can paste into a file today, and it costs $0.47 a page.

**Cons:**
- The score is a slop *count*, not a craft *grade*. A page can score 0 by being bland: Design Slop Cop catches purple gradients and pill badges, not bad hierarchy, weak typography or a missing concept. A low score means "no obvious tells", not "good".
- Single-brief product fiction (landing, pricing, dashboard, sign-up, docs) — nothing editorial, nothing photographic, nothing branded. It tells you nothing about poster art direction or a real content page.
- Only two of four models ran the full 20 setups, so the cross-model ranking is thin at the edges; and one skill's 20% invention rate (Taste Skill) is a sample of one brief.

**Should we...**
- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** This is the rare AI-design artifact that behaves like a print run with a denser and a loupe. For Shareef the actionable part is the finding, not the repo: the constraint lives in prose the agent reads first, and it is worth more than a library of style skills. On the Urology Unified Platform — premium dark, one accent, Inter, SVG icons — the phrase that kills most of what he is trying to avoid is already written down: no secondary labels, no explanatory captions stacked under a headline, let alignment and scale carry the hierarchy. That is a one-sentence rule for the repo's `CLAUDE.md`, and the same logic guards the Big Reef Chapter Player (a polished light theme where the temptation is a caption under every control) and the Sub-I welcome materials (where every extra label is a second voice). The measurement half matters just as much: run Design Slop Cop once against the marketing page before changing anything, so "we removed three pill badges and a stat row" is a number and not an opinion.

---

### RepoCard

**Link:** [repocard.xyz](https://repocard.xyz/) · MIT · Show HN **16 December 2026** · CLI: `npx repocard apply <user>` · MCP endpoint `repocard.xyz/mcp`

**Type:** Technique

**What it is:** Paste a repository link and an LLM designs four social-preview cards from the README, topic and language — then Cloudflare Workers code draws the final 1280×640 PNG with real fonts, from six layouts and sixteen palettes. The design is generated once and stored; star and fork counts refresh on a timer.

**What's good about it:** It solves the exact problem that makes AI-generated graphics unusable in a professional setting, and does it in one architectural move: the model chooses *layout, palette, type and a one-line tagline from a curated design system*, and **code renders the image**. No garbled lettering, no half-melted type, no 8k hyperdetail. Six layouts × sixteen palettes is a constraint, and the constraint is the reason the output is legible. It also treats the README as data, never as instructions — prompt-injection hygiene stated plainly in the copy. And it is honest about the platform: GitHub has no API for social previews, so the CLI automates the upload through your own logged-in browser with a dry run by default.

**Pros:**
- The pattern generalises beyond GitHub: LLM picks from a bounded, art-directed system; deterministic code renders the artifact. That is the difference between a template farm and a branded system.
- Real detail matters here — exact 1280×640, under 1 MB, real fonts, fallback to deterministic designs when the model is unavailable, so the tool never fails into slop.
- Self-hostable MIT Worker with any OpenAI-compatible endpoint, plus an MCP server and `llms.txt` for agent use; the bulk mode covers a whole organisation.

**Cons:**
- Six layouts and sixteen palettes is also its ceiling — everything will look like a well-made RepoCard, and repetition across many repos will read as a house style rather than a per-project idea.
- It designs the *card*, not the campaign: no photography, no typographic voice beyond a chosen face, no concept. For residency marketing it would produce a tidy frame around a claim nobody art-directed.
- GitHub-only framing; using the method for anything else means reimplementing the renderer.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The design-director takeaway is the constraint layering, not the tool. Most AI creative tooling lets the model emit pixels and hopes the type is spelled right; RepoCard separates the decision (which layout, which palette, which face) from the rendering (code, real fonts). Applied to residency social creative, that is the correct architecture: pick from a vetted set of three or four layout skeletons and one palette per surface, let the copy come from a human-approved line, and render deterministically at the exact sizes the platforms want. The result is repeatable, on-brand and free of the tells slop-bench counts. As a tool it is niche — GitHub previews — but as a worked example of controlled generation it is the cleanest thing published this week.

---

### Awesome Tested Design Skills — Stringers

**Link:** [github.com/komako-workshop/awesome-tested-design-skills](https://github.com/komako-workshop/awesome-tested-design-skills) · gallery: [stringers.io/en/skills](https://stringers.io/en/skills/) · catalog last updated **2026-12-17** (25 skills added today) · **881 tested**, 850 cards, **218 worth installing**, 840 with/without comparisons, **31 publicly excluded** · MIT (list and generator)

**What it is:** A daily-regenerated registry of open-source design skills where each skill is run on the same brief twice — once with, once without, same model — and the outputs are captured as side-by-side screenshots and 60fps recordings; 218 of 881 earn "worth installing", and 31 are publicly named as duds.

**What's good about it:** It refuses the "link dump" format that makes every awesome-list useless. Every entry carries a tested takeaway in a sentence, and several of them are cold water: on **TasteLab** the finding is "It does not make the model a better designer: the same model writing the same landing page bare is just as polished"; on **design-hillclimb** it correctly names the mechanism ("It does not produce a new style; instead, vision models from other vendors act as judges…"). The README is generated from the live catalog by script, counts are recomputed rather than typed, and each skill ships a shortlist advisor (`find-design-skills`) that only recommends cards that exist — it never installs anything. The rule of thumb at the bottom is the kind of thing a studio lead would say: reach for skills built around one job, or ones that teach a method; do not stack look-alike style templates.

**Pros:**
- It is the only place to see the *output* of a skill before installing it — the before/after captures are the review, and 31 exclusions are published rather than quietly dropped.
- Sensible categorisation (UI & Web, Scroll & Motion, 3D & WebGL, Video & Remotion, Slides, Diagrams, Brand & Posters) with licence and foundation caveats recorded per entry.
- Refreshed daily and versioned, so it acts as a live independent check on the slop-bench ranking rather than a static list.

**Cons:**
- It is a lead-gen surface for stringers.io: the verdicts, the "worth installing" bar and the traffic all point one way, and there is no published scoring rubric or inter-rater check.
- One brief, one run per skill, no repeats and no noise allowance — the same methodological gap slop-bench went to 1,100 pages to avoid. A verdict like "polished" is one person's eye, once.
- 218 of 881 "worth installing" (25%) is a low bar, and a large share of the catalog is video/3D/Remotion work that never touches Shareef's surfaces.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Read it as a screening instrument, not a verdict: if a skill has no card, it has not been looked at, and if it is on the excluded list, that is a real data point before anyone installs it into a repo. For Shareef's work the useful slices are Brand & Posters (29) and Slides & Decks (19) — the two closest to residency marketing and Sub-I welcome decks — and both are the categories where AI output most reliably collapses into template. Cross-check any candidate against slop-bench's measured rankings before believing a "worth installing" badge.

---

### TasteLab — PostHog

**Link:** [github.com/PostHog/tastelab](https://github.com/PostHog/tastelab) · created **9 December 2026** · **440★** · `tastelab v0.1.0` · Show HN 16 Dec · no licence file in the repo (see cons)

**What it is:** A local web interface plus MCP server for calibrating UI, motion and copy: the agent posts 1–12 items — HTML sketches, A/B pairs, copy variants, a calibration question, a drawing canvas — and Shareef reviews them in the browser, rating each Accept / Maybe / Reject, editing copy inline, or drawing the layout he wants, before the agent writes production code.

**What's good about it:** It puts the human in the position a design director actually occupies — choosing between structurally different directions, not editing one. Items render in sandboxed iframes; anything with `data-copy-slot` becomes click-to-edit so the *words* come back as a real diff rather than "make it punchier". The `pair` type gives a proper Prefer A / Prefer B, and the `question` type supports a 1–5 spectrum and a sketch canvas that returns a PNG of the drawing. There is a "Wrong direction — rethink from scratch" path that forces a new round instead of nudging the bad one. Project tokens and fonts are injected from `.tastelab/tastelab.toml`, so the sketches sit in the real palette (the Unified Platform's dark surface and single accent) instead of a default white card.

**Pros:**
- Captures intent as structured data — verdicts, tags, notes, copy diffs, question answers, sketch PNG — which can be logged and re-read, unlike a chat message.
- Binds to `127.0.0.1` only, iframes are sandboxed without same-origin, and `url` items are restricted to localhost — the security model is thought through and documented.
- A Rust binary with signed releases and installers for macOS, Windows and Linux — low ceremony compared with standing up a custom review harness.

**Cons:**
- It is calibration, not quality. Stringers' with/without test found the bare model just as polished — TasteLab improves *agreement*, and only helps if someone with taste actually looks and draws.
- No licence file in the repo at 440★ and v0.1.0, and it depends on an agent that speaks MCP; Shareef's stack can do that, but a no-licence beta is not something to build a process on.
- It lives outside Figma entirely. Direction picked in TasteLab still has to be rebuilt properly; nothing about type, grid or spacing survives the round-trip.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The design-director value is in the *forcing function*: three structurally different layout directions and a mandatory "wrong direction" exit, instead of a chat where the model re-renders the same card five times. That maps onto the Sub-I welcome materials and the residency marketing pages, where the failure mode is a single safe direction. It does not substitute for art direction, and on the Unified Platform I would not let an agent ship from a TasteLab pick — the pick is a brief, then it gets built to the existing tokens and reviewed in the file.

---

### non-slop-components

**Link:** [github.com/Arthur-Bressan/non-slop-components](https://github.com/Arthur-Bressan/non-slop-components) · created **15 December 2026**, pushed 16 Dec · **12★** · MIT · `npx skills add Arthur-Bressan/non-slop-components`

**What it is:** An agent skill with a 120+ component catalogue (navigation patterns, React/shadcn libraries, primitives, landing blocks, motion, mockups, inspiration sources) plus a `DESIGN.template.md` brand harness, and a six-habit method for using it — including a responsive-behaviour decision per breakpoint and two human checks before delivery.

**What's good about it:** It takes the opposite position to every other anti-slop repo of the week: rather than a list of prohibitions ("no purple gradients"), it argues that agents are bad at *taste* and need **curation plus method**. The method has teeth. "Re-tokenize before use — a copied component in your colors, radii and type is a component; pasted as-is it's slop with a different name." "Motion with a budget: 120–320ms, only to confirm touch, show state change or guide the eye, always respecting `prefers-reduced-motion`; hover has no touch equivalent by default — it gets one, or it turns off." And the **gray test and blur test**: if the hierarchy only works because a colour is shouting, or you can't tell where to look first when the screen is blurred, it isn't done. That is critique practice, written down for a machine.

**Pros:**
- The gray test and blur test are genuine design-director instruments — cheap, repeatable, and impossible to pass with decoration.
- Responsive behaviour is required per range (what collapses, what becomes a bottom sheet, what disappears between ~390px and desktop, tested at 390×844) rather than discovered at review.
- Licences and foundation caveats are recorded per catalogued library, and the supplied `DESIGN.template.md` includes governance for what the agent may decide alone versus what needs a human.

**Cons:**
- 12★, four days old, single author — the catalogue's curation has not been tested by anyone else, and the "120+ components" claim includes many libraries that are themselves the source of the template look.
- It is a large amount of text to inject into an agent's context; on a project with an established design system it risks competing with the real rules rather than reinforcing them.
- The method is advisory only. Nothing here checks the result; it relies on a human actually performing the gray test and looking at 390px.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** For the Unified Platform this is the most directly usable document of the week *if* it is cut down: keep the motion budget, the responsive-behaviour rule and the two tests; drop the 120-component catalogue, because the platform already has Inter, SVG icons, a single accent and a dark system and does not need to be introduced to shadcn libraries. The blur test alone is worth adopting as a standing check on the patient-detail screens — if the first thing you see blurred is a status pill rather than the patient's name, the hierarchy is being carried by colour. On the Big Reef Chapter Player's light theme the gray test is the relevant one: strip colour and confirm the type and spacing still do the work.

---

### Adobe's generative-AI off switch

**Link:** [Creative Boom — "Adobe gives creative pros an 'off switch' for generative AI"](https://www.creativeboom.com/news/adobe-gives-creative-pros-an-off-switch-for-generative-ai/) · **16 December 2026** (Katy Cowan) · ships in Photoshop **28.1**, Lightroom Classic **16.1**, Lightroom **10.1**

**What it is:** A Preferences checkbox — "Enable generative AI features" — that turns off every generative feature in Photoshop (desktop and web) and Lightroom (desktop, Classic, web), keeping the non-generative tools and greying out the rest so you can see which menu items are AI. (Previously covered 11 Dec via Design Week, new: the shipping switch.)

**What's good about it:** The greyed-out state is the thoughtful part: it turns the AI boundary into something visible in the interface rather than something you have to remember from a release note. Select Subject and Masking keep working. Adobe's Deepa Subramaniam names photojournalists and editorial requirements and concedes "this addresses only part of what you've asked for". The context is real: the New York Times told contributing photographers not to use Photoshop 2027 (28.0.0) in late November because some features invoke generative AI "in ways that may not be apparent" and can attach metadata marking a real photograph as AI-generated; Adobe's stock is down more than 40% in 2026, closing at $204.93 on 14 December. Illustrator and InDesign get the switch in January, Premiere and After Effects in spring, with enterprise-level admin control to follow.

**Pros:**
- Provenance hygiene: if a generative remove on a stray cable can get a photograph flagged as AI downstream, an off switch is a deliverable-protection control, not a preference.
- Making the boundary visible in the menu (rather than hidden in a dialog) is the right UX for a professional tool — an agency can now see at a glance which of its tools are generative.
- Adobe committed publicly to finer per-feature control and org-level admin policy, which is the layer a hospital communications team actually needs.

**Cons:**
- Generative AI is **on by default** and this is an opt-out; and turning it off does not strip Content Credentials already written into existing files or touch third-party plugins.
- It is a checkbox. The heavy lifting — per-feature control, org policy, Premiere and After Effects — is "coming", which is to say not here.
- Photoshop is not where most of this design work lives; if the residency materials are built in Figma and the web work in code, the switch changes nothing this week.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The item is a signal rather than a feature: a major vendor just conceded that some clients and some photographs need work that was never touched by generation, and put the control where a user can see it. For Montefiore-adjacent work — patient photography on the platform, clinician headshots in Sub-I materials, anything that may end up in a compliance review — the defensible position is a clean file with no C2PA provenance ambiguity, and this is the first shipping way to guarantee that in Adobe's own apps. Watch for the January Illustrator/InDesign release and the org-level controls before writing it into a process.

---

### Figma Sites is closing, folded into Figma Make

**Link:** [Figma Help Center — "Figma Sites beta coming to a close"](https://help.figma.com/hc/en-us/articles/45691199003799-Figma-Sites-beta-coming-to-a-close) · known-issue note dated **15 December 2026** · posted to HN 16 Dec

**Type:** Idea

**What it is:** Figma's site builder — the beta that let people publish real websites straight from a Figma file — ends **1 February 2027**. Sites files that haven't been migrated go offline; a free "Move to Make" tool rebuilds the site in Figma Make in 3–15 minutes with a Payload CMS, database and admin panel; the custom domain does not transfer until you publish the Make site; no new sites can be created in Sites.

**What's good about it:** The reasoning Figma gives is the most honest thing a design-tool company has said all year: "the Sites beta showed us that people want to ship real websites through Figma, not only design them. Running a site takes more than building it: teams also need tools for SEO, localization, version history, and content updates after launch." That is a design-tool vendor admitting the last mile is not a canvas. It also draws the new boundary clearly — designing the page stays in Figma Design, building and running the site moves to Make with a CMS and code that uses your design-system components, and the two are stitched back together by pasting desktop/tablet/mobile frames into a Make prompt.

**Pros:**
- A clear, dated deadline with a free migration path and a documented safe sequence: move, review, publish, then transfer the domain — the kind of guidance AI-era tooling rarely provides.
- The CMS and admin panel mean published sites get content editing that does not require a designer, which is the actual condition for a program site staying current.
- Pasting the three breakpoint frames as one prompt with the frames named is a genuinely better handoff pattern than annotating a redline.

**Cons:**
- Post-migration edits run on AI credits, and hosting infrastructure for Payload-backed Make projects is "currently in beta and free" with pricing to be announced — a cost base that shifts after you have committed a client domain.
- Large sites with many images or videos are a known broken case as of 15 December; the migration is not clean for media-heavy pages.
- It narrows the exit: a made-in-Figma site now sits on Payload and Make's runtime, and moving off Figma entirely means re-hosting before 1 February.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** Nothing Shareef currently hosts is on Figma Sites, so this is not an action item — it is a marker for how the design-tool pipeline is settling. The premium client-style websites he wants to produce should stay where he controls the markup: the record of this year is that canvas-native site builders get absorbed into agentic builders with CMS and AI credits, and the designer's durable contribution stays the system (tokens, components, type) rather than the hosting. Worth watching precisely because the trade-off on display — convenience and content editing against dependence on credits and a proprietary runtime — is the same trade-off he would be asked about when recommending a platform to a client.

---

### banana3-3d-poster

**Link:** [github.com/maobao-ai/banana3-3d-poster](https://github.com/maobao-ai/banana3-3d-poster) · created **11 December 2026**, pushed 15 Dec · **207★** · MIT · sibling: banana3-25d-parallax

**What it is:** A Google Antigravity agent skill that takes one flat product photo or portrait and, using Nano Banana 3's native RGBA output, splits it into depth layers, sets auto-generated "selling-point" copy across a 50-font catalogue with front and back typography layers, and renders a 60fps 3D spatial-typography poster through HyperFrames.

**What's good about it:** The technique underneath is better than the genre it produces. It decompresses the subject into up to N native RGBA layers, restores occluded background, then runs `verify_poster_layers.py` to realign the layers and paste the product's or face's interior pixels back losslessly from the original — claiming 99.6% fidelity, with a difference heat-map and a per-layer redo when the number comes in low. That is a genuine answer to the category's biggest defect: AI redrawing a logo, a package microtype or a clinician's face into something slightly wrong.

**Pros:**
- Lossless re-paste of subject details plus an automated fidelity score is exactly the right engineering for commercial work where the product or the person must not be redrawn.
- Every task saves its prompts (`prompts.md` / `prompts.json`) and a timestamped folder, so a run can be reproduced or resumed after a server-side 503.
- Three depth-strength presets and a `subtle` motion style show the author understands subtlety is a setting, not a style.

**Cons:**
- The output genre is the 2026 version of the chrome blob: floating 3D type wrapped around a product, "Vogue / luxury e-commerce", invoked by one sentence. A template by any other name still reads as a template.
- It writes the copy. "Auto selling-point extraction" means the model invents claims about a product — the same failure slop-bench found on 8 of 1,100 pages, with no brief to fact-check against.
- Locked to Google Antigravity for the image model and to Node + FFmpeg + HyperFrames; docs are Chinese-first with an English README; 50 pre-set "commercial" fonts make the look pre-decided before anyone looks at the subject.

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** The engineering is respectful and the fidelity check is worth remembering, but a poster generator whose first decision is "which of 50 luxury fonts" is doing the art direction in a lookup table. On a residency social frame this would produce a floating wordmark around a building — the most recognisable AI-commerce look of the moment, and the exact thing the brief exists to steer away from. If a depth-layered still is ever wanted for a platform hero, borrow the RGBA-split-and-re-paste method and art-direct the type by hand.

---

## Slop Radar

- **Skill-stacking as a proxy for taste.** Six of 18 popular design skills made Claude *worse* than nothing, and one sentence beat eleven of them — installing more packets is now a measurable *negative*, not a neutral habit.
- **Design.md theatre.** A "borrowed brand DESIGN.md (Linear)" scored 15.5 against a 12.5 do-nothing baseline: copying another brand's token file imports someone else's look and a false sense of having a system.
- **Auto-written proof.** 8 of 1,100 pages carried numbers that appeared nowhere in the brief — all from one model, one skill at 20% — and today's poster skill ships "auto selling-point copy" as a feature. Any claim, stat, testimonial or logo must be traceable to the brief or it doesn't ship.
- **The floating 3D type poster.** "3D spatial typography over a product shot" is a set of presets now, not a decision; it is the new chrome blob and it reads as a stock asset at any size.
- **One-prompt websites.** Figma folding Sites into Make is the year's clearest admission that a generated page is not a website — SEO, version history, localisation and the content-editing admin are the parts no prompt supplies.

## Overall Assessment

Within twenty-four hours two independent tests landed on the same conclusion from opposite directions: daily.dev's Slop Bench built 1,100 pages across 20 setups and found the model and a single written constraint beat the entire skill economy, while Stringers' catalogue ran 881 skills with and without and reported that the better ones don't make the model a better designer at all. The centre of gravity is moving from *generating* to *measuring* — noise floors, blind picks, pinned checkers, published exclusion lists. Almost nobody is yet measuring the thing a design director cares about (hierarchy, typographic intent, a decision), so the winners are the people who own the judging eye, not the prompt collection. The single highest-leverage move for Shareef this week is small and unglamorous: add two sentences to the repo brief the agent reads first — "Avoid unnecessary secondary labels and descriptions. Let the layout do the explaining." and "Never invent testimonials, logos, user counts or stats." — then score one page of the Unified Platform with Design Slop Cop to get a before number, so the next change to that dark surface, the Chapter Player or the Sub-I materials is a measured improvement and not a matter of taste.
