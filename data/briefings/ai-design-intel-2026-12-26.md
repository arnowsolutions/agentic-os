# AI Design Intel — December 26, 2026
**CORRECTED EDITION.** This replaces an earlier sending of today's brief that re-covered four items already judged this week (Good Rag, 19 Dec; Resolui, 22 Dec; Adobe's generative-AI off switch, 17 Dec; Figma Sites closing, 17 Dec). The vault's own filing check caught two of them and a title scan caught the other two; all four are removed and replaced with finds that were not covered before. Every item below was verified as new against the brief archive.

Sources scanned: X (site:x.com queries returned results — the Good Rag launch thread, a Claude Design explainer and a "Paper and pen.dev are winning" thread; all confirmed out-of-window or previously covered, so X contributed leads, no items), Reddit (JSON API blocked from this host on all six subs — graphic_design, web_design, UI_Design, midjourney, StableDiffusion, FigmaDesign — all scanned via web_search instead; top hits were 1–3 months old, none in-window), HN (hnrss 502 — Algolia API used, ~40 stories), GitHub (created:>2026-12-19, sixteen topic queries), Google News RSS. Candidates considered: 22. Passed the bar: 5.

## Executive Summary
| Find | Type | Verdict | One-line why |
| --- | --- | --- | --- |
| Taste Test (dylantarre) | Workflow (design skill evaluation) | 👀 Watch it | Runs competing design skills on one brief with a no-skill control and a blind pick — the first honest test of whether a "taste skill" adds anything |
| Google's 2026 logo refresh | Idea (brand system) | 👀 Watch it | Five months old and almost nobody noticed: slimmer letterforms, evened proportions, brighter colour — a refresh argued as systems maintenance, not news |
| ice-flower | Technique (code-drawn motion) | 👀 Watch it | A 16.4-second seamless loop in Python and GLSL, no 3D engine, no image files, timed in 18 beats — control where video models give luck |
| Claude 3D Builds | Tool (3D artifacts) | ❌ Skip it | Exploded parts and a stress test are good spatial reasoning, but small printable objects are not a surface we design on |
| Tashkeel Kitab v2 | Tool (OpenType / non-Latin type) | ❌ Skip it | 293,810 GSUB rules that diacritize Arabic live in the font with verified accuracy — a benchmark for measured typography we have no use for |

Each item, in full:

---
### Taste Test (dylantarre/taste-test)
**Link:** https://github.com/dylantarre/taste-test
**Type:** Workflow (design skill evaluation)

**What it is:** A library plus a router for the design "skills" that coding agents (Claude Code, Codex) can load — Impeccable, Taste Skill, Hallmark, Anthropic's frontend-design, Google's Gemini frontend design, Emil Kowalski's design engineering, HeyGen's HyperFrames, GreenSock's GSAP skills, Remotion, LottieFiles motion-design, guizang-ppt, Tufte Data Visualization, logo-design-skill, Anthropic's canvas-design, `unslop`, Vercel's Web Interface Guidelines and a number of small projects. Give it a brief and it routes the fitting skills to run side by side, each in its own subagent on the model it was written for, plus a control run with no skill at all; results land in a gallery that can hide the names until you pick. Created December 21, 2026; 27 stars; MIT for the harness (each skill keeps its own licence, printed by `compare.py show`).

**What's good about it:** The methodology is the product. The published examples are real work: twelve landing pages for the same fictional coffee roastery, twelve looping logo animations for a parcel-by-river company, twelve dashboards for a ferry line, twelve versions of a 48-person team list (with an expired invite, two people named Andrew Lee, and a save that fails), seven versions of a night-nurse notification settings screen where swap requests must stop during sleep but on-call pages must get through, twelve pitch slides on one headline. Every skill was read and scored first, risky files dropped, and every downloaded file is checked against a pinned upstream commit. Blind mode exists for a reason the maintainer states plainly: "Names anchor taste." The FAQ is candid about cost too (90k–150k tokens per skill; the settings screen took nearly 300,000 per skill and about half an hour).

