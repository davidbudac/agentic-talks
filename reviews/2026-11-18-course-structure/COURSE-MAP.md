# Course map: current state

Snapshot of the nine Ivory main decks served from `/new` and their nine reference decks, taken 18 November 2026. Slide numbers are positions in the `*-ivory.html` files.

**Deck codes:** TB = AI Toolbox · AI = Intro to Agentic AI · AE = Agentic Engineering · SP = Subagents & Prompt Caching · CC = Cost & Context · OA = Orchestrating Agents · MW = Measuring What Works · BP = Claude Best Practices · WS = Working Smarter. A trailing `r` marks the reference deck (e.g. `AEr`). `AE#10` means Agentic Engineering, slide 10.

## 1. At a glance

"Content slides" excludes title, agenda, next-step and sources slides. "Shared" means the same slide label appears in at least one other deck; most of these are byte-identical copies.

| Code | Deck | Audience | Main + ref slides | Content slides | Shared / unique | Running example |
|---|---|---|---|---|---|---|
| TB | The AI Toolbox | Non-technical | 31 + 22 | 27 | 4 / 23 | Quarterly review deck from a CSV |
| AI | Intro to Agentic AI | Devs new to agents | 26 + 13 | 22 | 4 / 18 | Invoice VAT fix |
| AE | Agentic Engineering | Devs using agents | 32 + 10 | 28 | 10 / 18 | Invoice total + CSV export |
| SP | Subagents & Prompt Caching | Devs + IT admins | 21 + 4 | 18 | 5 / 13 | Two helpers on the invoice export |
| CC | Cost & Context | Devs | 17 + 4 | 13 | **11 / 2** | Invoice |
| OA | Orchestrating Agents | Devs | 19 + 4 | 16 | **14 / 2** | Invoice CSV ticket |
| MW | Measuring What Works | Devs | 19 + 5 | 16 | **14 / 2** | Invoice export eval |
| BP | Claude Best Practices | Daily Claude Code users | 30 + 5 | 27 | 8 / 19 | Invoice |
| WS | Working Smarter (210-min workshop) | Devs | 44 + 8 | 42 | **38 / 4** | Invoice exercises |

## 2. Findings

