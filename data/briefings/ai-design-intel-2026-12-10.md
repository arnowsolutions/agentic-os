# AI Design Intel — December 10, 2026

Sources scanned: X (**unavailable today** — three `site:x.com` phrasings returned ~30 hits, but every status ID was decoded against the snowflake epoch rather than trusted in search order: the results ran 3 Feb, 18 Mar, 24 Mar, 4 Jun, 6 Jun, 9 Jun, 11 Jun, 24 Jun, 22 Jul, 29 Jul, 7 Aug, 22 Oct, 30 Oct. Not one was inside the 3–10 Dec window, so X contributes nothing and the find below from WIRED's X account is cited to the article, not the post). Reddit (**all six subs blocked** — `graphic_design`, `web_design`, `UI_Design`, `midjourney`, `StableDiffusion`, `FigmaDesign` each returned an HTML challenge body rather than JSON to one polite request with a browser UA, the expected datacenter-IP behaviour. The `web_search` fallback returned substantive threads — the r/GeminiAI "Nano Banana 3 is atrocious" revolt, an r/UI_Design rule change mandating `[AI]` in titles, a "vibecorpsing" thread — but none carried a verifiable publish date, so Reddit supplies reaction and vocabulary, not items). HN (**`hnrss.org/newest` returned 502 Bad Gateway on all three queries** — `AI design`, `generative design`, `typography` — so Algolia `search_by_date` was used with a hard `created_at_i > 2026-12-03` filter across eight queries; ~96 in-window stories read, craft yield thin but real). GitHub (**REST `created:>2026-12-03` across `ai design`, `generative-art`, `design-tools`, `typography`, `figma`, `image-generation`; ~44 repos read. The `design-tools` and `ai design` queries remain half counterfeit-software uploads — "Figma Professional Free", "Adobe After Effects Bypass", "ExpressVPN Prime Free" — and were discarded on sight**). Google News (**six RSS queries: `AI design tool`, `Nano Banana 3`, `new typeface released`, `rebrand identity agency`, `AI art direction designer`, `brand identity design agency`**). Direct design-press feeds (**Creative Boom news index, Design Week RSS, It's Nice That, design.google, TechRadar, Ars Technica, WIRED**). Aggregator note: `/workspace/last30days-pro/last30days.py` **does not exist on this box** (`ls` returns "No such file or directory"), so the one-shot HN+GitHub+News pass was replaced by the targeted scans above.

Already judged and deliberately not re-run: Canva Craft, Canva Cora, JKR × New York Philharmonic, ABC Stefan, Wield (all 9 Dec); Art Direction Daily, Figma drift, Systomic, Creative Boom's 50 fonts and 2027 predictions, Atlassian AI Interaction Guidelines, Creative Bloq football typography, `3bdulrahmanOthman/design-director` (all 8 Dec); Art&Graft × Suki OS, Play × Midi Health, Pantone Aqua Splash, Miles by Automattic, Magpie, Impeccable, Taste Skill, Nutlope/hallmark, Anthropic `frontend-design` (earlier). Adobe MAX 2026 is excluded on date despite an It's Nice That piece dated 8 Dec: the article is sponsored content about a **11 November** launch, twelve days stale and a vendor placement.

Candidates considered: 72 after stripping stale, sponsored and already-judged. Passed the bar: 8.

**Previously covered / dedupe notes.** Two items tripped the vault on filing, and the vault is shared with the other daily brief, so my two-file dedupe could not see them. **Nano Banana 3** was filed **9 December** as *Watch*; it is re-judged below as **Adopt**, not re-reported — what changed the verdict is the 8 Dec WIRED interview with the interface lead and the published model-card limits, not a new release. **Weekend Type's Central Avenue Next** was filed **5 December** and has been **dropped from this brief** on dedupe; it is a good face and this run found nothing new about it.

## Executive Summary

| Find | Type | Verdict | One-line why |
|---|---|---|---|
| Nano Banana 3 (Google DeepMind) | Tool | ✅ Adopt it | Layers, transparency, hex-exact recolouring and SVG text make it an execution tool, not a slot machine |
| Google Design — "Google in the AI Era" | Idea | ✅ Adopt it | The colour method alone is worth the read: draw the ramp by eye, codify to tokens only after it feels right |
| Design Week — Are trend forecasts making brands less distinctive? | Idea | ✅ Adopt it | Names the convergence problem precisely: everybody is reading the same synthesised cultural brief |
| Manual × The Social Hub | Work | 👀 Watch it | One 12-sided device doing three jobs — frame, cut-out, hole punch — with a bespoke face cut to match |
| Wedge × Ojalá | Work | 👀 Watch it | A third-generation sign painter painted the product names; the fixed claims are set in type |
| Slop Sans (Mixfont) | Tool | 👀 Watch it | A deliberately ugly variable font that turns "the AI look" into a specimen you can point at |
| text-to-collage | Tool | 👀 Watch it | Collage from real museum material with 13 composition rules and no image model — anti-slop by construction |
| moodboard-first | Tool | ❌ Skip it | Right thesis, sixth entrant, four stars, one commit — we already run a stronger version of this |