**Pros:**
- It is an evaluation instrument, not another opinion: a control arm, a blind cut, one brief per skill, per-skill model choice. It asks the question almost no skill repo asks — does this skill actually improve output, or is it the model's default with extra words?
- The briefs are close to our ground: a data table with messy edge cases and a hospital ward's notification settings screen with a nurse as the user are relatives of the Unified Platform's tables and settings, not moodboards.
- Operational hygiene is better than the genre norm: pinned commits, licence per skill, safety review, a CLI that prints review notes, and an explicit statement that your own design system stays the default.
- MIT harness, plain Markdown skills — runnable on-box, no service dependency.

**Cons:**
- Cost is real and stated: 1.1–1.8M tokens for a routed 12-skill run, plus your controls. A meaningful blind test is an afternoon plus a bill.
- The library is a pile of prompt packs of uneven value inside a fair router; 27 stars, one maintainer, five days old, scores will drift as upstreams move.
- Claude Code and Codex only; mixed-model runs need Claude, GPT and Gemini all reachable, which is not our setup.
- One brief per example proves little about a different register: a skill that wins the coffee roastery can still produce the same rounded-card softness on a clinical dark UI.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** The instinct to collect design skills is a slop risk in itself — a folder of prompt packs is not taste, and the rule on this stack is that a skill has to demonstrably work, not merely exist. Taste Test is the first thing I have seen that treats that seriously: it puts the skills in a blind lineup with a no-skill control and makes you choose with your eyes. The right move now is to take the *protocol* (one brief, a dozen arms, blind pick, control arm) and run it by hand on a real surface — the Sub-I welcome one-pager or a platform settings screen — rather than installing the router into daily work. Wait on the library until it has months of upstream checks and more than one maintainer, and watch whether its "winners" look genuinely different or like twelve variations of the same safe card grid. If two skills produce the same page, that is not a tie; it is evidence the skill did nothing.

---
### Google's 2026 logo refresh — the most subtle redesign of the year
**Link:** https://www.creativebloq.com/news/google-wins-the-award-for-2026s-most-subtle-logo-redesign
**Type:** Idea (brand system)

**What it is:** Google's first wordmark change since 2015, rolling out since May 2026, which most people only noticed this week when Google published a detailed breakdown of the changes. The new lettering is based on Google Sans Flex (adopted last year as the main brand typeface in place of Google Sans): the letterforms are slimmer, and the relative proportions are changed to reduce the size difference between the capital and lowercase letters for a more even look. Google's own account claims "painstaking, hand-drawn adjustments" to the terminals, loops and bowls of the G and the o's to balance the mark, and slightly brighter colour reflecting the new visual language across its products. It is presented as part of a whole brand overhaul — partly undertaken in response to the rise of AI — a systems approach meant to align software, hardware and services in one living system. Donica Ida of Google Creative Lab: "Even though the adjustments are subtle, refining it now is a meaningful signal of change, showing that every part of Google is moving forward together." Typography lead Tobias Kunisch: "This next step is about craftsmanship, sharpness, and visual desirability… We're refining the letterforms to give the mark more presence and distinction."

**What's good about it:** It is the argument for incremental brand stewardship made by the biggest brand there is: no announcement campaign, no new idea, a typeface family adopted quietly and then pulled through the mark. The reported specifics are exactly what a design director would look for — proportions evened rather than a new colour, terminals and bowls redrawn by hand in a sans chosen a year earlier, colour nudged brighter to match the system. And the framing is honest about motive: the overhaul is partly a response to AI, and the answer to AI-driven sameness was to tighten the system, not to add a new look. The Creative Bloq aside that 2026 saw "relatively few major tech rebrands" puts it in context: the year's most consequential mark change was nearly invisible.

