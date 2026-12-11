# AI Design Intel — December 9, 2026
Sources scanned: X (available — 3 queries returned live posts), Reddit (all six subs blocked at the JSON API; web-search fallback produced threads but none datable inside the window, so Reddit supplied context, not items), HN (newest RSS × 4 queries — nearly all stale), GitHub (API, 5 topic queries, created after 2 Dec), Google News (2 RSS queries), font.io release log and targeted design-press checks (Design Week, Creative Boom, It's Nice That). Candidates considered: 71 after stripping stale and already-judged. Passed the bar: 5.
Already judged in the 1–5 Dec briefs and deliberately not re-run: Play × Midi Health, Art&Graft × Suki OS, Sans AI, DesignTaste, Miles (Automattic), plus the 3–5 Dec Figma agent releases. Vault dedupe independently caught four of them.

## Executive Summary
| Find | Type | Verdict | One-line why |
|---|---|---|---|
| JKR — New York Philharmonic identity | Idea | Adopt it | A wordmark whose gap becomes the layout; the cleanest reusable device of the week |
| Canva Craft — image referencing | Tool | Adopt it | Art-direction-shaped generation: you supply assets and palette, it plans layout and locks the parts you keep |
| ABC Stefan (Dinamo) | Work | Watch it | Five years of real handwriting turned into a type system — with a deliberate "mistake" feature |
| Wield (Public Type) | Work | Watch it | A glyphic sans with serif warmth; the strongest display-face candidate for a two-voice system |
| Canva Cora | Tool | Watch it | Canva openly concedes prompt-only AI converges and re-centers human templates — the lesson outruns the product |

---
### JKR — New York Philharmonic identity (NYP Display and the wordmark gap)
**Link:** [Creative Boom — "New York Philharmonic swaps its tilted monogram for a brand that belongs to the street"](https://www.creativeboom.com/news/new-york-philharmonic-swaps-its-tilted-monogram-for-a-brand-that-belongs-to-the-street/) · published **9 December 2026, 06:45 UTC** · work by [JKR](https://www.jkrglobal.com/), custom type with [Commercial Type](https://commercialtype.com/)
**Type:** Idea

**What it is:** A full identity for the New York Philharmonic, launched as Gustavo Dudamel takes over as music and artistic director, built on a two-line condensed wordmark whose internal gap is designed to be filled.

**What's good about it:** The type is doing the structural work, which is the mark of an agency that trusts craft over decoration. NYP Display is a custom face drawn with Commercial Type, inspired by the lettering on a 1960s Columbia Records box set of Sibelius's seven symphonies conducted by Bernstein — a reference with a reason (the orchestra's own recorded history) rather than a mood board. Its character is described precisely: heightened verticality, high contrast, elastic curves, flat and straight terminals, closed apertures, "tall, tight and punchy," and JKR makes the skyscraper metaphor explicit with a specimen that sets Manhattan landmarks from Freedom Tower down to Citigroup in descending height. A refined serif, Items, grounds the system. Then the device: because "New York Philharmonic" is long, the gap between "New" and "York" becomes the layout — in the launch animation they slide apart to admit a coffee cup, a pedestrian crossing signal and a harp-playing pigeon; on the Dudamel billboard the conductor fills the gap and reaches out to touch the "Y." The illustration programme earns its second look: the Greek diner cup reading "New York Plays Here" with notes rising like steam, a trumpet redrawn as a subway map with A/1/6 bullets for valves, a crossing signal walking across piano keys, sneakers on a wire reading as notes on a stave, "DUDAMEL" written in mustard on a hot dog. Palette is black and white as backbone with hot pink, sunshine yellow, electric blue and teal — warm, Pantone-coded, and pointedly explained as reflecting Dudamel's Venezuelan roots.

**Pros:**
- One custom typeface carries the entire system, and the layout device is derived from the wordmark's own weakness (its length) rather than imposed on it — that is systems thinking, not styling.
- The illustration set is specific to the city and to the orchestra's heritage, so it could not be swapped onto another client — the definition of art direction, and the opposite of stock iconography.
- It proves the thesis: institutional material can feel like it belongs to the street without losing authority. Photography puts musicians in Washington Square Park, not on a stage.

**Cons:**
- An illustration-per-poster system is expensive to sustain. Every new concert, screening and campaign wants a new drawing, and the moment the drawings get cheaper the whole thing collapses into clip art.
- The gap device is charming and also a tic waiting to happen; used on every surface it stops being an idea and becomes a template.
- Heavy condensed caps at small sizes are a legibility risk on merchandise and tickets, and the city-iconography territory is well worn — the identity is one self-aware step from "I ❤ NY" pastiche, which the merch line literally flirts with.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** This is the standard to hold the residency programme's marketing against, and the transferable part is small enough to execute this week. The device — set the wordmark, then open a deliberate gap in it and put a photograph or an illustration inside that gap — is exactly the move Sub-I covers and recruitment social are missing: it makes type structural instead of decorative, and it lets a real photo of a real resident do the emotional work while the typography does the credibility work. The second steal is the reference discipline: NYP Display descends from a specific record sleeve in the institution's own archive. Shareef's equivalent raw material is the programme's own history — old commencement programmes, departmental letterhead, the building's signage — which is far richer than any font marketplace. The third steal is the honesty of the palette: colour with a stated reason, not a gradient with a mood. Adopt the method now; commission nothing until the type decision is made, because in this identity everything else is downstream of the face.

---
### Canva Craft — image referencing (up to 12 references, part-locked edits)
**Link:** [canva.com/newsroom/news/canva-craft-image-references](https://www.canva.com/newsroom/news/canva-craft-image-references/) · announced **4 December 2026** · API: `craft_v1_2k`, `images` field 1–12 on `POST /v1/image-generations` · [developer docs](https://www.canva.dev/docs/apps/rest-apis/reference/generations/)
**Type:** Tool

**What it is:** Canva's in-house image model now accepts up to 12 of your own images per prompt — product shots, portraits, sketches, colour palettes — and plans a full layout around them rather than restyling a single photo.

**What's good about it:** The architecture is the interesting part, and it is described in a way a designer can audit. Craft "plans before it creates": it fixes composition first (what goes where, how big it is, what the text says), then decomposes each reference into named parts — product, logo, text, background — assigns each a position, and tracks a keep/edit/remove decision per part. That is why it can take a bottle from one image and a glass from another, tilt the bottle, and place the pour correctly. It also means asking for a new background redraws only the area you named while kept parts stay tied to their place — the single most useful behaviour for anyone who has watched a model gratuitously redraw a client's product while "improving" the sky. Output opens in Canva and Magic Layers can split it back into editable elements. Craft was trained on Canva's human-made template library, including typography-heavy layouts, and Canva says its designers judged 25,000 image pairs against leading models during evaluation.

**Pros:**
- Reference-driven, part-locked generation is the closest a mass-market tool has come to an art-directed brief: you bring the assets and the palette, it does layout logic, and you keep control of the pieces that must not change.
- The same capability is exposed through the public API with a sane contract — first image is the one being edited, the rest are referenced by position ("the logo in the second image") — so it can be wired into a repeatable pipeline rather than clicked by hand.
- Editable output: Magic Layers plus Canva's design format means the result is a starting layout, not a flat JPEG that has to be rebuilt from zero.

**Cons:**
- Everything is a vendor claim. Cost ratios, eval methodology and "plans like a designer" are Canva's own numbers with no independent test, and 2K output is a hard ceiling that rules out large-format print.
- Composited text is still raster until you split it — any headline in the generated image is baked pixels, which is precisely where AI-assisted design most often embarrasses itself.
- Quality now depends on the inputs you supply, which means rights clearance, a clean packshot, a flat logo and a real palette before you start; used lazily it will produce a disciplined-looking layout built from weak assets. It is also Canva-only and closed, with no local control.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Shareef's marketing problem is not "generate an image," it is "make a poster about these actual people, in these actual colours, with this actual wordmark, and don't mangle any of it." That is a reference problem, and this is the first consumer-priced tool that treats references as structured inputs rather than vibes. For residency social creative and Sub-I welcome materials the workflow writes itself: clean photos of the residents, the programme wordmark as a flat PNG, the palette as swatch blocks, plus one already-approved design as a layout reference — then generate compositions, keep the parts that must survive, and split into layers to set the type properly. The discipline that keeps it from becoming slop is the same one the NYP identity demonstrates: the references come from a real art direction, and the type is always reset by hand. Never let the baked-pixel headline ship.

---
### ABC Stefan — Dinamo digitises five years of Stefan Marx's handwriting
**Link:** [Dinamo — "Digitizing Stefan Marx's Handwriting"](https://abcdinamo.com/newsletter/stefan-font-release) · released **7 December 2026** · [ABCDinamo](https://abcdinamo.com/)
**Type:** Work

**What it is:** A handwriting type system built over five years from Berlin artist Stefan Marx's Pentel-pen hand — three subfamilies (Simple, Bubble, Bubble Tight), four drawn versions of every glyph, and a built-in randomiser so alternates cycle as text is typed.

**What's good about it:** This is the opposite of a font that pretends to be a person. Dinamo did not sample a few letters and interpolate: they analysed and translated an actual artist's handwriting across five years until it worked as a type system, then kept the evidence of the hand in it. Four versions of every glyph plus a randomiser means repeated letters never repeat — the thing that makes most "handwriting" fonts read as fake within one word. Then the two features that reveal a designer's sense of humour and rigour at once: swashes, and a deliberate **mistake feature for crossing out words**, plus hand-drawn emoji. A typeface that ships a built-in way to be wrong is making an argument about perfection, and it is an argument that lands harder in 2026 than any amount of polish.

**Pros:**
- The randomiser plus four alternates per glyph solves the single biggest tell of digital handwriting — mechanical repetition — at the font level, not the layout level.
- It is a documented collaboration with a living artist rather than an aesthetic pastiche, with the artist's hand as the source and the credit.
- The mistake-crossout and hand-drawn emoji extend the system into the way people actually annotate, which is where a brand's voice gets to sound human.

**Cons:**
- Handwriting faces are exhausting at length and unusable for anything that has to be scanned, translated or read at speed — this is a headline/annotation face, not a text face, and using it for a paragraph would be a mistake.
- It is a commercial Dinamo release with real licensing cost, and the German-artist-handwriting register is specific: on a hospital recruitment page it could read as informal to the point of unserious.
- Novelty features age badly. The crossout and emoji are charming now and will be a timestamp in two years, and the type system is inseparable from one artist's hand you do not control.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Watch it, and steal the idea rather than the font. The transferable principle is that a human mark can be systematised without being flattened — four alternates and a randomiser is how you keep a hand-drawn texture from looking like a rubber stamp, and that is directly relevant to the residency programme's voice, which should sound like people who work there rather than like an institution. Where it could genuinely earn a place is a narrow one: annotations, margin notes, a single hand-written line on a Sub-I welcome card, the "we wrote this for you" moment. Where it must not go is the Unified Platform UI or any body copy. The honest caution is that Dinamo is selling an artist's personality, and a programme that borrows it is borrowing someone else's handwriting — which is fine as a texture and dishonest as a voice.

---
### Wield — a glyphic sans that puts serif warmth on a nine-weight family
**Link:** [Public Type — Wield](https://www.publictype.us/fonts/wield) · released **7 December 2026** · designed by **Matthieu Cannavo**, spacing and kerning by **Michael Cina**, drawn over six years as a warmer tribute to Optima
**Type:** Work

**What it is:** A glyphic sans-serif whose strokes pinch through the middle and flare at the ends — right where a serif would begin — shipped as 18 styles (nine Roman, nine true italic), roughly 600 glyphs per weight in Latin Extended, with numbered stylistic sets and variable versions.

**What's good about it:** It answers a question Shareef actually has: what display face can carry institutional authority without looking like every other corporate grotesque? The flared terminal is the oldest trick in the type designer's book — it is how Optima made a sans feel carved rather than drawn — and Cannavo spent six years pushing it into a full family with true italics rather than a one-weight display curiosity. The pinch-and-flare gives text an almost calligraphic tension at large sizes while staying quiet at small ones, which is exactly the range needed for a system that has to work on a billboard and a business card. Michael Cina on spacing and kerning is a serious craft signal: the metrics are being treated as part of the design, not a final pass.

**Pros:**
- A genuine two-register face: flared display cuts for headlines, restrained weights for text, in one family — which is the cheapest way to buy a coherent identity.
- True italics across all nine weights, plus ~600 glyphs and Latin Extended, means it can carry a real bilingual institutional system without falling back to a second family.
- Six years of drawing shows in the details, and the Optima lineage is design-history literacy rather than nostalgia — it is referencing a face that solved the same problem.

**Cons:**
- Flared sans is a crowded, slightly dated territory — the risk is that it reads as 1990s hotel branding rather than contemporary institutional confidence, and it will only be proven in situ.
- Nine weights plus nine italics is more family than a residency programme will ever govern; most teams will ship three and the licensing cost will not amortise.
- No AI story, no Figma integration, no pipeline: this is a typeface, and the work of applying it — scale, tracking, hierarchy — is entirely on the designer.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Watch it as the leading candidate for the "second voice" the programme needs. Right now Inter does everything on the platform and in much of the marketing, which is exactly why the material reads as unspecified: one neutral face with no opinion cannot make a residency feel like a place. Wield is interesting because it has an argument — carved, warm, institutional without being cold — and because it can hold a headline at poster size and a caption at 9pt in the same family. The test is practical and cheap: set three real artefacts in it — a Sub-I cover, a recruitment poster, a Chapter Player title — and look at them next to Inter. If it wins, the licence is the cheapest design upgrade available this quarter. If it reads as dated, the exercise still tells you what the programme's voice is not, which is worth the afternoon.

---
### Canva Cora — one agent for the whole project, and an explicit retreat from prompt-only design
**Link:** [canva.com/newsroom/news/cora-ai-creative-partner](https://www.canva.com/newsroom/news/cora-ai-creative-partner/) · launched **8 December 2026** · [TechCrunch](https://techcrunch.com/2026/12/08/canva-launches-cora-a-new-ai-assistant-after-layoffs-and-slowing-growth/) · [Quartz](https://qz.com/canva-cora-ai-agent-cost-cut-120826)
**Type:** Tool

**What it is:** Canva's rebuilt AI assistant: a single agent that takes on whole projects (presentations, documents, spreadsheets, websites, social, video) inside the editor, replacing a collection of task-specific agents, with everything it makes fully editable.

**What's good about it:** Two things matter more than the feature list. First, the engineering thesis: earlier Canva AI "relied on many individual agents, each responsible for a different task"; Cora is one agent that natively understands the Canva Design Format, the proprietary architecture behind Canva's editing model, so its output lands as editable structure rather than a picture of a design. It combines frontier reasoning models with Canva Research's own Craft and Brush models, drawing on "tens of billions of design and editing actions." Second — and this is the design-director detail almost nobody will write about — Canva has publicly conceded that prompt-only AI design converges. TechCrunch: "To keep AI-prompted designs from all looking alike, Canva is putting templates in more prominent places and keeping the AI assistant off to the side." Canva's own framing: "every design starts with inspiration" — the prompt box now surfaces creator-made templates as you type, you can remix several styles, and creators are paid through the Creator Fund when their template is used. That is a platform admitting the blank prompt box was the wrong interface and routing users back through human art direction. There is real cost engineering too: Canva claims up to 95% lower cost to deliver AI, with three tiers (Standard, Premium, Ultra) so you buy reasoning only when needed.

**Pros:**
- The template-first prompt box is the most consequential design decision in the release: it treats a human-made layout as the starting point and the model as the modifier, which is the correct hierarchy.
- Native understanding of the design format means brand kits, Magic Layers and editing all survive — you can hand the result to someone else and they can work on it.
- Brand Kit can be generated from a website, a PDF or an existing design, and connectors pull context from Slack, Gmail and Zoom so the first draft is already on-brand.

**Cons:**
- Canva's aesthetic is the ceiling. The tool is excellent at competent, and competent is the house style of slop — it will get a resident-recruitment poster to "fine" and stop there.
- Template-forward means template-adjacent. The same mechanism that prevents divergence also prevents distinction; the best-looking output will be the output that looks most like the template it started from.
- Connectors that read Slack, Gmail and Zoom are a non-starter anywhere near patient or personnel data, and the cost and quality claims (16× cheaper than frontier systems, per Canva) are unverified vendor numbers.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Watch, not adopt — but read it as a signal rather than a product review. Canva has 250 million users and just told the market that generating from a bare prompt produces sameness, then rebuilt its interface around human templates. That is the strongest confirmation yet of the thesis this brief runs on: the differentiator was never the model, it was the reference. For Shareef the practical read is narrow. Cora will not touch the Unified Platform UI, and its Slack/Gmail/Zoom connectors should stay switched off in anything clinical. But the pattern transfers directly to the residency programme's high-volume, low-stakes surfaces — the "we need six social posts by Friday" work — where the right move is not "write me a post" but "start from this approved layout, keep the grid, swap the content." Steal the hierarchy: human template first, agent second, off to the side.

---

## Slop Radar
- **The blurred-orb hero.** Dark page, two or three oversized radial-gradient circles at 80px blur, coral or teal accent, floating cards. Miles' own launch site is built from exactly this CSS — when the tool that sells taste ships the house style of two years ago, taste is still the bottleneck.
- **Borrowed attitude without the argument.** Protest graphics, street iconography and hand-drawn lettering are all in play this week (Play, JKR, ABC Stefan, Wield), and every one of them works because the attitude is attached to a premise. Expect the look to spread without the premise — loud condensed type, sticker sets, fake handwriting — which is just a new costume for the same empty centre.
- **"Agentic" as a feature instead of an artifact.** Cora "takes on entire projects," Miles "designs your site" — and the proof offered is almost always a picture of a website rather than the website. If it cannot be opened, edited and shipped, it is a demo.
- **The blank prompt box, walked back in public.** The whole category shipped a text field and called it a design tool, then spent this year quietly re-centring templates and references. Treat any tool whose primary interface is still a bare prompt with suspicion.

## Overall Assessment
This week the industry admitted, in product, that the prompt was never the interface. Canva rebuilt its prompt box so a human-made template is the first thing you touch and moved the agent to the side; the best identity of the week put a single custom typeface in charge of an entire institution and turned the wordmark's awkward length into its layout device. Neither of those is something a model can be prompted into, which is the actual lesson: craft is now the differentiator precisely because it is the part that cannot be generated from an adjective. The single highest-leverage move for Shareef this week costs almost nothing and outlasts every tool in this brief: make the type decision, then build one reusable device. Pick a second voice with an argument — Wield is the candidate worth testing — set the programme wordmark in it, and open a deliberate gap in that wordmark for photography. Applied to Sub-I covers and recruitment social, that one device would move the programme's material further from template aesthetics than any subscription here, and unlike a subscription it will still be true next year.
