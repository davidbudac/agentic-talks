# Fact-check, November 2026

Checked on 18–19 November 2026 against the course as restructured on branch
`course-restructure` (commit `b7cf616`).

## Scope and method

- **Covered:** all 14 course decks (`course-*.html`, 228 slides), which hold every
  slide of the generated Ivory talks and the workshop. Also covered: the separate AI
  Toolbox track (`ai-toolbox-ivory.html`, 31 slides) and its reference deck (22
  slides). Speaker notes were checked as well as slide text.
- **Not covered:** the two decks another session is writing on `main`
  (`skill-sets-ivory.html`, `mcp-webmcp-ivory.html`).
- **Reviewers:** nine reviewers each took two related modules, or one snapshot deck.
- **What they checked, slide by slide:**
  - Anthropic product facts, API names and parameters, prices and dates;
  - whether each cited source says what the slide says;
  - every worked number, recomputed;
  - every code snippet, against the current SDK, API and CLI;
  - each technical explanation;
  - claims that have gone out of date since they were written.
- **Sources** were Anthropic's docs (platform.claude.com, code.claude.com), Anthropic's
  engineering blog and news, claude.dev, vendors' own pages, and the original papers.
  Reviewers were told not to mark anything wrong from memory, only against a fetched
  source.
- **My own checks:** I re-checked the high-impact findings against the primary source
  before changing a slide:
  - the MCP Python SDK release history and the v2 migration guide on PyPI;
  - Claude Code's docs on permission modes, plugin security, sandboxing, model
    configuration, hooks, memory, MCP and agent teams;
  - the Anthropic posts on tool search, code execution with MCP, the multi-agent
    research system and long-running harnesses;
  - the Agent SDK cost-tracking docs.
- **Links:** all 104 external links were requested by script (`link-check.txt`). None
  is broken. Six pages answer 403 to an automated client (the OpenAI pages and
  gamma.app); reviewers fetched the OpenAI ones and they exist.
- **Raw reports:** each reviewer's report, including the claims they found correct, is
  in `reviewer-reports/`.

## Overall

The course is largely accurate. Every worked number re-computes, including:
- the Opus 5.5 cache bill;
- the cache break-even counts;
- pass@k and pass^k;
- the VAT cases;
- the context-growth bars;
- the local-model memory figures.

The problems cluster in five places:

1. **Module 12 code that would not run as written.** The MCP Python SDK 2.x (July 2026)
   removed `mcp.server.fastmcp`. The Agent SDK example used `async for` at module level.
   The custom-tool example was missing `import json`.
2. **Claude Code behaviour that changed after the slides were written:**
   - auto mode is now the built-in starting permission mode (v2.1.283);
   - current models run with a 1M window by default;
   - the sandbox prompts for unlisted hosts rather than refusing them, unless
     `strictAllowlist` is set;
   - plugin code runs outside permission rules.
3. **Correct figures attached to the wrong thing:**
   - Tool search: ~77K → ~8.7K is total context, not tool definitions.
   - Code execution with MCP: the 150K → 2K saving comes from loading only the tool
     definitions the task needs, not from filtering data.
   - The research-agent post: the 80% and 95% variance figures come from BrowseComp;
     the 90.2% is from Anthropic's internal research eval.
4. **A few "supporting documentation" links that point at a post which does not make
   the point.**
5. **The two dated snapshot decks are out of date** (see "Needs your decision").

## Fixed in this pass

The edits are in the module decks and the toolbox decks, and the talks were rebuilt
(`python3 course/build.py`). There were 89 edits in 16 files, each scoped to one slide. `apply_fixes.py` holds 88 of
them; it fails if run again, by design. The 89th compacted the Agent SDK snippet
afterwards so it fits the slide. The module 12 snippets were extracted and compiled,
and their imports were resolved against `mcp` 2.3.0, `claude-agent-sdk` 0.2.184 and
`anthropic` 2.10.0. The layout checker passes on every edited deck except the three
overflows already in the original decks.