**Pros:**
- A rare public account of the craft level below the threshold of notice — cap-height and lowercase proportions, optical corrections to two letters — which is exactly the register Shareef's mark and wordmark work should aspire to rather than a full rebrand.
- It models the sequence: choose the typeface family first (Google Sans Flex, a year before), then derive the mark from it, so wordmark, UI and campaign type are the same voice.
- The quotes are usable with faculty: "craftsmanship, sharpness, and visual desirability" is plain language for why a letterform gets redrawn.

**Cons:**
- It is a corporate blog post recycled into a news story; there is no before/after at usable resolution and no detail on the optical corrections beyond the phrase "hand-drawn".
- The change is partly decorative: brighter colour "reflecting the new visual language" is taste, not argument, and nothing in the piece says why brighter.
- Nothing transfers directly — Google has a typeface programme and a decade; a residency program with one wordmark and Inter cannot borrow the method wholesale.
- Five months old as a change; only the explanation is new this week.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** As a design-director case study this is worth keeping: it is the counter-example to the loud-rebrand instinct and to the assumption that AI-era identity work has to look new. For the residency program's own materials and any premium client site, the transferable discipline is the order of operations — family typeface, then mark, then UI, then campaign — and the permission to change very little when the system is already coherent. But there is nothing to adopt: the piece is thin on evidence and Google's scale is not Shareef's. Watch it as a reference sentence for the next time a refresh is proposed: the mark was redrawn in the typeface the brand had already chosen, and most people still never saw it change.

---
### ice-flower (koinoxlovesentropy)
**Link:** https://github.com/koinoxlovesentropy/ice-flower
**Type:** Technique (code-drawn motion)

**What it is:** A 16.4-second seamless loop written in Python, numpy and GLSL (moderngl) with no 3D engine and no image files: a crystal hits a frozen lake, opens into a flower, its heartbeat grows a field of 336 flowers to the shore, brings the northern lights, turns on the light in a cabin, then everything falls into grains of light and the grains of the first flower fly back up to become the crystal again. Repo created December 22, 2026; 21 stars; MIT. Everything is timed in beats — 18 of them at 66 BPM — so the loop has no visible seam. The README explains the construction: a 17-petal, 11-needle mesh drawn as see-through ice with frost on tips and veins, sorted back to front; about 900,000 grains each with one position on the flower and one on the crystal; a ray-traced crystal with up to six internal bounces and per-channel bending for the coloured edges; mountains as a ray-marched height map.

**What's good about it:** This is the control end of motion design done properly. Seamlessness is designed rather than faked: every element returns to its start after 18 beats, so the loop closes on the beat the edit needs. The technique is deliberate and legible — one point cloud serves both states (dissolve and reassembly), the crystal is a set of planes with dispersion instead of a model, the field is 336 copies of one flower triggered by a ring spreading across the ice. It is the same lesson as the rest of this week's scan in a different medium: the look comes from a small set of written rules, and it can be re-rendered identically.

**Pros:**
- Deterministic and frame-addressable (`--snap 0,2.3,9.3`, `--video`) — you can pick the exact frame for a still or a poster and get the same one every time.
- No asset pipeline and no licence question: geometry, motion, light and colour are all code, under MIT.
- The construction notes are worth reading on their own — a good teaching example of one data set driving two visual states, and of loop timing in beats rather than seconds.

**Cons:**
- Needs a GPU with OpenGL 4.3; the author says it won't run on macOS and has only been tested on Windows with an NVIDIA card. That alone makes it a poor fit for a Mac-based studio.
- One loop, one author, 21 stars — beautiful and unrepeatable until someone else can change the palette or the subject.
- The register is fantasy-crystal: pretty, a little screensaver, and far from the restrained, typographic motion the platform and Chapter Player need.
- No music or scrolling code in the repo (the author notes the Instagram version had them), so the "finished piece" is elsewhere.

**Should we...**
- 👀 **Watch it** — promising, not proven yet