1. **Four decks are largely the same slides.** CC, OA and MW each have only two slides that don't appear in another deck. WS combines all three: 38 of its 42 content slides come from MW, CC, OA and AE. Only the route, a hardware exercise, a voice exercise and the closing worksheet are unique to it.
2. **Each deck is written to stand alone, so the foundations get taught again in every one.** The index says "you don't need the one before it". As a result, the billing-categories table appears in 4 decks, the subagents slide in 4, the worked cost example in 4 (3 different versions), and cost-per-accepted-task in 4 (2 versions).
3. **Topics are scattered.** Cost shows up in every developer deck, delegation in 7 decks, caching in 6, and skills and CLAUDE.md in 5 each. No single deck owns any of these topics.
4. **AE is the whole course in one deck.** In 32 slides it covers LLM internals, the loop, verification, cost, caching, context, delegation, workflow shapes, model choice, CLAUDE.md, MEMORY.md, skills and plugins.
5. **BP is organized by source, not by topic.** Every BP slide belongs to a topic that another deck also covers (instructions, skills, caching, effort, evals, delegation, tools, hooks).
6. **Some slides sit in decks they don't fit.** Local-model hardware (MW#14–16) and voice input (MW#17) are in *Measuring*. Authentication and plan choice (SP#19) is in *Subagents & Caching*.
7. **The copies have drifted.** 19 shared developer-deck labels now exist in two or three versions (worked cost example, skill slides, plugin recipe, grading methods, ticket lifecycle…), so a correction made in one copy doesn't reach the others.
8. **Attribution is thin on the slides themselves.** BP's bibliography lists 13 claude.dev posts, but its main deck links only 3. The slides built from the others (e.g. tool interface ← *Seeing like an agent*, HTML output ← *Unreasonable effectiveness of HTML*, worked cost ← *What a task costs on Opus 5.5*) don't name their source.
9. **Housekeeping:**
   - `new/index.html` says "Eight decks" but lists nine.
   - The Ivory AE deck has 32 slides, but the `new/index.html` card and `AEr#1` say 30. (The README's 30 is correct: it describes the Ember original.)
   - `workshops/evals/lab/lib/__pycache__/labkit.cpython-314.pyc` is tracked in git without its source.

## 3. Topic × deck matrix

Main-deck slide numbers unless marked `r` (reference).

| Topic | TB | AI | AE | SP | CC | OA | MW | BP | WS |
|---|---|---|---|---|---|---|---|---|---|
| What an agent is (chatbot vs agent, model/harness) | 5 | 3, 5 | 7 | 3 | | | | | |
| The agent loop | 6 | 9–10 | 9 | 10 | | | | | |
| LLM internals (tokens, attention) | | | 4–5, r2 | | | | | | |
| Statelessness / what a request contains | 7 | 6–7 | 13–14, r3 | | 8 | | | | |
| Reasoning, thinking, effort | | 11 | 6 | | | | | 13–14 | |
| Interfaces, products, landscape | 10–21, r3–14 | 12, r3–8 | | | | r2 | | | |
| Plans, billing route, authentication | 14 | 13, r9 | | 19, r4 | 3, r2–3 | | | | 14, r2–3 |
| Define done, verifiers, task contract | | 24 | 2, 10–12, 31 | | | 8 | | 17, 21 | 26 |
| Context quality and management | | 14–16 | 15, 19 | | 7, 11, 13 | | | 12 | 15, 20 |
| Token cost accounting | | | 16–17, r4 | 14 | 4–6 | | | 10 | 12–13 |
| Prompt caching | | 17 | 17–18, r5 | 12–18, r2–3 | 6 | | | 9–11 | 13 |
| Subagents and delegation | | 18 | 20 | 4–11 | 12 | | | 22 | 21 |
| Workflow and multi-agent patterns | | | 23–25, r6 | | | | | 24 | |
| Orchestration (tickets, queues, review capacity) | | | | | | 4–6, 9, 18 | | | 23–24, 27 |
| Permissions, sandbox, containment | | 19, r11 | | | | 3, 7 | | 25 | 22, 25 |
| CLAUDE.md and instruction files | | 20 | 26–27 | | 9–10, 14–16 | | | 3–5 | 16–19 |
| Auto memory (MEMORY.md) | | | 28 | | | | | | |
| Skills | | 21 | 29, r7–8 | | | 10–14 | | 6–8 | 28–31 |
| Plugins and sharing | | 21 | 30, r9 | | | 12, r3 | | | 32, r5 |
| Hooks | | | 30 (mention) | | | | | 28 | |
| Tools, MCP, CLI | 28 | 22–23 | | | | 15–17, r4 | | 26 | 33–35 |
| Evals (cases, graders, trials, traces) | | | | | | | 3–12, 18, r2–3 | 18–20 | 3–11, r6–7 |
| Model choice, routing, cost per accepted task | | r4, r10 | 21–22 | | | | 13 | 15–16 | 36 |
| Local models and hardware | | | | | | | 14–16, r4 | | 37–40, r8 |
| Voice input | | | | | | | 17, r5 | | 41–42 |
| Human review and accountability | 8 | | | | | | | 23, 27 | |
| Non-dev use cases (files, design, video, voice, automation) | 9–27, r8–20 | r6–8 | | | | | | | |

## 4. Deck by deck

### TB: The AI Toolbox (31 slides, ~60 min; reference 22)
Non-technical audience. Running example: building the Q2 review deck from `results.csv`.
- **1–4 Opening:** ask for a reviewable result; three questions for choosing a tool; the Q2 review as an agent-style workflow.
- **5–8 Basics:** chatbot vs agent; the loop (animation); give it the right material (stateless animation); "AI drafts, you sign".
- **9–15 Choosing a tool:** start with repeated work; start where your work lives; file agents (Cowork); design by iteration (Claude Design, Canva); research over your documents; the price tag (subscription vs credits); keep an exit route.
- **16–21 Choose by task:** small apps (Lovable/v0/Replit), generated video, templated video (HyperFrames), voice and dubbing, images, automation with a checkpoint.
- **22–24 Adoption:** check terms, access and results; the Project Vend story; the Super Bowl "craft still matters" story.
- **25–28 Integration routes:** create files in chat, edit inside the app, MCP.
- **29–31:** try one workflow this week; sources.
- **Reference (July 2026 snapshot):** glossary, models, the Claude and ChatGPT families, Claude Code and Codex, plan ladder, deep research, avatars, music, presentations, copywriting, Perplexity, landscape cheat sheet, three more stories, ChatGPT connectors, built-ins, Zapier MCP.

### AI: Intro to Agentic AI (26 slides, ~60 min; reference 13)
Developers new to agents. Running example: an invoice total missing 21% VAT.
- **1–4:** one-line request trace; chatbot vs agent; agenda.
- **5–13 Mechanics:** model in the cloud with the harness on your machine; "no memory" in practice; what one turn sends (`/context` breakdown); optional live demo; the agent loop (animation); a worked loop trace; thinking; choosing an interface; two billing routes.
- **14–18 Context:** what context is; more isn't better; choose the next step (fresh / summarize / delegate); caching vs compaction; subagents (animation).
- **19–23 Control and extension:** permissions (scope, approvals, containment); CLAUDE.md project rules; skills and plugins; CLI, API and MCP tools; MCP as "USB-C".
- **24–26:** first bounded task checklist; sources.
- **Reference (Sept 2026 snapshot):** glossary, models, tier choice, harnesses, Lovable, Higgsfield, HyperFrames, subscriptions, cost per task, isolation for unattended runs.

### AE: Agentic Engineering (32 slides, ~60–75 min; reference 10)
Developers who already use agents. Running example: invoice total, then its CSV export.
- **1–3:** vague vs checkable request; agenda.
- **4–6 The predictor:** next-token generation (animation); attention; reasoning and effort.
- **7–9 Machinery:** model, harness and client; anatomy of a tool call (JSON); the inner loop with a limit and a stop condition.
- **10–12 Define done:** what a green check proves; loop failures matched to controls; a bounded task contract.
- **13–18 The bill:** one request, four model calls; each call resends everything (sequence diagram); context growth; billing categories; worked cost example (Opus 5.5, 12¢ → 5¢); KV caching (animation).
- **19–20:** useful context; subagents.
- **21–22 Model choice:** cost per accepted task; routing and escalation.
- **23–25 Split the work:** worker and reviewer; the invoice workflow (parallel inspect → plan/build → verify); use the simplest shape that fits.
- **26–30 Make it repeatable:** reusable-prompt comparison; CLAUDE.md; MEMORY.md; a skill; a plugin.
- **31–32:** next task; sources.
- **Reference:** transformer explorers; request anatomy; quadratic growth arithmetic; cache break-even; workflow pseudocode; skill file; other skill systems (Pocock, Compound Engineering); plugin publication recipe.

### SP: Subagents & Prompt Caching (21 slides, ~40 min; reference 4)
- **1–3:** agenda; local vs cloud map (harness, helpers, provider cache).
- **4–11 Delegation:** subagents; lifecycle (delegate → investigate → integrate); fresh helper vs fork; return contract prompt; parallel investigations; delegation economics; one call vs a helper loop (pseudocode); an illustrative helper return.
- **12–18 Caching:** KV caching (animation); shared-prefix layout; billing categories; break-even worksheet; cache lifetime (5 min / 1 h); `cache_*_input_tokens` usage fields; warm-up before fan-out.
- **19:** choosing an authentication path. This topic is out of place here.
- **20–21:** takeaways; sources.
- **Reference:** a `cache_control` block; multiple breakpoints; authentication (a duplicate of #19).

### CC: Cost & Context (17 slides, ~30 min + 10-min exercise; reference 4)
- **3** choose an access route · **4** billing categories (shared) · **5** output cost (unique) · **6** worked cost (shared variant) · **7** useful context (shared) · **8** request anatomy (= `AEr#3`) · **9** project instructions · **10** instruction file before/after · **11** continue or reset · **12** subagents (shared) · **13** read selectively (unique) · **14–15** exercise: compare instruction variants, plus a static worksheet · **16** next step.
- **Reference:** plan comparison worksheet; cloud route and residency worksheet; the exercise again (duplicate).

### OA: Orchestrating Agents (19 slides, ~35 min + exercises; reference 4)
- **3** coordination vs containment · **4** choose from the bottleneck (unique) · **5** ticket lifecycle · **6** static ticket walkthrough · **7** tool boundary · **8** loop failure controls (shared) · **9** review capacity.
- **10–14 Skills:** verification skill; rules vs procedure vs tool; share the procedure; skill-writing exercise; skill file example.
- **15–17 Interfaces:** MCP vs CLI; tool overhead; interface comparison exercise · **18** next workflow (unique).
- **Reference:** tool examples (Herdr, Conductor, Symphony, Sandcastle); plugin recipe; the interface exercise again (duplicate).

### MW: Measuring What Works (19 slides, ~40 min + exercise; reference 5)
- **3–6 Eval anatomy:** case, grader and trial; acceptance cases table; grading methods; repeated trials (pass@k vs pass^k).
- **7–9 Evidence:** what to record from a run; annotated trace; telemetry vs transcripts (unique).
- **10–12:** results worksheet; grading exercise; debrief.
- **13** cost per accepted task.
- **14–16 Local models:** memory requirements; hardware experiment; local vs hosted. These are off-topic for this deck.
- **17** voice input. Also off-topic.
- **18** next experiment (unique).
- **Reference:** configuration worksheet; repeated-run probabilities; local memory (duplicate); voice (duplicate).

### BP: Claude Best Practices (30 slides, ~60 min; reference 5)
Lessons from Anthropic engineering posts, aimed at daily Claude Code users.
- **3–5 Instructions:** simplifying prompts (Anthropic removed >80% of a system prompt); before/after; instruction audit.
- **6–8 Skills:** verification skill; skill interface (trigger and output); skill structure.
- **9–12 Caching and compaction:** shared prefix; worked cost; cache tradeoffs; compaction checklist.
- **13–16 Effort and model choice:** compare one setting at a time; "build low, verify high"; routing; cost per accepted task.
- **17–21 Verification and evals:** real verification checklist; a progress metric plus a regression guardrail; grading methods; avoiding overfitting; task contract.
- **22–25 Delegation:** handoff file; human decisions; two useful patterns; cost and containment.
- **26–28 Tooling:** tool result interface (JSON); HTML output for decisions; hooks.
- **29–30:** tomorrow; sources.
- **Reference:** command reference; bibliography of 13 claude.dev posts (April–October 2026).

### WS: Working Smarter (44 slides, 210 min; reference 8)
- **2** route: five blocks, each with a participant output.
- **3–11 Define and evaluate:** MW#3–8 and #10–12.
- **12–20 Cost and context:** AE/CC slides.
- **21–27 Coordinate:** subagents plus OA#3, 5–9.
- **28–32 Package:** OA skills slides.
- **33–35 Interfaces:** OA#15–17.
- **36–42 Tools and next experiment:** MW#13–17, plus two unique static exercises (#39 hardware, #42 voice).
- **43** one-experiment worksheet (unique) · **44** sources.
- **Reference:** all eight slides duplicate CCr, OAr or MWr slides.

## 5. Shared slides

`=` means identical in every deck that has it; `~` means two or three drifted versions.

| Slide label | Where | |
|---|---|---|
| Token volume and cost | AE#16, CC#4, SP#14, WS#12 | = |
| Subagents | AE#20, CC#12, SP#4, WS#21 | = |
| Worked cost example | AE#17, BP#10, CC#6, WS#13 | ~ 3 versions |
| Cost per accepted task | AE#21, BP#16, MW#13, WS#36 | ~ 2 |
| Local model memory | MW#14, MWr#4, WS#37, WSr#8 | = |
| Loop failure controls | AE#11, OA#8, WS#26 | = |
| Useful context | AE#19, CC#7, WS#15 | = |
| Skill file example | AEr#7, OA#14, WS#31 | = |
| Plugin publication recipe | AEr#9, OAr#3, WSr#5 | ~ 3 |
| Instruction file before and after | BP#4, CC#10, WS#17 | ~ 2 |
| A verification skill | BP#6, OA#10, WS#29 | ~ 2 |
| Grading methods | BP#19, MW#5, WS#5 | ~ 2 |
| Compare instruction variants | CC#14, CCr#4, WS#18 | = |
| Voice input | MW#17, MWr#5, WS#41 | ~ 2 |
| Interface comparison exercise | OA#17, OAr#4, WS#35 | ~ 2 |
| A bounded task contract | AE#12, BP#21 | ~ 2 |
| KV caching | AE#18, SP#12 | ~ 2 |
| Routing and escalation | AE#22, BP#15 | ~ 2 |
| Cache break-even | AEr#5, SP#15 | ~ 2 |
| Shared prefix example | BP#9, SP#13 | ~ 2 |
| Request anatomy | AEr#3, CC#8 | = |
| Project instructions | CC#9, WS#16 | ~ 2 |
| Repeated trials | MW#6, WS#6 | ~ 2 |
| Grading exercise | MW#11, WS#10 | ~ 2 |
| Repeated-run probabilities | MWr#3, WSr#7 | ~ 2 |
| Ticket lifecycle | OA#5, WS#23 | ~ 2 |
| Skill exercise | OA#13, WS#30 | ~ 2 |
| Choose the route, Continue or reset, Static comparison worksheet | CC ↔ WS | = |
| What an eval measures, Acceptance cases, Trace evidence, Annotated trace, Results worksheet, Exercise debrief, Hardware experiment, Local or hosted | MW ↔ WS | = |
| Coordination and containment, Static ticket walkthrough, Tool boundary, Review capacity, Rules/procedure/tool, Share the procedure, MCP and CLI, Tool overhead | OA ↔ WS | = |
| Plan comparison worksheet, Cloud route worksheet | CCr ↔ WSr | = |
| Configuration worksheet | MWr ↔ WSr | = |
| Tool examples | OAr ↔ WSr | = |
| Choose authentication | SP#19 ↔ SPr#4 | = |
| Chatbot vs agent, The agent loop, MCP | AI ↔ TB | ~ audience variants |

## 6. Sources the decks draw on

**Anthropic documentation**
- Platform: models overview, prompt caching, extended/adaptive thinking.
- Claude Code: memory, sub-agents, skills, plugins, plugins reference, plugin marketplaces, hooks, sandboxing, monitoring usage, interactive mode, legal and compliance.

**Anthropic engineering and research**
- *Effective context engineering for AI agents* (AI, AE, CC, BP, WS)
- *Equipping agents for the real world with Agent Skills* (AI)
- *Demystifying evals for AI agents* (MW, BP, WS)
- *Reasoning models don't always say what they think* (AI)
- *Project Vend* (TB)
- *Introducing MCP* (AI)

**claude.dev blog, 2026.** All 13 are in BP's bibliography; only 3 are linked from BP's main deck.
- *A harness for every task: dynamic workflows* → AE#24
- *Automating eval design and hillclimbing* → BP#18–20
- *Building with Sonnet 5.5*
- *Getting started with Claude Code mods* → BP#28
- *Getting the most out of Opus 5.5*
- *How we made claude.ai faster*
- *How we use skills* → BP#6–8
- *Prompt caching is everything* → BP#9–11
- *Seeing like an agent* → BP#26
- *Spending your effort* → BP#13–14
- *The new rules of context engineering* → BP#3–5
- *The unreasonable effectiveness of HTML* → BP#27
- *What a task costs on Opus 5.5* → AE#17

**Non-Anthropic**
- Research: Chroma *Context Rot*; *Lost in the Middle*; *Attention Is All You Need*.
- Learning resources: Transformer Explainer, LLM Visualization, Karpathy's *Zero to Hero*.
- Specs and products: the MCP spec, plus vendor product and pricing pages (mostly in TB and the reference decks).
