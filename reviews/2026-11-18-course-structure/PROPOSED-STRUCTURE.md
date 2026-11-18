# Proposed course structure

It builds on [COURSE-MAP.md](COURSE-MAP.md), whose deck codes and `AE#10`-style slide references it reuses.

## Outcome (implemented 18 November 2026, branch `course-restructure`)

**Decisions taken:**
1. Add M12 *Build your own agent*.
2. Keep standalone talks, as playlists built from module slides.
3. Split the intro into two 30-minute modules (1a, 1b).
4. Voice input and HTML output stay in M2.

**What was built:**
- **13 module decks plus a landscape snapshot**, 228 slides in total. See
  [`course/README.md`](../../course/README.md) for files and editing rules.
- **The standalone talks are now generated playlists.** All seven talks and their
  reference decks are rebuilt by `course/build.py` in their original running order. The
  only content change is that drifted copies of a slide were replaced by the one canonical
  module copy (checked slide by slide against `b45bb20`).
- **The workshop is rebuilt as a 26-slide practice deck:** four blocks, each a recap
  slide plus that block's exercises.
- **34 new content slides:** M2 (1), M4 (3), M6 (1), M7 (5), M8 (3), M9 (4) and M12 (17).
  Each module also has new title, agenda, close and sources slides. Every number on them comes from the cited Anthropic post, checked on
  18 November 2026.
- **Course overview:** `new/index.html` now presents the course.

**Where the implementation differs from the plan:**
- **M9 got a broader scope.** It covers permissions, containment and prompt injection, and
  ticket orchestration moved into M8. That turns M8 into a full 60-minute module and gives
  safety its own 30 minutes.
- **The workshop is 26 slides, not 15–18,** because each block shows the slides its
  exercise depends on.
- **Not merged into the snapshot:** the AI Toolbox reference deck. The Toolbox is an
  unchanged separate track, so its reference stays with it.
- **Overflowing panels not fixed:** three migrated slides were already overflowing the
  zone by 26–35px before the restructure (AI#2, AI#10, SP#10; code panels from the October
  redesign). They are left as they were, to be fixed as a design change.

The plan as originally proposed follows.

## Principles

1. **One course, taken in order.** The current decks are nine self-contained talks. Each module in the new course assumes the earlier ones, opens with at most one recap slide, and doesn't teach a topic a second time.
2. **Each slide lives in exactly one module.** If another module needs it, that module links back to it. If you still want to give a standalone talk (say, Cost & Context on its own), build it from the module slides instead of copying them.
3. **The invoice example stays.** It already runs through every developer deck: the VAT fix → CSV export → ticket → eval.
4. **Group slides by topic, not by source, and cite the source on the slide.** Claude Best Practices is split up across the topic modules. Each slide built from an Anthropic post or doc names it on the slide, so the course still visibly draws on Anthropic's docs and blog.
5. **Modules run 30 or 60 minutes.** Pacing assumes about 2 minutes per content slide, with exercise time listed separately.
6. **Exercises go in the module that teaches the concept.** The workshop becomes a practice session that runs those exercises; it no longer holds copies of the teaching slides.

## Shape of the course

| | Module | Length | Built mainly from |
|---|---|---|---|
| **Part I: Foundations** (2 h) | M1 Intro to Agentic AI | 60 (or 2 × 30) | AI |
| | M2 Define done: tasks you can verify | 30 | AE, BP |
| | M3 Under the hood | 30 | AE, SP |
| **Part II: Daily practice** (2.5 h) | M4 Context engineering | 30 | AE, CC, BP + new |
| | M5 Cost & prompt caching | 30 | AE, SP, CC, BP |
| | M6 Make it repeatable: instructions, memory, skills, hooks, plugins | 60 | AE, BP, CC, OA |
| | M7 Tools & MCP | 30 | OA, BP + new |
| **Part III: Scaling up** (3 h) | M8 Delegation & orchestration | 60 | SP, AE, OA, BP + new |
| | M9 Permissions, containment & safety | 30 | OA, AIr, BP + new |
| | M10 Measuring what works: evals | 60 | MW, BP |
| | M11 Models, effort & where to run | 30 | AE, BP, MW, CC, SP |
| **Practice** | Working Smarter workshop (exercises only) | half day | exercises from M2, M5, M6, M7, M8, M10, M11 |
| **Separate track** | The AI Toolbox (non-technical) | 60 | TB, unchanged |