**Why:** For Shareef's surfaces the direct application is narrow — a seasonal social loop for the residency program is the realistic target, and only if the studio has a GPU to render it. What earns it a Watch is the discipline rather than the flower: a loop that closes on the beat, one point cloud that dissolves and reassembles, a render you can snap at an exact time. That is the opposite of asking a video model for "an ice flower blooming, cinematic" and hoping. If a test is warranted, take the *method* — design the loop in beats, make the return state identical, render frames not vibes — and build it in the lighter stack the Chapter Player already uses rather than adopting this repo.

---
### Claude 3D Builds
**Link:** https://claude.com/resources/articles/claude-3d-builds
**Type:** Tool (3D artifacts)

**What it is:** A new Claude artifact type, in beta from December 21, 2026 on Claude Pro, Max and Ultra plans across web, desktop, iOS and Android: describe an object (or share a photo, sketch or CAD file, with measurements) and Claude builds a 3D model you can refine in conversation, then export to 3D printing or as CAD. Three named steps: design, test, build. Test means a physics simulation of how the design moves or carries load plus a stress test estimating where a part might bend or break; build means a parts list, how to make each one and how they fit together. Worked examples are a wall-mounted case for an LED display that shows time, weather and the next train — shown assembled, exploded into parts and under stress — and a winged unicorn toy whose gears make its legs trot and wings flap with no motors. Anthropic credits improved visual reasoning and spatial awareness in Opus 5.6 and Sonnet 5.6, and warns the stress test is only an estimate.

**What's good about it:** The exploded-view-and-stress-test pattern is the most design-literate thing any model vendor has shipped this month: instead of a single pretty render, you get the object taken apart and an estimate of where it fails, which is how a physical product is actually reviewed. It is also a genuine capability step in spatial reasoning, stated plainly rather than as a demo video.

**Pros:**
- Exploded parts and a load estimate are the right review artefacts — the same instinct as asking for a component sheet rather than a screenshot.
- It concedes its own limit in writing (stress test is an estimate; load-bearing and safety-critical parts must be tested in real life), which is more honest than most vendor copy.
- Free to try for existing Pro/Max/Ultra subscribers, so evaluating it costs nothing but an afternoon.

**Cons:**
- Wrong medium: nothing Shareef designs is a physical object with gears, and nothing in the Urology platform, the Chapter Player, the Sub-I materials or a client site benefits from a printable 3D model.
- It is the fake-3D register's cousin: a printable trinket is a different craft from a designed object, and the examples shown are toys and gadgets — the very "look what AI made" genre the brief keeps flagging.
- Beta, plan-gated, and 3D-print-ready files still need a print house to be real.
- No bearing on typography, colour, grid or brand — the axis this brief is actually about.

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** Judged honestly against Shareef's surfaces, this is a Skip: no part of his work — platform UI, chapter player, social creative, Sub-I welcome, client websites — is served by an object model, and the examples that sell it are the trinket genre that makes people roll their eyes at AI. Worth one line of memory anyway, because the *pattern* (design, then test against physics, then a parts list) is what a mature AI design tool looks like — the opposite of a prompt that returns an image. If a physical-object project ever appears (a printed award, a Sub-I welcome object), this becomes the first place to look; until then, skip.

---
### Tashkeel Kitab v2 (ieasybooks)
**Link:** https://github.com/ieasybooks/tashkeel-kitab
**Type:** Tool (OpenType / non-Latin type)

**What it is:** An OpenType Arabic font that adds diacritics (harakat) live as you type, with no JavaScript, no server and no text mutation: 293,810 compiled GSUB rules are prepended before the base font Kitab's own joining, ligatures and mark positioning. Copying the text leaves clean undiacritized Arabic on the clipboard. Version 2 was published December 24, 2026 (59 stars; MIT code, SIL OFL font). Verified end-to-end through real HarfBuzz shaping: 100% on all 6,236 Quran ayat, 96.91% no-case character accuracy on a 5M-word Modern Standard Arabic held-out set (93.73% with case), 1.75 MB WOFF2, five built-in colour palettes via COLR/CPAL (writing-aid blue, black ink, dark-mode white, amber, emerald), and two stylistic sets to hide case endings or all harakat.