| Module · slide | Problem | Fix | Source |
|---|---|---|---|
| 1a `what-one-turn-sends` | `/context` mock shows a 200K window; current models default to 1M, and the real output counts tool results under Messages | Window labelled "200K window"; notes explain both simplifications | code.claude.com/docs/en/model-config |
| 1a `thinking` | "Thinks before it answers"; "visible thinking may be a summary" | "Can think before it acts"; "visible thinking is a summary, never the raw reasoning" | platform.claude.com …/thinking |
| 1a `the-agent-loop` | "Check: stop when the task is verified" conflates the model's stop with verification | "The model stops when done or blocked; you verify the result" | tool-use docs |
| 1b `permissions` (notes) | "Keep the default approval flow": the default is now auto mode, which shows no routine prompts | Start the demo with `claude --permission-mode manual` | code.claude.com/docs/en/permission-modes |
| 1b `mcp` | MCP described as tools only; "USB-C for agents"; diagram reads as a broker | Tools, data and prompts; "USB-C for AI apps" (the official analogy); notes: protocol, not hub | modelcontextprotocol.io |
| 2 `useful-html-output` | Linked the context-engineering post, which never discusses HTML output | Links the claude.dev HTML post already on the sources slide | claude.dev blog |
| 2 `a-bounded-task-contract` | "Don't touch tests/" plus "passes, with new cases": contradictory | "passes, including my new cases" | — |
| 3 `reasoning-and-effort` | Implied the reasoning steps are visible | Claude returns at most a summary; on Opus 5.5 nothing by default; thinking is billed either way | thinking docs |
| 3 `anatomy-of-a-tool-call` | "As the API sees it" but no `id` / `tool_use_id` | Ids added | tool-use docs |
| 3 `call-versus-agent` | Loop dropped the assistant turn and denied calls | `context += [response] + tool_results(response)  # denials as errors` | tool-use docs |
| 3 `context-growth`, `m03-close`, `client-and-server` | Cache hits still bill; the model also uses training; model replies are resent too | Wording fixed | prompt-caching docs |
| 4 `m04-close` | "Behind a … file reference": `@` imports load with CLAUDE.md and save nothing | "In a skill or a path-scoped rule" | code.claude.com/docs/en/memory |
| 4 `progress-notes` | `features.json`; init.sh "runs the checks" | `feature_list.json`; init.sh starts the dev server | effective-harnesses post |
| 4 `instruction-altitude`, `m04-agenda` | Overstated paraphrase; "Anthropic's term" | "most likely to get the outcome"; "as Anthropic's post uses the term" | context-engineering post |
| 4 `compaction` | Linked the caching page, which does not mention compaction | Links "What survives compaction" | code.claude.com/docs/en/context-window |
| 5 `cache-block`, `cache-tradeoffs` (notes) | "Below many minimums"; no cache-safe correction path | "Below every model's minimum (512 on Opus 5.5)"; mid-conversation system message keeps the cache | prompt-caching docs |
| 6 `a-plugin` (notes) | **"Installing a plugin does not bypass permissions"**: plugin hooks and servers run with your user privileges, outside permission rules and the sandbox | Rewritten; auto-update is off by default for team marketplaces | code.claude.com/docs/en/plugins/security, plugins/install |
| 6 `a-skill` | "Then the body and its scripts load": scripts are executed, not loaded | "Scripts run without entering context" | Agent Skills post, skills docs |
| 6 `advice-vs-enforcement` | A post-edit hook cannot make a rule "impossible" | Deny rule or a blocking `PreToolUse` hook (exit 2); sandbox for a hard boundary | code.claude.com/docs/en/hooks, permissions |
| 6 `reusable-prompts` | "All four end up as text": plugins also ship code | First three are text; plugins can ship code | plugins/security |
| 6 `claude-md`, `memory-md`, `instruction-audit` | AGENTS.md is read only when no CLAUDE.md exists; memory path is per project, limit 200 lines or 25KB; link didn't cover conflicting rules | Fixed; link to memory docs | memory docs |
| 7 `load-tools-on-demand` | ~77K → ~8.7K labelled "of definitions"; 150K → 2K credited to data filtering | "Of context before work"; "reads only the tools it needs" | advanced-tool-use and code-execution-with-mcp posts |
| 7 `tool-responses`, `mcp-and-cli` | 25,000 tokens is now the default MCP output limit, with overflow saved to a file; MCP is more than tools | Updated | code.claude.com/docs/en/mcp |
| 8 `multi-agent-cost` | 80% / 95% presented as the research eval; they are BrowseComp | Labelled BrowseComp; the 90.2% attributed to the internal eval | multi-agent-research-system post |
| 8 `five-patterns` | "Most real setups combine two or three": not in the post | "Shape and combine them to fit the task" | building-effective-agents post |
| 8 `workflows`, `parallel-work` (notes) | "Three repair attempts" (the code allows two repairs); helpers "invisible" (agent teams message each other) | Fixed; editing remark removed | code, agent-teams docs |
| 9 `sandboxing` | "Allows listed domains only": other hosts follow the permission mode unless `strictAllowlist` is set | Fixed slide and notes | code.claude.com/docs/en/sandboxing |
| 9 `boundary-exercise` (notes) | A deny rule alone doesn't stop scripts; "no route to unknown hosts" needs `strictAllowlist` | Fixed | sandboxing, permissions docs |
| 9 `boundary-layers` | No auto-mode classifier row | "Permissions, approvals, auto mode" | how-we-contain-claude post |
| 10 `avoid-overfitting` | Cited Demystifying evals, which never covers held-out cases | Cites "Automating eval design and hillclimbing" (claude.dev) | that post |
| 11 `routing-and-escalation` | "No universal effort-first ladder" reads as contradicting Anthropic's guidance | "Anthropic's guides try more effort before a bigger model; confirm on your own checks" | claude.dev "What a task costs on Opus 5.5" |
| 11 `cost-per-accepted-task`, `build-and-verify`, `choose-authentication` | "Spend per successful attempt" drops failed runs; "the author's" was ambiguous; check date was stale | Fixed; editing remark removed; "checked 18 November 2026" | — |
| 12 `mcp-server` | **`from mcp.server.fastmcp import FastMCP` fails on `mcp` 2.x** (`pip install mcp` gives 2.3.0) | `from mcp.server.mcpserver import MCPServer` | PyPI, py.sdk.modelcontextprotocol.io/v2/migration |
| 12 `agent-sdk-query` | **`async for` at module level is a SyntaxError** | Wrapped in `async def main()` + `asyncio.run(main())` | Agent SDK docs |
| 12 `sdk-custom-tool` | **`json.dumps` without `import json`** (fails silently: the SDK reports it to Claude as a tool error) | `import json` | — |
| 12 `stop-reasons` | No `model_context_window_exceeded` row; refusal advice lacked the fallback | Row added; "read `stop_details`, retry on a fallback model" | handling-stop-reasons docs |
| 12 `agent-sdk-query`, `own-agent-evals`, `tool-runner` | `total_cost_usd` is a client-side estimate; the tool runner is in every official SDK | Fixed | agent-sdk/cost-tracking, API reference |
| Snapshot `snap-title`, `glossary` | Title said "Revised November 2026" over September content; "token ≈ ¾ word" (current Claude tokenizer: ~0.55) | "Snapshot September 2026"; "roughly ½–¾ of a word" | models overview |
| Toolbox, both decks: sources | "Five stories" above seven links; "official IMO gold" (it was a gold-medal-standard score); Project Vend link covers phase 2; CNBC piece predates the game | Labels corrected | DeepMind post, CNBC |