The talks add up to about 7.5 hours, which fits three half-days, one per part. M4 + M5 and M8 + M9 can each run back to back as a single hour.

Order rationale:
- *Define done* comes straight after the intro because it is the most useful habit. It also picks up where the intro's "first bounded task" slide stops.
- *Under the hood* comes next because statelessness and context growth explain why context and cost (M4, M5) behave the way they do.
- Evals come before model choice because "cost per accepted task" needs an acceptance bar to measure against.

## Module by module

Each module also gets its own title, agenda, close and sources slides; they aren't listed below.

### M1: Intro to Agentic AI (60 min)
Keep the current AI deck as it is (AI#1–24). It is the overview, and every later module goes deeper on one of its slides.
- **For 30-minute sessions,** split it at slide 13/14:
  - **1a "What an agent is":** AI#1–13, covering the loop, statelessness, thinking, interfaces and billing.
  - **1b "Guiding an agent":** AI#14–24, covering context, subagents, permissions, rules, skills, tools and MCP.
- **Reference:** the glossary and the dated landscape slides (AIr#2–10) move to a shared "Landscape snapshot" reference deck.

### M2: Define done: tasks you can verify (30 min)
| Slide | From |
|---|---|
| Vague vs checkable request (hook) | AE#2 |
| Keep going, with a limit and a stop condition | AE#9 |
| A green check proves only what it checks | AE#10 |
| Match each failure to a control | AE#11 (the single kept copy) |
| Bounded task contract | AE#12, merged with BP#21 |
| Ask for evidence tied to the changed behavior | BP#17 |
| Keep ownership of scope and acceptance | BP#23 |
| Use an interactive (HTML) view when it helps a review decision | BP#27 |
| Review dictated requirements, plus a 3-minute exercise | MW#17 + WS#42 |
| **New:** exercise: write the contract for one of your own tasks (5 min) | new |
| Give the next task a checkable finish (close) | AE#31 |

### M3: Under the hood (30 min)
| Slide | From |
|---|---|
| One token at a time | AE#4 |
| Attention | AE#5 |
| Reasoning and effort | AE#6 |
| Model, harness, client | AE#7 |
| Anatomy of a tool call | AE#8 |
| The loop in code (pseudocode) | SP#10 |
| One request, four model calls | AE#13 |
| Each call resends everything | AE#14 |
| Context growth | AE#15 |
| *Reference:* transformer explorers; quadratic growth arithmetic | AEr#2, AEr#4 |

### M4: Context engineering (30 min)
Backbone: Anthropic's *Effective context engineering for AI agents*. It is already cited, but today only fragments of it are taught.
| Slide | From |
|---|---|
| Keep the facts the next decision needs | AE#19 (the single kept copy) |
| What actually enters a request | CC#8 / AEr#3 |
| Read selectively | CC#13 |
| Continue or reset | CC#11 |
| Compaction checklist | BP#12 |
| Durable task state (handoff file) | BP#22, task-state half |
| **New:** smallest set of high-signal tokens; the right "altitude" for instructions | *Effective context engineering* |
| **New:** load context just in time vs pre-load it | *Effective context engineering* |
| **New:** structured notes and progress files for long tasks | *Effective harnesses for long-running agents* |

### M5: Cost & prompt caching (30 min)
| Slide | From |
|---|---|
| Where the work happens: local harness, provider cache | SP#3 |
| Count each billing category separately | AE#16 (the single kept copy) |
| High input volume ≠ largest cost | CC#5 |
| Worked cost example | AE#17. Keep the chart version and retire CC#6, BP#10 and WS#13. |
| Caching reuses a matching prefix (animation) | SP#12 |
| Keep shared material before the questions | SP#13 |
| Break-even: include the write | SP#15, merged with AEr#5 |
| Cache lifetime | SP#16 |
| Check what was read and written | SP#17 |
| Preserve reuse when it serves the task | BP#11 |
| Warm up before fan-out | SP#18 |
| *Reference:* `cache_control` block; multiple breakpoints | SPr#2, SPr#3 |

### M6: Make it repeatable: instructions, memory, skills, hooks, plugins (60 min)
| Section | Slide | From |
|---|---|---|
| Overview | Four kinds of reusable prompt | AE#26 |
| Instructions | CLAUDE.md | AE#27 (replaces CC#9 and WS#16) |
| | Anthropic cut >80% of a system prompt without losing quality: test it yourself | BP#3 |
| | Shorten the file while keeping its constraints | CC#10, merged with BP#4 |
| | Find conflicts before adding a rule | BP#5 |
| | **Exercise (10 min):** compare two instruction variants + static worksheet | CC#14–15 |
| Memory | MEMORY.md | AE#28 |
| Skills | A skill loads when it's needed | AE#29 (replaces OA#10 and BP#6) |
| | Rules vs procedure vs tool | OA#11 |
| | Make the trigger and output specific | BP#7 |
| | Keep the core procedure short | BP#8 |
| | Skill file example | OA#14 / AEr#7 |
| | **Exercise (10 min):** write a verification skill | OA#13 |
| Hooks | Automate a specific control, then test it. Expand: a skill is advice, a hook is enforced. | BP#28 + AE#30 notes |
| Plugins | Ship it to the team | AE#30, merged with OA#12 |
| *Reference* | Publication recipe; other skill systems | AEr#9, AEr#8 |

### M7: Tools & MCP (30 min)
This module needs the most new material.
| Slide | From |
|---|---|
| Recap: CLI, API, MCP | AI#22–23 (one slide) |
| MCP vs CLI: compare the whole interaction | OA#15 |
| Tool definitions are only part of the cost | OA#16 |
| Make tool results easy to interpret | BP#26 (*Seeing like an agent*) |
| **New:** designing tools for agents: choosing tools, naming, useful and token-efficient responses, actionable errors | *Writing effective tools for agents* |
| **New:** too many tools up front: tool search and code execution with MCP | *Code execution with MCP*, *Advanced tool use* |
| **Exercise:** run the same read through both interfaces | OA#17 |

### M8: Delegation & orchestration (60 min)
| Section | Slide | From |
|---|---|---|
| Subagents | Delegate a question, ask for evidence back | SP#4 (the single kept copy) |
| | Lifecycle | SP#5 |
| | Fresh helper vs fork | SP#6 |
| | Return contract | SP#7 |
| | Parallel investigations | SP#8 |
| | Reading a helper's return | SP#11 |
| | Delegation economics | SP#9 |
| Patterns | **New:** workflows vs agents; the five patterns (chaining, routing, parallelization, orchestrator–workers, evaluator–optimizer) mapped onto the invoice task | *Building effective agents* |
| | Worker and reviewer | AE#23, merged with BP#24 |
| | The invoice workflow | AE#24 |
| | Use the simplest shape that fits | AE#25 |
| | **New:** when multi-agent pays off, and what it costs in tokens | *How we built our multi-agent research system* |
| Orchestration | Choose from the bottleneck | OA#4 |
| | Ticket lifecycle | OA#5 |
| | **Exercise:** static ticket walkthrough | OA#6 |
| | Limit work in progress to review capacity | OA#9 |
| Close | Design the return and review before fan-out | OA#18 + SP#20 |
| *Reference* | Workflow pseudocode; orchestration tool links | AEr#6, OAr#2 |

### M9: Permissions, containment & safety (30 min)
Today permissions only appear in the intro and a reference slide, so this module promotes them to a topic of their own.
| Slide | From |
|---|---|
| Coordination vs containment are separate decisions | OA#3 |
| Specify the environment the worker gets | OA#7 |
| Isolation must restrict real access | AIr#11, promoted from reference |
| Two checks before adding workers | BP#25 |
| **New:** sandboxing: filesystem and network isolation in Claude Code | Claude Code sandboxing docs (already cited) |
| **New:** prompt injection through untrusted content (web, MCP, files), and why approvals alone don't contain it | Anthropic security posts and docs |
| **New:** tabletop exercise: which boundary stops each failure? | new |

### M10: Measuring what works: evals (60 min)
Backbone: *Demystifying evals for AI agents* and *Automating eval design and hillclimbing*.
| Slide | From |
|---|---|
| Case, grader, trial | MW#3 |
| Acceptance cases | MW#4 |
| Grading methods | MW#5 (retire BP#19) |
| Repeated trials, plus pass@k vs pass^k formulas | MW#6 + MWr#3 (promoted) |
| What to record from a run | MW#7 |
| Annotated trace | MW#8 |
| Telemetry vs transcripts | MW#9 |
| Results worksheet | MW#10 |
| **Exercise (10 min):** grade two outputs + debrief | MW#11–12 |
| One metric for progress, one guardrail for regressions | BP#18 |
| Keep some cases out of prompt tuning | BP#20 |
| Change one thing (close) | MW#18 |
| *Reference:* configuration worksheet | MWr#2 |

### M11: Models, effort & where to run (30 min)
This collects the decision-making slides that are currently scattered or out of place.
| Slide | From |
|---|---|
| Cost per accepted task | AE#21 (the single kept copy; retire MW#13, BP#16, WS#36) |
| Escalate when the evidence says so | AE#22, merged with BP#15 |
| Change one effort setting at a time | BP#13 |
| "Build low, verify high" as a hypothesis | BP#14 |
| Choose the access route | CC#3 |
| Choose the authentication path | SP#19 |
| Active parameters ≠ RAM | MW#14 |
| Measure on your own hardware, plus static exercise | MW#15 + WS#39 |
| Local or hosted | MW#16 |
| *Reference:* tier choice, cost-per-task snapshot, plan and cloud-route worksheets | AIr#4, AIr#10, CCr#2–3 |

### Practice: Working Smarter workshop (half day)
Rebuild it as a facilitator deck of about 15–18 slides instead of 44. For each block, one recap slide links to the module, followed by that module's exercise slides:

| Block | Time | Exercises |
|---|---|---|
| Define & evaluate | 50 | M2 contract · M10 grading |
| Cost & context | 45 | M5 worked cost · M6 instruction variants |
| Break | 15 | |
| Coordinate & package | 55 | M8 ticket walkthrough · M6 verification skill |
| Tools & next experiment | 45 | M7 interface comparison · M11 hardware · M2 voice · closing worksheet (WS#43) |

If the workshop also has to work for people who haven't taken the course, generate a teaching appendix from the module slides; don't keep copies.

### Reference decks
Replace the nine reference decks with two kinds of material:
- **One "Landscape snapshot (dated)" deck:** the glossary, models, products, plans and stories from TBr and AIr.
- **A short appendix at the end of each module:** its worksheets, formulas and recipes, as listed above.

## What happens to each current deck

| Current deck | Becomes |
|---|---|
| TB AI Toolbox | Unchanged, as the separate non-technical track. Its last slide points to M1. |
| AI Intro | M1, as it is. |
| AE Agentic Engineering | Split across M2, M3, M5, M6, M8 and M11. Most of Parts I–II is built from it. |
| SP Subagents & Caching | M5 (caching), M8 (delegation) and M11 (authentication). |
| CC Cost & Context | M4, M5, M6 and M11. Retired as a deck. |
| OA Orchestrating Agents | M6 (skills), M7 (MCP/CLI), M8 (tickets) and M9 (containment). Retired. |
| MW Measuring What Works | M10, M11 (local models) and M2 (voice). Retired. |
| BP Best Practices | Spread across M2–M11, with each slide citing its claude.dev post. Retired. |
| WS Working Smarter | Rebuilt as an exercise-only practice deck. |

Overall this removes about 55 duplicated slide labels and their drifted copies. It needs roughly 12–14 new slides, nearly all in M4, M7, M8 and M9.

## Gaps worth filling from Anthropic sources

The course leans on Anthropic, but several of Anthropic's most-cited agent posts aren't used yet:

| Source | Goes into |
|---|---|
| *Building effective agents*: workflows vs agents, the five composable patterns | M8 |
| *Writing effective tools for agents*; *Code execution with MCP*; *Introducing advanced tool use* | M7 |
| *Effective context engineering for AI agents* (fuller treatment); *Effective harnesses for long-running agents* | M4 |
| *How we built our multi-agent research system* | M8 |
| Claude Code sandboxing docs; Anthropic's work on prompt-injection defenses | M9 |
| *Claude Code: best practices for agentic coding* | M2, M6 |

These are well-known Anthropic engineering posts. Check the current URLs and any newer 2026 follow-ups before citing them.

## Decisions for you

1. **What does "agent development" cover?** Today the course is about developing *with* coding agents. If it should also cover building agents yourself, add **M12 "Build your own agent" (60 min):** the tool-use loop on the Messages API, the Claude Agent SDK, a minimal MCP server, and evals for it. The pseudocode on SP#10 is already a seed for it.
2. **Do you still want standalone talks?** If you want to keep giving e.g. *Cost & Context* or *Best Practices* as one-offs, they should be playlists built from the module slides, not separate copies.
3. **Intro format:** one 60-minute session or two 30-minute halves.
4. **Voice input and HTML output:** I placed them in M2 as review aids. They could instead move to reference only.