**What's good about it:** The verification is the point. Instead of "it works", the repo publishes per-benchmark character and word accuracy, the shaper used, the split method, the shaping time for the longest Quran verse (9.62 ms) and the rule count — the kind of claim a typographer can audit. The distribution idea is also elegant: the grammar ships inside the font, so any textarea or desktop editor gets live vocalisation with zero code, and the text itself is never altered. Built on Kitab, with the licence properly split between code and outlines.

**Pros:**
- A model of how to document type engineering: numbers for accuracy, speed, glyph and lookup counts, plus a rebuild script — the opposite of a demo GIF.
- The "never mutates the text" rule is the right one for any text-enhancing font; copy-paste stays clean and the content is the user's.
- Non-Latin craft with real respect for the script — joining, ligatures and mark positioning preserved rather than approximated.

**Cons:**
- Nothing here for Shareef's work: no Arabic typography on the platform, the Chapter Player, the residency materials or any client site, and no planned RTL surface.
- It is a reading aid rather than a typeface design — the interesting letters belong to Kitab; the contribution is 293,810 compiled rules.
- 10 MB desktop TTF and 1.75 MB WOFF2 are too heavy for an everyday web font budget, and 92% word-level accuracy on ordinary Arabic prose is not a proofreading substitute.
- Newly published, single maintainer, and the benchmark corpora are not fully redistributable.

**Should we...**
- ❌ **Skip it** — slop-adjacent, hype, or redundant

**Why:** Skip for our work — different script, different problem — but file the standard it sets, because it is the most rigorously measured thing in this week's scan: accuracy per benchmark, shaper named, rule counts published, limits admitted, text never altered. That is exactly the posture to demand of anything offered to the platform later, whether a font, an icon set or a design skill: show the measurement, name the tool that produced it, and say what it will not do. No action this week; a good reference for the next typography decision.

---

## Slop Radar
- **The "look what AI made" object trinket:** printable toys and gadgets as the showcase for 3D generation (Claude 3D Builds' winged unicorn). Charming, and the exact register that makes people distrust AI design.
- **Skill-soup taste claims:** dozens of design "skills" now promise a design director's judgment for the price of a Markdown file. Without a no-skill control and a blind pick, a skill's opinion is hard to tell apart from the model's default (Taste Test's own argument for blind mode).
- **Loud rebrands:** in a year Creative Bloq counts "relatively few major tech rebrands", the most consequential mark change was a Google wordmark most people never noticed. A refresh that needs an announcement is usually compensating for something.
- **Announcing novelty instead of measuring it:** the week's best work shipped with benchmarks and honest limits (ice-flower's beat-timed loop, Tashkeel's HarfBuzz numbers); the loudest shipped with a demo video.

## Overall Assessment
A quiet week once the repeats were stripped out — and the tells are all the same tell: the items worth keeping are the ones that come with a control, a measurement or a written rule. A skill-evaluation harness with a no-skill control and a blind pick; a loop timed in beats so the seam is designed away; a font with 293,810 compiled rules and per-benchmark accuracy; a logo redrawn in the typeface the brand adopted a year earlier, so quietly that almost nobody saw it. The loudest release of the week — printable 3D objects from a chat box — is the opposite posture, and it is not our medium. For Shareef the highest-leverage move is a small one and it comes from the Taste Test entry: take one real surface (the Sub-I welcome one-pager, or one platform settings screen), run four or five candidate design skills plus a no-skill control against the same brief, and pick blind. It costs an afternoon, it makes the "which skill helps" argument empirical rather than aesthetic, and it is the discipline this week's best work keeps demonstrating — set the constraint, measure the result, then trust your eye.

-- Artifacts --