## Needs your decision

### 1. Refresh the landscape snapshot, or keep it as a September record?

`course-landscape-snapshot.html` is accurate for 22–27 September 2026. These items have
changed since:

- **Models.** Anthropic now has Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5; the
  Anthropic side is confirmed in the API reference. The reviewer also reports that
  OpenAI moved on to GPT‑6.2 Astra and Sol, and Google to Gemini 4 (Argon, Carbon,
  Hydrogen).
- **ARC-AGI-3.** "GPT-6 Astra scores 63%, twice the next-best model" no longer holds.
  The reviewer reports Fable 5.2 leading at 81%.
- **Subscriptions.** Claude Max 20× is now **Ultra** at $200. ChatGPT Pro is now
  Pro 100 / 200 / 500.
- **Sources.** The "96% SWE-bench Verified — Opus 5" figure is right, but the linked
  news post doesn't contain it (it's in the Opus 5 system card). The tile also sits under
  a table headed by Opus 5.5.

I relabelled the title as a September 2026 snapshot so it no longer claims to be
current. Refreshing it would take one web pass over the vendors' pages.

### 2. The AI Toolbox reference deck has errors at its own July 2026 date

These come from the reviewer's Wayback Machine reads; I could not re-confirm them,
because the archived pricing pages render client-side:

