# AI Design Intel — December 12, 2026

Sources scanned: X (**available, index stale** — six `site:x.com` phrasings across "AI design" tool, "design director" AI typography, Figma AI plugin/design system, and three follow-ups. Search order is not chronology, so every status ID was decoded against the snowflake epoch: the ~20 results ran 3 Feb – 11 Nov, with exactly one inside the window (a trending page for MagicPath's Juice-1, dated **4 Dec** — already judged on 7 and 8 Dec, see the dedupe note). Everything else was dropped — @froessell 3 Feb, @tkkong 18 Mar, @GoogleAI Stitch 18 Mar, @amasad / @cursor_ai 24 Jul–29 Jul, @YC 7 Aug, @barashkov 1 Oct, @aakashgupta 29 Oct, @AIandDesign 11 Nov. X contributes vocabulary, not items, for the sixth day running). Reddit (**all six subs blocked** — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion`, `FigmaDesign` each returned an HTML challenge body rather than JSON to one polite request with a browser UA, the expected datacenter-IP behaviour. The `web_search` fallback surfaced threads but none with a verifiable publish date, so Reddit supplies reaction, not items — sixth consecutive day). HN (**`hnrss.org/newest` returned 502 Bad Gateway again on `AI design`, so Algolia `search_by_date` was used throughout with a hard `created_at_i > 2026-12-05` filter across five queries — `AI design`, `generative design`, `typography`, `design tool`, `brand identity`; ~60 in-window stories read, and this week produced two real items plus one of the best Show HN posts in a month**). GitHub (**REST `created:>2026-12-05` across `ai design`, `generative-art`, `design-tools`, `typography`, `image-generation`; ~48 repos read. The `design-tools` query is now almost entirely counterfeit software — "Figma Professional Free", "ExpressVPN Prime Free", "Illustrator Rakalor", an "After Effects Bebamar" — plus Chinese-language CoreGold virtual-card funnels attached to Nano Banana 3 news; all discarded on sight. Rate limit hit on the sixth query, which cost nothing). Google News (**six RSS queries filtered to 5–12 Dec: `AI design tool`, `brand identity design agency`, `new typeface released`, `AI art direction designer`, `creative agency rebrand`, `AI design studio`**). Direct design-press feeds (**Design Week, Creative Boom, Dezeen design, Awwwards blog, Typecache font news, Figma blog**). Aggregator note: `/workspace/last30days-pro/last30days.py` and `/workspace/last30days.py` both remain absent on this box (the `last30days-pro` tree did not survive the 3 Dec two-box split), so the one-shot HN+GitHub+News pass was reproduced with the individual queries above.

**Previously judged and deliberately not re-run:** FLORA Ivy, Sibling Rivalry × Heisman, Design Week's "a designer should know their tools", Sam Rose's design-system harness, Saint-Urbain × Casa Macha, SKINN × Aquafin, "What Makes Generated UI Good?", Creative Bloq's handwriting-font piece (11 Dec); Nano Banana 3, Google's "AI in the AI Era" identity, Design Week's trend-forecast essay, Manual × The Social Hub, Wedge × Ojalá, Slop Sans, text-to-collage, moodboard-first (10 Dec); Canva Cora, Canva Craft, JKR × New York Philharmonic, ABC Stefan, Wield (9 Dec); Art Direction Daily, Figma drift, Systomic, Creative Boom's 50 fonts, Atlassian's AI Interaction Guidelines, `3bdulrahmanOthman/design-director` (8 Dec).

**Previously covered, new:** MagicPath **Juice-1** (launched 4 Dec, judged 7–8 Dec). An independent hands-on teardown this week is the first hard evidence on it, and it is not kind: $0.64–$2.21 per generated page with no public pricing page (`/pricing` 404s), a 167-second median wait, 1,300–2,400-line single-file HTML output, and an average **6.6/10** across visual craft, UX and engineering with 2.5:1 contrast ratios, fabricated street addresses, a form that claimed success without a network request, and raw search input rendered via `innerHTML`. More damaging to the pitch: of 23 Juice pages in Juice's own public benchmark export, 21 used Juice's hosted image generation (151 native photo slots) while none of the 92 rival outputs had equivalent slots — they used stock-photo links. The "92% slop-free" headline partly measures an image pipeline, judged by a judge MagicPath built, over briefs MagicPath picked. Verdict unchanged: watch it, don't quote the number.

**Screened and dropped:** Hue.AI (11 Dec — 30 image and 25 video models behind one login and one credit balance is subscription consolidation; the genuinely good artifact is the designer's spreadsheet mapping assignments to models, and that isn't for sale); World Labs **Atlas** Darkroom + Splat Lens (11 Dec — announced on X with no docs, pricing or export detail; revisit when there is one); **Kavero Studio** (11 Dec, 5★ — open-source Canva alternative, beta, one author, 34 commits); **DesignVerse** Mac app (11 Dec — "Engineering Context Layer" is a positioning line, not a described capability); **ShaderSea** (9 Dec — a shader toy with a seed and a space bar, no art-direction controls); **Common Edge**, "If Everybody's Using AI, What's An AI Design Studio For?" (5 Dec — a genuinely good essay, but about architecture *pedagogy*, and its subject is the professor's authority, not the work); **DesignRush**, "Your Rebrand Isn't Finished Until AI Stops Using the Old Name" (10 Dec — right observation, agency explainer, no method past "update your listings"); **Sans AI** (10 Dec Dezeen re-report — judged 6 Dec, no new capability); **Canva Cora** (re-reported all week from a 12 Dec syndication — judged 9 Dec); **Creative Boom's 50 fonts for 2027** (7 Dec — judged 8 Dec); **Design Week's trend-forecast essay** (10 Dec — judged 10 Dec); `SpaceZephyr/awesome-design-for-agents` (75★ now — judged 11 Dec on the same grounds); **Ralph Appelbaum's Manchester City Museum** (11 Dec — spatial/exhibition design with no argument we can use on a screen).

Candidates considered: 67 after stripping stale, sponsored, counterfeit and already-judged. Passed the bar: 8.

## Executive Summary

| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Riotters — Aevion Lidar Drone case study | Work | ✅ Adopt it | A scene reference before a moodboard, a six-column grid, and three hand-written scripts between Cinema 4D and the browser — the most disciplined web case study of the week |
| Color Schemer Desktop Studio | Tool | ✅ Adopt it | One brand colour into an even perceptual ramp with role-named tokens, exported to Figma Variables and to agents over MCP — the exact fix for improvised hex codes |
| Twistly — "We designed 52 templates. People chose blue." | Idea | ✅ Adopt it | Hard numbers on why your default template *is* your brand: 99% of chat users kept the preselected one |
| OpenShanshui | Workflow | ✅ Adopt it | 570 painted peaks, a 10 km camera path, zero AI video frames — model for material, code for camera, and they shipped the whole kit |
| Nothing Ear (note) | Work | 👀 Watch it | AI hardware that refuses to look like AI hardware: machined aluminium, a Walkman button, no glowing orb |
| 205TF × Matthieu Cortat — Clarenville | Work | 👀 Watch it | A variable axis between Baskerville and Clarendon is a design-history argument expressed as a control — brilliant idea, unproven middle |
| OpenType moves to the Unicode Consortium | Idea | 👀 Watch it | The quiet structural change under every font we license, with a 2027 cutover and no timeline |
| Motion Skills | Technique | 👀 Watch it | Treats motion taste as a document — art-direction and originality references an agent must read before it picks a shot |

---

### Riotters — Aevion Lidar Drone

**Link:** [Awwwards — "Lidar Drone Scanning — Case Study"](https://www.awwwards.com/lidar-drone-scanning-case-study.html) · dated **10 December 2026** (feed 9 Dec) · studio: [Riotters](https://riotters.com/), Szczecin, Poland
**Type:** Work

**What it is:** A landing page for Aevion, a fictional R&D lidar drone, built by Riotters as a self-initiated proving ground: a scroll-synchronised 3D drone that flies between layouts, monochrome technical art direction, and three purpose-written scripts that bridge Cinema 4D and Blender exports into a browser scene. It took Site of the Day, a Developer Award, FWA of the Day and CSSDA of the Day.

**What's good about it:** The process order is the lesson. Riotters start from a *scene*, not a moodboard — "before we draw a single line, we look for a scene" — and this one is the Battle of Hoth: angular retro-futuristic machines bathed in cold white. That reference then hardens into a system: pale greys and dark graphite marine tones, technical lines on a simple wide-column grid, a neo-grotesque paired with a technical monospace to carry the engineering character. The 3D work is treated as a system that must survive real behaviour rather than a hero video that plays once: the drone has to be waiting in the right place after any scroll, jump, reverse or menu click, so they built blocking, skipping and smooth-transition logic and synced it to navigation. Each motion layer — vertical camera drift, cursor reaction, laser with particles, propeller blur — is authored separately and stays consistent with the others. And they wrote the tools the pipeline was missing: `combine_sections.py` pastes per-section animation files onto one shared timeline by matching object names and lifting camera position from each segment; `replace_anim_range.js` re-inserts full-precision keys into a gltfpack-compressed model only in the frame range where jitter is visible; `remove_subtree.js` strips unused rigs and laser geometry along with their orphaned materials and buffers. There is also a separate mobile animation rather than a 1:1 port — the correct call, and the one most studios skip.

**Pros:**

- Art direction derived from a single cinematic scene, then expressed as palette, grid and type pairing — repeatable method, not a vibe.
- Every frame-level decision is defended by behaviour (scroll in both directions, cursor, menu jumps), not by a screen recording of the happy path.
- The compression workaround is the professional detail: compress geometry, keep animation at full precision, because that is where viewers actually see the break.
- Two full-width sections deliberately drop the 3D model, so the page has rhythm instead of one continuous effect.

**Cons:**

- A fictional product means no real constraints — no SKU taxonomy, no compliance copy, no localisation, no CMS the client will actually edit. The layouts have never been stress-tested by content.
- The whole effect rests on a bespoke GLB and a scroll-choreography script; reproducing it for a client means a 3D artist, a technical script and a mobile variant. The cost is invisible in the case study.
- Hoth is a genre move. It is well executed and it will date, and the same cold-white-industrial register is now the default look of every AI and defence-adjacent site.
- Nothing in the write-up addresses `prefers-reduced-motion`, keyboard traversal of the scroll choreography, or what the page weighs on a mid-range Android. A page this motion-heavy needs those answers on the record.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Because it is a method we can run on Monday, and it names the failure mode of most AI-assisted web work. The failure is that generation starts with a prompt and arrives at a layout; Riotters start with a *scene*, then derive the palette, the grid, the type pairing and the motion from it — which is exactly the sequence a design director would impose and exactly the one a model will skip. The type pairing (neo-grotesque for voice, technical mono for data) is directly transplantable to the Urology Unified Platform's dark UI, where Inter is doing both jobs and the numbers would read better in a mono. The wide-column technical grid with deliberate full-width interruptions is the structure the Big Reef Chapter Player wants for its intros — one section that breaks the column is what makes a light theme feel art-directed rather than assembled. And the three scripts are the argument Shareef needs when a client asks for "a 3D site": the visible 3D is 20% of the work; the other 80% is making it behave.

---

### Color Schemer Desktop Studio

**Link:** [colorschemer.com/app](https://colorschemer.com/app) · surfaced on HN as "Show HN: I built a desktop app for creating and exporting color systems", **10 December 2026** · Mac (Apple silicon + Intel) and Windows (x64 + ARM64), free public beta
**Type:** Tool

**What it is:** A desktop colour studio that takes one brand colour and builds a working system from it — even monochrome sequences, harmonies, purpose-named token groups, WCAG pair checks — then exports the named set to Figma Variables, `.ase`, `.sketchpalette`, CSS, JSON, Swift, Kotlin and XML, with an MCP bridge so coding agents read the same tokens instead of inventing hex codes.

**What's good about it:** It works in the spaces where ramps actually look even. LCH and OKLCH for perceptual steps and steady hue, HSLuv so equal lightness looks equal, HCT for Material-style tonal palettes, plus RYB for painter's-wheel harmonies and CMYK for press-like ramps. That is six real models and it matters: the reason most brand ramps look machine-made is that they were stepped in RGB, where the eye reads the middle of the scale as muddy. The second good decision is naming. Colours carry role names — `brand-primary`, `button-hover`, `monochrome7` — so the export reads like the codebase rather than like a palette, which is the difference between a designer's file and a developer's file. There is out-of-gamut flagging, contrast checking as you go, an offline private library per client, and keyboard shortcuts on a desktop app rather than a browser tab. Most importantly, the MCP angle is the only genuinely AI-native thing in this week's tool crop: give the agent a stable, named token set and it stops generating `#7c3aed`.

**Pros:**

- Perceptual colour spaces as first-class controls, not a marketing bullet — LCH, OKLCH, HSLuv, HCT, RYB, CMYK all reachable.
- Purpose-named token groups that survive export to Figma Variables and to code, which is the part every palette generator skips.
- Offline, private, per-client libraries — relevant when the work includes personnel-adjacent material that should not sit in a consumer cloud tool.

**Cons:**

- The page's own numbers do not reconcile: the hero says "run one colour through 48 models", the feature list says "switch between 13 color models", and the FAQ lists six. Which is it?
- MCP support is headlined in the export section and then called "coming soon" in the FAQ. Do not build a workflow on it this month.
- No Linux, no iPad. If the design work moves between machines, this is a Mac-or-Windows decision.
- Free beta with "post-beta pricing has not been set" is a future hostage situation for a library you have invested in. Export formats mitigate it; they don't remove it.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** The Urology Unified Platform is built on a single accent over premium dark, which means the accent has to be right at every step it appears — hover, active, focus ring, chart series, disabled. That is a ramp problem, and it is currently being solved by eye and by hand in CSS. Color Schemer is the smallest possible intervention that fixes it: one brand colour in, an even OKLCH scale and role-named tokens out, straight into Figma Variables and the design tokens the platform already reads. It also closes the specific hole that produces AI slop in this codebase — an agent asked to "add a chart colour" inventing one. If the token set is named and exported, the agent has nowhere to improvise. Buy nothing; the beta is free. Spend one afternoon producing the platform's ramp, export it, and treat the exported file as the source of truth. Then repeat for the residency marketing palette, where the same problem exists in Canva templates.

---

### Twistly — "We designed 52 templates. People chose blue."

**Link:** [twistly.ai/presentation-template-colors-research](https://twistly.ai/presentation-template-colors-research/) · published **10 December 2026** · by Roman Merinov · Twistly (PowerPoint add-in)
**Type:** Idea

**What it is:** A usage study of a 52-template gallery: blue templates were 25% of the catalogue and 41% of the decks made; five templates took 47% of all decks; a brand-new template placed in the top slot reached 16% of gallery pickers within weeks; and in a chat flow where one template is preselected, **99% of users kept it**.

**What's good about it:** It measures the thing designers pretend isn't the variable. The headline is "people chose blue", but Twistly then dismantles their own headline: the most-used template had been a default earlier in the summer and the add-in remembers a returning user's last choice, and once you remove it the other twelve blues sit at their shelf share. What survives is more useful — the *default* did the work, not the colour. The chat flow is the proof: one preselected template, 99% acceptance, against 4% for the same template when people chose from a gallery. Position matters too, but asymmetrically: a red template placed above a blue one still lost six to one, and a mustard template in the same top block as a new blue lost three to one in November and five to one in December. The framing of *why* is the sharpest part — they line up four established effects (blue as the world's favourite colour, ballot-style position bias, default-as-endorsement, choice overload under deadline) and then add a fifth that names our actual enemy: defensive decision-making, picking the option that is easiest to defend. "Nobody has ever had to explain a blue slide."

**Pros:**

- Real usage numbers with a methodology table, date ranges and excluded internal accounts — not a survey of stated preference.
- It publishes its own confound and re-runs the number without it, which is rarer than the finding.
- The operational conclusion transfers to any surface with a gallery: first slot and default are product decisions, and more options do not spread demand (cutting 52 templates to 15 pushed the top five from 47% to 67%).
- "Colour does not sell" — bright and safe starters converted to paid at the same rate, which kills the assumption that bold templates are a growth lever.

**Cons:**

- It is vendor data from a presentation add-in. The population is people making a deck under time pressure, which is precisely the behaviour a design director is trying to design *out* of an organisation.
- "Blue wins" is the finding that will get repeated by people who did not read the correction, and it will be used to justify the exact default the study should be warning against.
- Template choice is not design quality. The study cannot see whether the blue deck was any good, and five templates taking half the decks is as much a failure of catalogue design as a fact about taste.
- The warm-colour underperformance has no control for contrast or photography — warm templates may simply have been worse templates.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Because it converts a taste argument into a decision rule Shareef can actually enforce. The residency program hands people templates — Sub-I welcome decks, call-schedule slides, Grand Rounds title cards — and every one of those surfaces has a default. If the default is the blue one, the program's visual identity is blue regardless of what the brand guide says, and 99% of people will never change it. The fix is not to argue for a bolder palette; it is to make the *first* slot and the *preselected* option the on-brand one, and to cut the gallery down so the safe choice and the right choice are the same object. This is also the argument for the Urology platform's single accent: one accent over dark is a default with nowhere to hide, which is why it reads as designed. And it is the counter-argument to any "let's give them 40 templates" request: more options do not spread demand, they concentrate it on whatever is first.

---

### OpenShanshui

**Link:** [github.com/flowith-ai/OpenShanshui](https://github.com/flowith-ai/OpenShanshui) · created **11 December 2026** · MIT (code and paintings) · 10★ · directed by DK, built on Flowith
**Type:** Workflow

**What it is:** The complete production kit behind *Ink, Then Mountains* (墨落成山), a 26-second 2.39:1 shanshui film: 570 painted peak-cards generated as stills in Nano Banana 3, assembled into a 10 km Blender scene by Python, path-traced in Cycles, composited and graded in Python, scored, and cut — with the world also exported as JSON and re-implemented in three.js. "No AI video model made a single frame."

**What's good about it:** The inversion. Every AI video workflow of the last two years asks a model to invent camera, light, timing and material at once, which is why the output has the tell — drifting geometry, mush where a decision should be. OpenShanshui uses the image model for exactly one thing (painted material: 16 peaks and a colossus, each in four styles — ink, blue-green, splashed colour, night — plus clouds, a pine, a seal, a moon) and then puts camera, light, timing and compositing in code. Each peak is a flat card that turns to face the lens, so from every angle it is still a painting, while the parallax between near and far peaks is real; their feet melt into a 3D cloud sea and distant peaks fade toward the colour of the silk, the way a real scroll recedes. The style transitions *spread* from a point in world space with a ragged edge rather than cutting, and every material reads how far each front has travelled at that spot. Every event — the drop, a peak breaking the cloud at 3.1s, the colossus at 11.9s, the ink burst at 17.19s, the seal at 23.95s — lands on a beat of the score. Rendering is frame-addressable, so a fix re-renders only the seconds it touches and a stopped render resumes. Total cost: under $45 in credits, trial rounds included.

**Pros:**

- The whole thing is shipped: scene script, compositor, every painting in four styles at four sizes, the score, the cut-out cleaning tools (`defringe.py`, `fix_remnants.py`), the JSON layout with per-frame camera and style spread, and a one-file three.js version you can fly through.
- The asset library is independently useful under MIT — 16 transparent painted peaks plus a colossus, clouds, pine, seal, moon, night sky — for posters, key art, wallpapers or a single-frame hero image.
- The pipeline is model-agnostic. Paint a new sheet with any tool, cut it into peaks, run the cleaning scripts, and the same world, flight and styles render with your art.
- On-beat event placement is a real motion-design discipline, not a setting: the score is the timeline, and moving a beat moves the cut.

**Cons:**

- It is a Chinese ink landscape. Within a month this look will be on a hundred portfolios, and the technique's value will be in the transfer, not the aesthetic.
- A 170 MB repo requiring Blender 5.3, Python with numpy/OpenCV/Pillow and ffmpeg is a technical director's tool, not a designer's. Shareef would be commissioning it, not running it.
- The code was written by an AI coding agent from the director's notes and one director has exercised it. Expect the "make your own" knobs to be documented better than they are robust.
- 26 seconds proves a hero loop. Nothing here demonstrates a three-minute brand film, dialogue, or human performance — the parts where this pipeline has no answer.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Because it is the clearest published answer to the question this brief keeps asking: what does *controlled* generation look like? Not a better prompt, and not a seed — a division of labour where the model makes material and the code makes decisions. That is a rule Shareef can apply to every AI-assisted deliverable on his desk. For the residency's recruitment and commencement films, the practical version is: generate stills and textures, then move the camera in code or in After Effects, and never let the model choose the cut. For the Big Reef Chapter Player, the peak-as-card trick is a genuinely useful idea for layered depth in a light theme — flat painted elements that always face the viewer, separated in Z so the parallax is real, with distant elements fading toward the background colour instead of using a blur. It also gives a defensible answer to "can we just use Sora for this": yes, and it will look like everyone else's.

---

### Nothing Ear (note)

**Link:** [Dezeen — "Brutalism and the Walkman inform design of Nothing's first AI product"](https://www.dezeen.com/2026/12/09/nothing-ai-ear-note-earbuds-brutalism-walkman/) · published **9 December 2026** · by Rima Sabina Aouf · product: [nothing.tech/products/ear-note](https://nothing.tech/products/ear-note), on sale 15 December
**Type:** Work

**What it is:** Nothing's first AI-centred product: earbuds plus a "Super Mic" case in square-edged machined aluminium that doubles as a standalone dictaphone, with tactile record and talk buttons borrowed from the Walkman and only two clear capsule windows left in an otherwise opaque body. It transcribes through ElevenLabs Scribe v3 into a monochrome list in the Essentials app.

**What's good about it:** The design brief is the interesting artifact: *"We didn't want to make another product to carry. Instead, we focused on something people already use every day."* That single sentence is a better AI-product strategy than most of what shipped in 2025 — wearables failed because they asked people to adopt a new object and a new behaviour at once. The physical decisions follow from it. The case is the recorder, so recording doesn't require the earbuds or the phone; there is a hardware button, not a voice command; there are two buttons, record and talk, with different tactile identities. And the visual language is the statement: brutalism, machined aluminium, a Walkman reference, no gradient, no assistant avatar, no breathing light. Nothing's reputation is transparency, and they deliberately took it away here — the article notes it's a departure, with only two clear windows left. The consent design is unusually explicit for a recording device: a live LED on the case, a mandatory spoken notification before call recording, manual activation only. That is design doing policy work.

**Pros:**

- Proves an AI product does not have to *look* like an AI product — restraint is available as an art direction, and it reads as more premium than the alternative.
- The "object people already carry" brief is a reusable test for any AI feature in the residency app or platform: does it attach to an existing habit, or invent one?
- The monochrome, calm recording list in the app is the right register for a utility — no cards, no gradients, no celebration states.
- The hardware affordance (press to record, LED, spoken notice) makes the privacy story legible without a settings screen.

**Cons:**

- It is a consumer product, not a method. There is nothing here to install, and the design lesson is available from the photographs alone.
- The AI itself is commodity: transcription plus six preset summary templates. The design is carrying a capability that every phone will have.
- Brutalism-plus-Walkman is safe nostalgia. It is the reference every hardware brand reaches for when it wants credit for taste, and it will be legible as a 2026 move in about eighteen months.
- A recording device in a meeting room has a social cost the object doesn't solve — the article quotes the industrial design, not the awkward conversation.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** The transferable lesson is one line, and it applies directly to residency marketing: when you are selling an AI capability, show the object or the outcome, never the intelligence. Every AI-forward piece of creative the program has produced tends to reach for the same signals — a glow, a gradient, a chat bubble, an abstract particle field — and Nothing's answer is a milled aluminium rectangle with a button on it. For Sub-I welcome materials and recruitment creative, the visual test becomes: does this look like something a person would own, or like a screenshot of a model? The other half is the brief itself. The residency app has a dozen AI-adjacent ideas floating around it; the filter should be "does this attach to something applicants and residents already do", and Nothing's answer — don't make another thing to carry — is the sentence to put at the top of that document.

---

### 205TF × Matthieu Cortat — Clarenville

**Link:** [205.tf/typefaces/collection/clarenville](https://205.tf/typefaces/collection/clarenville/clarenville) · released **9 December 2026** (per Typecache font news) · 205TF, France, with Matthieu Cortat · 90 styles + 20 variable files, Roman and Italic
**Type:** Work

**What it is:** An editorial serif family built around a single variable axis called "Morphing" that moves between two historical archetypes: a delicate, high-contrast model derived from Baskerville, and a massive, low-contrast, pronounced-serif model derived from Clarendon. Four Display styles take the opposite approach and push each pole to an extreme — a narrow Baskerville-derived Roman and Italic at one end, slab-derived display forms at the other.

**What's good about it:** Almost every variable axis shipped in the last five years is a parameter of *one* design: weight, width, optical size, slant. Clarenville's axis is an argument between *two* designs from different centuries — the refined book face of the eighteenth century and the industrial slab of the nineteenth — and the family's position is that they are poles of one system rather than opposites. That is a design-history idea expressed as a control, which is a much rarer thing than a new axis. The intermediate instance is treated as the product, not the compromise: "rather than opposing one another, the two archetypes represent the poles of a single system, within which variations reveal new formal balances." And the Display cuts are handled correctly — they exaggerate rather than scale up, narrowing the Baskerville extreme and thickening the slab extreme, which is what a display cut is for. The OpenType set is a working editorial toolkit: small caps both ways, oldstyle and tabular figures, case-sensitive forms, discretionary ligatures, scientific inferiors, ordinals, and arrows as `ss01`.

**Pros:**

- Genuinely new axis semantics — a morph across historical models rather than a parameter sweep of one.
- 90 static styles plus 20 variable files in Roman and Italic, with the full editorial OpenType set, at one foundry and one licence.
- The Display cuts give a magazine a headline voice and a text voice from the same family without a second purchase.
- Concept is legible in one specimen page: a client can see what it does, which is not true of most variable releases.

**Cons:**

- The two archetypes already share a lot of skeleton, which is why the morph works at all — but it also means the middle instances risk being the least interesting ones, and the middle is where most text will sit.
- 90 styles is a file-management and licensing problem for a small practice; most projects need four and will pay for a library.
- Prices and single-weight availability are not on the page; 205TF licences by style and by use, and that conversation is a week of someone's time.
- A morphing serif reads as a trick at display sizes. The first campaign that uses it will make the mechanism the idea, and then it will be dated.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Because it names a problem Shareef actually has: one family that can hold both a refined editorial headline and a sturdy data table. The Urology platform runs everything in Inter — correct for UI, thin for a program that also produces Grand Rounds invitations and recruitment mailers — and the usual answer is to buy a serif and then discover it has no tabular figures or no small caps at the exact moment a schedule needs them. A family whose whole premise is the tension between refinement and industrial robustness maps onto the two registers the program works in: the academic/editorial register of a university department and the clinical/operational register of a call schedule. Watching rather than adopting because the middle of the axis is unproven and a specimen is not a page of 8pt text. If a single licence is reasonable, the useful test is one Grand Rounds poster and one schedule table in the same cut.

---

### OpenType moves to the Unicode Consortium

**Link:** [Microsoft Learn — "Announcing Transfer of the OpenType® Specification to the Unicode® Consortium"](https://learn.microsoft.com/en-us/typography/opentype/opentype-transfer-to-unicode) · page last updated **10 December 2026** · surfaced on HN **11 December** · future home: [opentype.unicode.org](https://opentype.unicode.org/)
**Type:** Idea

**What it is:** Microsoft, which has maintained the OpenType font format specification since the 1990s, has agreed to transfer stewardship to the Unicode Consortium. OpenType 1.9.1 stays on Microsoft Learn for now; from some point in 2027, current and future versions will be published by Unicode under its licensing and terms.

**What's good about it:** It is the quiet structural change underneath every font anyone licenses. OpenType has accumulated colour formats, variation axes and a large layout-table vocabulary — and it has been a single vendor's specification the whole time, with the documentation living on that vendor's developer site. Moving it to a neutral standards body is the correct home for something that now carries this much of the industry's typography, and it puts the format on Unicode's release cadence and public process rather than a product team's documentation schedule. For anyone specifying variable fonts in a design system, that is the difference between "this is stable because Microsoft hasn't touched it" and "this is stable because there is a published process." Shawn Villaron's framing — "broad collaboration and interoperability across platforms and companies" — is the least interesting sentence in the announcement and also the accurate one.

**Pros:**

- A neutral owner is better for a format that both Adobe and Microsoft, and every browser, must implement identically.
- Unicode's process is public, which matters when you are writing a five-year type specification and need to know who decides.
- Signals that variable and colour font features will keep being developed rather than maintained — relevant to anyone planning a brand system around them.

**Cons:**

- This is governance, not capability. Nothing renders differently tomorrow, and no client will care this month.
- It creates a two-documentation-site period: Microsoft's pages until 2027, Unicode's after, which will leave stale links in every internal type guide, every plugin's help text, and this brief's own archive.
- The announcement is three paragraphs and a quote. There is no cutover date, no migration note for implementers, and no statement about what happens to the existing spec's issue trackers.
- It is the kind of item that gets forwarded with "big news" and then has no consequence for a year.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Because type decisions are long decisions, and this is the item that tells you who will be maintaining the spec when the decision matures. Every client site and every platform build embeds fonts and relies on OpenType features — the platform's tabular figures in schedule tables, small caps in headings, the ligature and kerning behaviour that makes Inter look like Inter. Knowing the format is moving to a neutral body is the kind of thing that should be a line in a type recommendation: it argues for standard OpenType features over vendor-specific workarounds, and against betting a brand system on a feature that only one foundry's tooling supports. Watch rather than adopt because there is no action this week beyond noting it — but note it in the platform's type documentation now, while the Microsoft URL still works.

---

### Motion Skills

**Link:** [github.com/LIghtJUNction/motion-skills](https://github.com/LIghtJUNction/motion-skills) · first commit **7 December 2026**, latest **12 December 2026** · MIT · 10★ · 186 commits, 34 releases in six days
**Type:** Technique

**What it is:** An agent skill that turns a brief into a short film — the agent plans the shots, animates the scene, designs the sound and renders — shipped with a written art-direction reference, a production playbook for sound and compositing, an "originality" checklist, and a deterministic studio. Installs with `npx skills add LIghtJUNction/motion-skills --skill motion-skills --global`.

**What's good about it:** It treats taste as a document rather than a model property, which is the correct instinct and the opposite of every "design taste model" launch. `references/art-direction.md` is a written reference the agent must read before it picks a look; `references/originality.md` gives a comparison procedure — "leave out the names and colors. What are viewers waiting for? What changes their minds? Does sound tell part of the story or just keep time with the cuts?" — which is a directors' meeting compressed into four questions. The prompt structure is the best idea in the repo: "Tell the next story differently" asks you to describe your last film in one sentence, then give the agent room to imagine the audience's experience *before* choosing techniques. And the repo runs its own experiment on itself: the same promo brief given to a coding agent three ways — brief alone, brief plus the directing guides, brief plus the previous film's structure and an instruction to tell it differently — each run twice, with the pitches published. The results are small and honest: with the guides, a diver waits an extra half beat and both pitches use water droplets to dot the *i* in the title. It then admits six written pitches "tell us little" about which approach makes a better film. That is more intellectual honesty than any AI design product launch this month.

**Pros:**

- Motion direction written as reference documents an agent can actually be held to — art direction, character performance, sound and compositing, originality.
- The "describe the last film in one sentence, then ask for a different structure" habit is reusable with a human collaborator, with no tool at all.
- 34 releases and 186 commits in six days means it is being exercised on real films, not parked after a demo; each release is a named film.
- MIT, installable as a skill into an existing agent rather than a new editor to adopt.

**Cons:**

- 10 stars, two contributors, one of them a coding agent. There is no independent evidence the films are good — only that they exist and are named.
- The stack is JavaScript, Python and C++ in one repo, which suggests a collection of renderers held together by the skill rather than one coherent engine. Expect sharp edges.
- "Deterministic film studio" and "AI agent decides the shots" are in tension, and the repo does not resolve it — determinism applies to the render, not the direction.
- The art-direction vocabulary is generic until you supply references. Read cold, it will produce competent motion-graphics and not a point of view.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Motion is the surface where the residency program's creative most often falls to slop — the stock-template After Effects opener, the logo spin, the whoosh. What is missing is not a better renderer; it is a written motion language: what a transition means, how long a beat is, whether sound tells part of the story. Motion Skills is worth reading for its documents rather than its output, because those documents are a template for the thing Shareef should own regardless of tool: a short art-direction reference and an originality checklist that every motion deliverable is judged against. The immediate use is the Chapter Player's transitions and the social cutdowns — write the four-question test into the brief before anyone opens After Effects, and the stock-template opener stops passing. Watch rather than adopt because the output is unproven and the repo is one person plus an agent; adopt the *method* on Monday and the repo only if a test film clears the bar.

---

## Slop Radar

- **Self-judged "design taste" benchmarks.** Juice-1's "92% slop-free" is a judge MagicPath built, over briefs MagicPath picked, with an image-pipeline advantage invisible in the number — and the independent run averaged 6.6/10 with 2.5:1 contrast and fabricated addresses. Any model that grades its own taste is marketing, not measurement.
- **One-shot full-page generation presented as a deliverable.** 1,300–2,400 lines of inline HTML arriving in 167 seconds is a sample, not an art direction. If a page has no grid, no type decision and no second pass, it has been rolled, not designed.
- **The morphing-axis gimmick.** Variable axes are now cheap, so expect a wave of releases that interpolate between two historical references and demo the poles. Judge the middle — the text weights at 9pt — because that is where 95% of the use will sit, and it is usually the weakest instance.
- **"Calm AI object" copycats.** Nothing's Ear (note) will be read as a licence to make AI hardware in brushed aluminium with a single button. The aluminium is the easy part; the restraint in the interface and the consent design are the work.

## Overall Assessment

The week's centre of gravity moved from *generation* to *control*, and it moved in three places at once. A tool that turns one brand colour into named tokens an agent must obey; a film pipeline that uses an image model only for painted material and puts camera, light and timing in code; a design-history argument shipped as a variable axis; and a usage study proving that the default slot, not the palette, decides what an organisation actually looks like. Against that, the loudest claim of the week — a model trained on "design taste" scoring 92% slop-free — fell apart on inspection into a self-judged benchmark with an image-pipeline advantage and a 6.6/10 independent score. That is the shape of the moment: the tools that raise the ceiling are the ones that constrain the model, and the ones that promise taste are the ones to distrust. The single highest-leverage move for Shareef this week is small and unglamorous: take the Urology platform's accent through Color Schemer, produce an even OKLCH ramp with role-named tokens, export it to Figma Variables, and wire the same token file into the agent workflow — so that no interface, chart, or marketing asset generated from here on can invent a colour. Everything else this week is reference material for the same principle: decide first, generate second.