---

### Nano Banana 3 — layers, transparency, hex-exact colour and live SVG text
**Link:** [blog.google — "Nano Banana 3 brings precise creative control to your images"](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) · announced **8 December 2026** · [Ars Technica](https://arstechnica.com/ai/2026/12/google-unveils-nano-banana-3-image-model-supporting-transparency-and-layers/) · [WIRED interview with the interface lead](https://www.wired.com/story/google-wants-ai-art-to-grow-up-and-hired-an-ex-apple-designer-to-lead-the-effort/) · [model card](https://deepmind.google/models/model-cards/nano-banana-3/)
**Type:** Tool

**Previously covered:** filed **9 December 2026** as *Watch*. This is a verdict revision, not a re-report — the new material is the 8 Dec WIRED interview with the interface lead and the published model-card limits, not a new model release.

**What it is:** Google DeepMind's new image model, shipped simultaneously into the Gemini app, AI Studio, the API, Google Flow, Adobe and Figma. It isolates objects from a tap, doodle or prompt; splits a flat image into background, object and text layers with the hidden areas reconstructed; recolours to a hex code; restyles type by naming a font; exports transparent PNGs and, via API, SVG files whose text stays live and editable.

**What's good about it:** The important thing is what it stopped doing. Splitting a flat image into three to six full-canvas layers — each with the pixels behind its neighbours hallucinated in — is the single mechanical reason clients can bring AI output to a designer and be told no: it had no layers. That excuse is now gone, and the API contract is honest about the shape of the output rather than pretending it is vector. Hex control and font-by-name restyling convert two of the three variables that make AI imagery off-brand (wrong colour, wrong type) into explicit inputs rather than hopeful adjectives. SVG output via the API and Flow is the bigger tell of intent: "rewrite, restyle, or translate text without another model call" means a headline can be corrected in the file, not regenerated at 2K and hoped over. And the interface work is the part designers should read — WIRED's interview with Johnnie Manzari, sixteen years at Apple leading the iPhone camera app, describes an explicit retreat from the prompt box toward a gallery of creator-attributed styles (Don Toliver, Shawna X, Katharine T. Jacobs) and saved custom styles you @-mention like a token. His line — "The best camera is the one you have with you… it was a little insulting, because it was almost like saying the quality's bad but the convenience is so good that it's OK" — is the most useful sentence any product person has said about generative imagery this month.

**Pros:**
- Transparent-background PNG export plus object isolation is an immediately usable production capability for anyone building posters, welcome packets or social assets: pull a subject out, drop it on your own ground, keep the original.
- The editing mode preserves pixels outside the marked area, which is the whole ballgame — you can change a product's material or a headline without losing the layout you already approved.
- It landed inside Figma and Adobe on day one, so it enters the existing pipeline rather than demanding a new one; and consumer API pricing was held flat.

**Cons:**
- The core generator got *worse* by the judgement of the people who use it. r/GeminiAI's day-two thread is a revolt — "Nano Banana 3 completely warps the subject's face every time into a default style of some sort", "so far it seems worse at photographs" — and TechRadar's head-to-head with ChatGPT Images was run precisely because the backlash was so loud. Google's own model card concedes blurry small text at 1K, partial instruction following, spatial confusion, and occasional timeouts.
- "Editable" is doing heavy lifting. The layers are raster PNGs, three to six of them, all full-canvas; Google's own image-generation guide warns that a layer split can change background pixels across the whole frame and recommends keeping the original and blending selectively. That is not a layered file, it is a good cut-out.
- The benchmark wins are self-reported and partial: Google beat GPT-Image-2.5 Sunburst on six of eight generation categories and all six editing ones, but Sunburst still wins colour and font control, and some confidence intervals overlap.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Adopt it as an execution tool and never as an art director. The capability that matters for Shareef's surfaces is the boring middle of the workflow — take an approved composition, pull the resident out of the background cleanly, recolour the accent to the exact hex the platform uses, swap a headline and keep the layout. That is the work that currently gets thrown away and rebuilt, and it is now a two-minute operation inside Figma. Where it earns a place in the next fortnight: unified platform marketing imagery that must sit on the dark ground with one accent and Inter — extract the subject, comp it, set the type by hand, never ship the generated headline; Sub-I welcome materials where a real photograph of a real fellow beats a stock interior; and residency social, where a photo of a resident can be cut out and placed against a flat colour field instead of being buried in a stock layout. The discipline that keeps this from becoming slop is the one Google's own interface now encodes: start from a template or a saved style that *you* authored, work at the object level, and treat every generation as a layer stack to be assembled rather than a picture to be accepted. Because core generation quality is contested right now, do not commission a new photographic look from it this week — use it to finish work you already art-directed.

---

### Google Design — "Google in the AI Era": the identity rebuilt, and the colour method that matters
**Link:** [design.google/library/google-ai-era-visual-identity](https://design.google/library/google-ai-era-visual-identity) · published **early December 2026**, surfaced on HN **9 December** · quoted: Ruxandra Duru (colour specialist), Tobias Kunisch (typography lead), Ryan Kiley (creative director, Material), Megan Lynch and Xi He (icon design)
**Type:** Idea (a brand-system case study)

**What it is:** Google's own account of its most comprehensive identity overhaul in a decade — a unifying metaphor ("energy"), a re-derived colour palette, a re-architected icon system that gives individual tools a single dominant hue, and a wordmark refined by hand on top of Google Sans Flex.

**What's good about it:** One paragraph in this piece is worth more than most design-tool launches this year. Conventional colour systems are built mathematically — interpolate base hex along a linear curve to get tints and shades — and the result "fell flat on the screen — leaving lighter tints chalky and rendering gradients lifeless." So the team reversed the process: designers paired each core brand colour with a **hand-picked high-luminance counterpart**, then *hue-shifted* as luminance rose (reds curving into warm pinks, blues bending toward electric cyan), and only once the palette felt right did they codify the relationships into design tokens. Duru's quote is the thesis of the whole brief: "You have to start by drawing what feels right. If you look at our energy colors, the raw numbers look a bit messier, but the visuals turned out beautifully." That is the exact inversion of machine-default reasoning — computed first, judged later — and it generalises to every palette Shareef will ever be handed by a model. Two more transferable decisions: the icon system reserves the full four-colour spectrum for foundational platforms and gives each individual tool one dominant hue, which tested **20 percent faster** for identifying Workspace apps; and the shapes were drawn so they survive with colour removed entirely, because dynamic theming can strip a palette to monochrome. Then the wordmark, untouched for over a decade, refined through "painstaking, hand-drawn adjustments across key glyphs — rebalancing the terminals, loops, and bowls of the G and o." Every layer of this is the same argument: the system is the art direction, and the craft is in the exceptions to the formula.

**Pros:**
- A concrete, repeatable colour method with a stated rationale and a research result attached — hand-pick the ramp, allow hue drift with luminance, tokenise last. Nothing else this week gives you an actual technique for choosing colour.
- The icon logic answers a problem every product team has: a four-colour system applied to thirty icons produces mush. Restricting spectrum to platform-level marks and letting tools own one hue is a rule you can adopt in an afternoon.
- The type argument is unusually disciplined for a corporate identity piece — one variable family (Google Sans Flex) carrying product type and the wordmark, with the wordmark adjusted by hand rather than left on the default cut.

**Cons:**
- It is Google explaining Google, at Google scale. Nine named designers, a decade-long programme, and no cost, timeline, failure or rejected route anywhere in the piece. There is nothing here about what it is like to do this with two people and three weeks.
- The "energy" metaphor — translucent layers, luminous gradients, a calm pulse — is precisely the visual language that has become the house style of AI products, including the blurred-orb heroes this brief has flagged for weeks. Google formalising it will make that register *more* default, not less.
- All the success metrics are internal and unfalsifiable from outside: 20 percent faster app identification, hue-shifted blues "more visually appealing" in Gmail evaluations, no methodology or sample size printed.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Adopt the method, ignore the aesthetic. The Unified Platform is a premium dark UI with a single accent — the exact situation where a computed ramp is most visible and most damaging, because one accent means every tint and shade of it is a statement. Take the Google procedure literally this week: pick the accent, then *draw* the light end by eye rather than deriving it, allowing the hue to drift toward cyan or magenta as it brightens, and only then write the tokens down. The second steal is the icon rule. The platform's SVG icon set should not be uniformly tinted; give the one or two icons that carry state a dominant hue and leave the rest in the neutral, so colour means something. The third is the wordmark discipline: if a type decision is being made — and yesterday's brief argued it should be — the mark has to be adjusted by hand at the terminals and bowls, not set in the chosen face and shipped. What to leave behind is the luminous-gradient register itself. Shareef's surfaces are better served by a flat field and one accent than by a glow, and Google normalising the glow is a reason to be more suspicious of it, not less.

---

### Design Week — "Are trend forecasts making brands less distinctive?"
**Link:** [designweek.co.uk/are-trend-forecasts-making-brands-less-distinctive](https://www.designweek.co.uk/are-trend-forecasts-making-brands-less-distinctive/) · published **10 December 2026** · by **Howard Wright**, executive creative and strategy director for UK, EU and Canada at **Marks**, part of the Propelis Group
**Type:** Idea

**What it is:** An agency strategy director's argument, published the week Pantone named Aqua Splash its 2027 Colour of the Year, that putting a trend into a brief is how brands lose the distinctiveness the brief was asking for — and that AI has made the problem structural by handing everyone the same cultural read.

**What's good about it:** The convergence mechanism is described better here than in any AI-design piece this year, and it is not the model. "Ask Copilot what's happening culturally, and it'll tell you, but that's only the first building block. If we're all taking the same visual cues from the same information, of course it's going to become harder to differentiate between brands." That is the slop thesis with the blame placed correctly — upstream of the pixels, in the research layer, where a synthesised cultural summary becomes a shared starting point. The wellness example is a proper diagnosis: muted earth tones, lowercase sans and white space have converged so far that "if you covered the brand names, you might struggle to tell whether you were looking at a supplement, a mattress or oat milk." And the demonstration is genuinely good design thinking — three images of the *same bowl of food*, each shot to a different trend (messy foodie "perfect imperfection", eco wellness, hyper-real), reading as three different brands, which turns an abstract argument into a comparison you can look at. The operating rule is the keeper: "You fit the trend to the brand, not the brand to the trend," and the test that follows from it — why would you judge creative work on how closely it reflects what is happening everywhere else?

**Pros:**
- It identifies the correct failure point: not the tool, not the prompt, but the shared brief. That reframes the whole anti-slop problem as a research-discipline problem, which is solvable.
- The three-bowl demonstration is a reusable review device — show one asset art-directed three ways and force a decision about which one the brand can actually own.
- It draws the line cleanly between relevance and novelty, with a concrete cost attached: a trend can have a shorter lifespan than the identity it gets baked into, so you are borrowing someone else's expiry date.

**Cons:**
- It is an agency argument from an agency that sells trend reports, and the piece concedes as much in a parenthesis ("We produce trend reports ourselves"). The critique of trend-chasing is not disinterested.
- No AI-generated work is shown. The Copilot line is an aside in a piece about Pantone, and the mechanism — same input, same output — is asserted rather than tested against examples of AI-assisted identities that did or did not converge.
- The advice stops at taste. "Be more questioning" is right and unactionable without a process: nothing here tells you what to write in the brief instead, or how to evidence that the direction is the brand's own.

**Should we...**

- ✅ **Adopt it** — use it now; it raises our design ceiling

**Why:** Adopt it as a brief-writing rule, because it is the missing half of the workflow this brief has been building for two weeks. The pattern so far has been: pick the type, build one device, specify the palette, run the guardrails — all of which still leaves the question of *where the direction came from*. Wright's answer is the one that matters for a residency programme, which has an unusually rich proprietary source most agencies would kill for: the department's own archive. Old commencement programmes, fellowship brochures, the building's signage, the actual letterforms on the hospital's 1950s wayfinding — that is a trend report with a sample size of one, and no model can synthesise it because it is not on the open web in usable form. The immediate application is to the next piece of recruitment or Sub-I creative: before any generation, write one line naming the specific source the direction comes from, and refuse any direction whose answer is "what's current". The secondary application is defensive and worth having ready: when someone asks why the material does not look like the other programmes' material, the answer is that it is not supposed to, and here is the source that says so. The piece's honest limit is that it diagnoses better than it prescribes — so take the diagnosis and supply the process yourself.

---

### Manual × The Social Hub — one 12-sided device, three jobs, and a typeface cut to match
**Link:** [Creative Boom — "Manual rebrands The Social Hub, and it's about time"](https://www.creativeboom.com/news/manuals-rebrand-for-the-social-hub-makes-time-the-main-ingredient/) · published **10 December 2026** · by Tom May · studio: [Manual](https://www.manual.nl/), Amsterdam · type with [Blast Foundry](https://blastfoundry.com/) · photography: Ana Cuba
**Type:** Work

**What it is:** A full identity for a hybrid hospitality brand — 21 hotels, eight European countries, hotel rooms plus coworking plus gyms plus gigs — built on a single scalloped twelve-sided shape derived from a clockface, a bespoke face called Hour Font, and a palette of eight saturated colours.

**What's good about it:** The device is doing the work, and it is doing it in three registers, which is the test most identity systems fail. The twelve-sided shape reads simultaneously as twelve hours and twelve months, and then behaves as a frame (posters), a cut-out (a clockface hole punched through the membership brochure beside a party photograph and the headline "Arms wide open") and a badge (embroidered on fabric). One shape, three jobs, no second idea required. The motion work is where it becomes a system rather than a logo: angled wipes sweep around the mark like a ticking second hand, either revealing photography or slicing the screen into blocks of colour — the animation is generated by the same geometry, so it cannot drift. Then the type: Hour Font, cut with Blast Foundry, has angled cuts that echo the spacing of a clockface, with an expressive character set and a considered numeral system that extends into wayfinding. And the photography brief is the detail that separates art direction from styling — Manual explicitly avoided the polished, empty interiors hotel brands default to and shot local couples, friends and travellers with Ana Cuba in Barcelona. Joe Burrin, creative director at Manual Amsterdam, states the strategic move plainly: get the message off "beautifully designed space" and onto what happens inside it. The studio also shipped a full template and image library so market teams can run the system themselves — which is the unglamorous part that decides whether an identity survives year two.

**Pros:**
- The device passes the swap test: you could not lift this shape onto another brand, because it is derived from what that brand sells (time, in every sense) rather than from a mood.
- Motion derived from the same geometry as the static mark is the cheapest way to make a system feel expensive — no bespoke animation library, just the second hand.
- The palette is intentional rather than tasteful: cobalt, pillar-box red, orange, soft pink, lime, burgundy, navy, forest green gives enough combinations for a members' club without collapsing into neutrals.

**Cons:**
- It is the same lesson as yesterday's JKR identity, one register down: a single wordmark-derived device carrying a whole system. Good confirmation, thin new information — which is why it is a watch rather than an adopt.
- Eight colours plus a bespoke face plus a photographed library plus templates is a budget that a residency programme cannot match, and the honest transferable part is one shape and one type decision, not the scope.
- Manual's own framing concedes the original problem: the brand had been "a beautifully designed space" and needed to become about people. The identity is fixing a positioning failure with graphic design, and the graphics will not fix it if the positioning slips back.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Watch it, and run one test on it. The test is the **three-jobs rule**: take any device the programme is considering — a monogram, a shape, a rule, a bracket — and check whether it can serve as a frame, a cut-out and a badge without redrawing. If it can only sit in a corner as a logo, it is not a device yet. That single criterion would have saved most of the identity work this brief has reviewed in a month. The second transferable idea is smaller and more useful than it looks: the bespoke numeral system was cut for *wayfinding*, and wayfinding is exactly where a hospital programme's identity gets tested by people who are lost and stressed at 6am. The Social Hub's real achievement is that a hotel brand's system survives being put on a gym door, a "do not disturb" sign and a piece of tableware. A residency programme's equivalent surfaces are a call-room door, a lanyard, a badge, a lift lobby sign and a printed schedule — and if the current system cannot hold those, the marketing work is decorating a broken foundation. Do not commission anything. Steal the criterion and the surface list this week; the aesthetics are Manual's and they should stay that way.

---

### Wedge × Ojalá — a third-generation sign painter paints the product names, type sets the claims
**Link:** [It's Nice That — "The illustration and type on Wedge's Ojala packaging was hand drawn by a third generation Mexican signpainter"](https://www.itsnicethat.com/articles/wedge-ojala-branding-project-101226) · published **10 December 2026** · by Ellis Tree · studio: [Wedge](https://www.wedge.work/), Montreal · artist: **Giovanni Bautista**, third-generation Mexican sign painter · claims set in Sign Painter and House Movement (House Foundry)
**Type:** Work

**What it is:** A brand identity and packaging system for Ojalá, a frozen Mexican food label, built on *rótulos mexicanos* — the hand-painted shop and stall signs of Mexican street culture — where every product name was reinterpreted by hand by a working sign painter rather than set from a typeface.

**What's good about it:** The division of labour is the lesson. Wedge did not commission a "handmade" font and did not fake brush marks: once the rótulos direction was chosen, Sarah Di Domenico says "the reflex was immediate: It has to be someone who does this, for real." So they found Giovanni Bautista and had him repaint all the product names by hand, while the fixed claims — the text that repeats across every SKU and has to be legally and commercially exact — are *set* in two "seemingly similar but disparate" script faces. That is the real answer to keeping a hand-made system usable at scale: split the variable content, which can be a painting, from the invariant content, which must be type. Everything else follows from the collaboration mechanics, described with unusual honesty — direction and feedback translated into Spanish, Giovanni painting, scanning and sharing versions, the design team building digital tests on packaging and sending notes on composition and detail until the letterforms landed. The result carries the evidence: irregular spacing, drop shadows, brush marks at the terminals. That evidence is exactly what a generated "hand-lettered" look cannot hold, because generation produces plausible irregularity, not one specific hand's decision at one specific terminal. And the positioning line is the sharpest sentence about design published this week: "the goal wasn't centred on bringing something new. The focus was more on bringing soul."

**Pros:**
- A production model for the human element rather than a philosophy: commission the practitioner, scan, comp digitally, iterate in their language — repeatable, and it produces assets the brand owns outright.
- Splitting hand-painted variable content from typeset invariant content is a portable system rule for any brand with names, titles and dates on one side and disclaimers, addresses and legal lines on the other.
- The reference is specific and owned — rótulos mexicanos, not "Mexican vibes" — which is why this packaging could not be lifted onto another brand without the theft being obvious.

**Cons:**
- It is slow and expensive by construction: a painter in the loop, feedback in two languages, scanned versions comped onto mock packaging. No timeline or cost is printed, and the honest inference is campaign budget, not a system you can hand to a regional team.
- Two similar-but-different script faces plus hand-painted, individually varying product names is a deliberately inconsistent system; extending it means repainting rather than adjusting a token, and a range rebrand would be a re-commission.
- Loud colour, fat fonts and folk-art abundance work here because the claim is culturally earned and the practitioner is of that tradition. Borrowed by an institution without the claim, it is costume — the fastest route to the exact pastiche the piece is celebrating.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Watch it, and take the split. The transferable rule for Shareef's surfaces is not "hire a sign painter", it is *decide which layer of the system a human makes and which layer is set — then never let the two swap places.* A residency programme has this structure exactly: names, cohort years, fellows' own handwriting, a line of welcome, a hundred small human marks that could be commissioned from the people who actually work there, against an invariant layer of department name, dates, descriptors and legal text that must be set in type and must never vary. The cheap concrete application is Sub-I welcome materials: have a real fellow or programme director hand-write the names or one line, scan it, and set everything else in the chosen face — the result carries evidence of a hand, which is the one thing a generated "personal touch" cannot fake, and it costs an afternoon. Where it must not go is the Unified Platform UI, the Chapter Player chrome, or anything that has to scale without a human in the loop. The caution is the register: Wedge earns the loudness because the brand is built on a specific tradition and hired a practitioner out of it. An institution borrowing the look without the claim is doing precisely what this brief exists to stop.

---

### Slop Sans — the AI aesthetic, shipped as a font you can point at
**Link:** [mixfont.com/experiments/slop-sans](https://www.mixfont.com/experiments/slop-sans) · released **8–10 December 2026** (asset timestamps 7–8 Dec, surfaced on HN 10 Dec) · by **Mixfont** · SIL Open Font License · variable, 322 encoded characters, six named styles
**Type:** Tool (a specimen, not a production face)

**What it is:** A deliberately ugly variable font that reproduces the typography AI image models default to — "AI's favorite font, now available to humans" — shipped as a real, properly built, open-source typeface with weights, an italic axis, 320+ Latin glyphs and correct hinting, so the look can be used on purpose instead of arriving by accident.

**What's good about it:** It is the first artifact this brief has seen that *encodes* the slop aesthetic rather than describing it, and the encoding is precise. "It's ugly, disproportional, dirty, and honestly looks like garbage" is the pitch, and the specimen strings name the voice behind the letterforms: "Today's fast-paced world leaves little room for guesswork. It depends on your goals. Here's a concrete example." / "I'm a large language model. That's a great question! I don't have personal experiences." / "I can absolutely help with that. I appreciate the clarification. I hope this helps." That pairing — a typeface and its native copy — is a diagnostic instrument. And the craft is not a joke: it is a variable font with a 200–700 weight range and a 0–100 percent italic axis, every letter manually drawn and reviewed, licensed SIL so it can be embedded anywhere. The marketing is better than most real launches: posters reading "AI Art Is a Gift for Thinkers", "Your Flyer Looks Like Garbage" and "Why Is AI Obsessed With This Font?", badged "CERTIFIED S-TIER SLOPS".

**Pros:**
- It converts an argument into a specimen: you can hold two lines of type side by side and show a stakeholder exactly which letterforms read as machine-default, in five seconds, without a slide.
- The "robotic / completely legal / AAAAA" weight-axis joke is also a real demonstration of how a variable font works, which makes it usable in a teaching or onboarding context.
- Open licence, real glyph coverage, correct metrics — it is a competent piece of type engineering wearing a joke as a coat, which is why the joke lands.

**Cons:**
- It is a parody. Anywhere near a deliverable it is a disaster: a viewer who does not get the joke sees exactly the thing the programme is trying to escape, and the reference will not survive being screenshotted out of context.
- The aesthetic it mocks is a moving target — the specific "disproportional, dirty" look is the 2025–26 model default, and a specimen of it will read as a period piece within a year.
- No documentation of which models actually produce this look, no comparison set, no analysis of the letterform features; the diagnosis is asserted through styling rather than demonstrated.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Watch it as a calibration tool, never as a face. The useful application is internal and immediate: when the team reviews a piece of generated creative and someone says it "looks AI", the conversation currently stalls on taste. Slop Sans gives the argument a physical referent — set the headline in it and the room instantly sees what the objection means, and more importantly sees *which* features are doing it (the uneven baseline, the over-tight spacing, the faux-handmade wobble). That is how a guardrail gets written: not "no AI look", but "no wobbling baseline, no pseudo-hand lettering at display size, no headline that changes weight mid-word". The second use is defensive in client conversation — a two-line specimen is the fastest way to explain why the programme's material is set in a real face with a real reason. What it must never do is appear in a mock-up, a deck, or anything a resident or applicant could see, because the joke requires the caption and the caption will always be missing. Treat it as a swatch book for a colour nobody should wear.

---

### text-to-collage — collage covers from real museum material, with the rules written down
**Link:** [github.com/ChefZihengChen/text-to-collage](https://github.com/ChefZihengChen/text-to-collage) · created **7 December 2026**, last push **9 December 2026** · MIT · 27★ (checked via API this run) · one author plus agent commits
**Type:** Tool (an agent skill)

**What it is:** A Claude Code / coding-agent skill that turns a piece of writing into an abstract collage cover assembled from museum and open-collection originals — thirteen named compositions, no image model, no API key.

**What's good about it:** The design decisions are the interesting part, and they are all refusals. It does not generate imagery; it searches open collections and composes real material, which means every asset has a provenance and a rights statement — each picture's sources are listed in a `CREDITS.md`, and the tool keeps the source material's own licence separate from its MIT code. Its compositional rules are written as prohibitions learned from failure: an early composition ("k11", pair side by side) was removed because "it came out like notes stuck on a whiteboard, not a collage"; "a real picture is not pasted on a real picture"; "no wallpaper-like landscape photos". Those are art-direction notes, not engineering notes. And it ships a **"when not to use it"** table that most design tools would kill for: a title in the picture → layout tool; a specific person, product or screen → a photograph; a series that all look alike → a template, because "every picture it makes is different"; a picture in a few seconds → an image model; a layered source file you can edit → a design tool, because it delivers image files. Declaring what your tool is bad at is the strongest quality signal in this entire brief.

**Pros:**
- Real, licensed, attributable material with per-image credits — the exact opposite of an unverifiable diffusion output, and directly usable in anything that might be printed or published.
- Thirteen named compositions is a constrained system, not a slot machine: you choose a structure and the content fills it, which is how editorial art direction actually works.
- The explicit scope statement ("when not to use it") makes it safe to hand to a colleague without a training session.

**Cons:**
- 27 stars, one author, version 0.1.0, no case studies, and the gallery is a demo GIF — the quality of the thirteen compositions is asserted, not evidenced across a body of real work.
- It outputs flat image files, not layered sources, so anything it produces has to be rebuilt if the type or crop needs to change — a real limitation for a workflow that cares about editable files.
- Collage is a strong idiom with a narrow register: excellent for editorial, essay and newsletter covers, wrong for a clinical interface, a recruitment poster with a portrait, or anything that needs to look institutional rather than cultural.

**Should we...**

- 👀 **Watch it** — promising, not proven yet

**Why:** Watch it, and steal the two ideas that transfer regardless of the tool. The first is the **provenance rule**: any image that reaches a residency programme's material should be traceable to a source with a rights statement, and a workflow that composes real museum material is structurally safer than one that synthesises a plausible patient or a plausible city. The second is the **negative spec** — "when not to use it" written down in the tool itself. That is the single most transferable habit in this brief: every design system Shareef builds should carry a table of the jobs it is wrong for, because the failure mode of a good system is being applied everywhere. Where the tool itself could earn a place is narrow and real: editorial and long-form covers — a Grand Rounds announcement, a newsletter header, a printed programme's section dividers — where a collage of genuine archival material would read as considered rather than generated, and where the programme's own archive (see the Design Week item above) is the obvious source. Watch for a gallery of real outputs before using it on anything that ships.

---

### moodboard-first — write the art direction into one file and follow it
**Link:** [github.com/adeline-ai/moodboard-first](https://github.com/adeline-ai/moodboard-first) · created **7 December 2026** · MIT · **4★**, one commit, one author ([@AdelineAstraOS](https://x.com/AdelineAstraOS))
**Type:** Tool (a Claude skill)

**What it is:** A skill for designers new to AI: you supply a brief and five to ten inspiration images, it names the direction it sees, writes it into a single `DESIGN.md`, and follows that file for every subsequent design. It ships a reference file, `ai-look.md`, "what makes a design look AI, and what to do instead."

**What's good about it:** The mechanism is correct, and its honesty is unusual. The README says outright that it "won't replace your taste, and it won't make a great layout by itself" and that its job is to prevent "made-up content, designs that don't match each other, and the generic AI look" — which is a precise and modest claim, and the right one. Writing the direction into one file and re-attaching it to every conversation is the single most effective anti-drift technique available, and it is the same conclusion Figma's design-system drift piece reached from the code side. Requiring a moodboard of five to ten images that "go together" also forces the user to have an art direction before asking for one, which is the whole battle.

**Pros:**
- The `DESIGN.md` artifact is the right shape: portable, human-readable, diffable, and attachable to any agent — not a proprietary project file.
- `ai-look.md` as a named reference file makes the anti-slop instruction explicit and auditable rather than buried in a prompt.

**Cons:**
- Four stars, one commit, one day old, no gallery, no example `DESIGN.md` published in the README, no evidence it produces different work. This is the sixth entrant in a category that already has far more eyes on it.
- It duplicates capability already in the stack: we adopted Art Direction Daily's purpose/visual system/palette/type/layout/imagery/guardrails template on 8 Dec, and that template is more specific — dot pitch, measure, line-height, hex values — than "write down the direction."
- It is Claude-app-shaped (settings, capabilities, skill upload), which means the operational instructions rot the moment the UI changes, and the Figma path depends on seat limits the README itself flags.

**Should we...**

- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** Skip it, because the brief's own thesis says so: the failure mode is not a shortage of skills that claim taste, it is artifacts that claim taste and cannot show the work. This one is honest about its limits, which is to its credit, and still offers nothing to look at — no gallery, no example output, one commit. We already run the stronger version: Art Direction Daily's template specifies measures and hex values, and our own adopted workflow writes direction into a document before generating. Adding a fourth prompt-pack that says "write your art direction down" would be exactly the tool-sprawl reflex that produces no craft. One thing is worth keeping regardless: the **file-over-prompt** principle — a direction that lives in a document attached to every session beats one retyped into a prompt box, because the document can be reviewed, versioned and argued with. Write a `DESIGN.md` for the residency programme this week using the Art Direction Daily structure, and skip the skill entirely.

---

## Slop Radar

- **Convergence moved upstream.** Google now ships a catalogue of creator-attributed style templates, Canva rebuilt its prompt box around human templates, and Design Week's Howard Wright points out that everyone asks Copilot what's happening culturally and gets the same answer. The default look is no longer generated by a model; it is shortlisted by one, and the shortlist is identical for everybody.
- **"Editable" as a marketing word.** Nano Banana 3's layers are three to six full-canvas raster PNGs, and Google's own guide warns the split can repaint background pixels across the frame. When a vendor says editable, ask what file format and what survives a crop.
- **The specimen without the caption.** Slop Sans is funny precisely because it is framed as a joke. Expect the letterforms to migrate into real work — the wobbling baseline, the pseudo-hand display face, the flourishes — without the framing, which is how every parody eventually becomes the thing it mocked.
- **Disclosure as the new taste signal.** r/UI_Design now requires `[AI]` in the post title and a flair for anything AI-assisted, and routes pure output to a megathread. When a forum has to build a labelling regime, the label becomes the aesthetic: "vibecorpsing" is the word for a SaaS look that was merely dated five years ago and is now evidence of low effort.

## Overall Assessment

This week the tools finally shipped the controls designers have been asking for — layers, transparency, hex-exact colour, named fonts, live text inside SVG — and the people who use them immediately said the pictures got worse. That contradiction is the whole story, and it points the same direction as the best writing of the week: capability is not the bottleneck and never was. Google's own identity team said it most clearly, by reversing the standard colour pipeline and drawing the ramp by eye before codifying it, because "the raw numbers look a bit messier, but the visuals turned out beautifully." Design Week said it from the strategy side, by locating convergence upstream of the pixels, in a research layer that every agency now feeds the same prompts into. Put together, the industry's message to a designer in December 2026 is unusually clear: the model will execute a decision beautifully and cannot make one. The single highest-leverage move for Shareef this week is therefore not a tool but a document — write the programme's `DESIGN.md` before the next generation. One page: the accent with a hand-drawn light end that drifts hue rather than interpolating, the second type voice and where it is allowed, the one device and its three jobs (frame, cut-out, badge), the palette derived from a source the programme actually owns, and the ban list. Then use Nano Banana 3 for exactly what it is now good at — cutting a resident out of a photograph cleanly, recolouring to the token, swapping a headline in a live SVG — and nothing else. A week from now that file will still be the reason the work looks like the programme rather than like the internet, and no model release will have changed it.