- **Perplexity Pro:** "20 deep-research runs a day"; the July page reportedly says up to
  20 a month. This is the most serious.
- **Claude's free tier** was not "chat only": it had search, files and connectors.
- **Other vendor prices:**
  - Copy.ai had no $249 "Agents" tier.
  - Jasper had no $39 plan.
  - Beautiful.ai's $40 is the team price, not the entry price.
  - Zapier MCP listed 9,000+ apps.
- **Microsoft Office:** "Office agents run on Anthropic's models" holds only for
  Copilot's file-creation agents.
- **Smaller items:**
  - Google Sheets `=AI` generates about 350 cells per run, not 1,000 rows.
  - Udio settled with UMG and Warner; Sony is still suing.
- **Missing slides:** five slides point to slides that aren't in this deck ("next
  slide", "two slides on").
- **Since July:** model lineups, ChatGPT and Claude plan ladders, Synthesia
  prices and Cowork's packaging have changed.

The fixes, with proposed text, are in `reviewer-reports/toolbox-reference.md`.

### 3. AI Toolbox main deck

- Slide 24 says the Super Bowl campaign "used human performers and a conventional
  production team". The cited CNBC article doesn't say that. Trade coverage (DesignRush,
  Muse by Clios) reportedly credits the agency Mother and the director Jeff Low; a
  source still needs adding.
- Slide 11 calls Cowork a product; claude.com now says Cowork is being folded into
  Claude.

### 4. Editing remarks in speaker notes

Around forty notes still describe the October revision instead of the slide. A pattern
search flags 46, some of them borderline. Examples:
- "This replaces the empty recorded-run placeholder";
- "The original called both failures spec bugs";
- "Removes the unverified Hlas note".

Read aloud, they refer to slides the audience never saw. I removed the ones that sat on
slides I was already fixing. The rest want rewriting as presenter notes.

### 5. Smaller points left as they were

- **1a:** the hook uses `pytest` and "expected 121.00, got 100.00", while the worked
  example and the 1b CLAUDE.md use `python -m unittest`. Pick one runner.
- **1a and 3:** "the history is resent every call" is true for Claude Code. The API now
  also has message threads (beta), where only new messages are sent but everything is
  still processed and billed.
- **2:** `human-decisions` and `real-verification` would be better sourced from the
  Claude Code best-practices page.
- **8:** `illustrative-helper-return` shows the UI string "2 Explore agents finished",
  which no reviewer could confirm.
- **9:** `cost-and-containment` links the sub-agents page as an applied example; the
  sandboxing page's scope section fits better.
- **Snapshot:**
  - the "~6 months" stat tile has no source;
  - HyperFrames installs in Claude Code as a plugin;
  - Higgsfield runs Veo and Kling rather than competing with them.
- **Layout:** the three slides that already overflowed in the original decks (AI#2,
  AI#10, SP#10) still do.

## What was checked and found correct

The reviewer reports list it slide by slide. Highlights:
- **Prompt caching:**
  - Opus 5.5 prices ($4 / $20, $5 and $8 cache writes, $0.20 reads);
  - TTL behaviour;
  - the order tools → system → messages;
  - lookback rules;
  - usage fields.
- **Evals:** pass@k and pass^k as defined in Demystifying evals.
- **Claude Code docs:**
  - subagent and fork behaviour;
  - the sandbox's file and credential scope;
  - the 84% prompt reduction;
  - CLAUDE.md loading;
  - skills layout.
- **Building effective agents:** the five patterns.
- **Writing tools for agents:** the 72- vs 206-token example.
- **The Agent SDK:**
  - `query`;
  - `ClaudeAgentOptions` fields;
  - the `@tool` / `create_sdk_mcp_server` API;
  - `mcp__<key>__<tool>` naming;
  - `claude mcp add` syntax.
- **The tool runner:** `@beta_tool`, `tool_runner(...)`, `until_done()`.
- **Toolbox stories:** the CFA, Big Sleep and espionage-campaign facts.
