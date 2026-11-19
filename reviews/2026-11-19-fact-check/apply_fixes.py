"""Apply fact-check fixes to the module decks and the AI Toolbox decks.

Every edit is scoped to one slide (by data-slide-id) or to a whole file with an
expected count, and fails loudly if the old text is not found exactly.
Run from the repo root.
"""
import re, sys

files = {}
def load(f):
    if f not in files:
        files[f] = open(f, encoding="utf-8").read()
    return files[f]

log = []
def edit(f, sid, old, new, count=1):
    s = load(f)
    if sid:
        m = re.search(r'<section[^>]*data-slide-id="%s"[^>]*>.*?</section>' % re.escape(sid), s, re.S)
        if not m:
            sys.exit(f"slide {sid} not found in {f}")
        a, b = m.span()
    else:
        a, b = 0, len(s)
    seg = s[a:b]
    n = seg.count(old)
    if n != count:
        sys.exit(f"{f} [{sid}] expected {count}x, found {n}x: {old[:80]!r}")
    files[f] = s[:a] + seg.replace(old, new) + s[b:]
    log.append(f"{f} [{sid or '-'}] {old[:60]!r}")

M1A = "course-01a-what-an-agent-is.html"
M1B = "course-01b-guiding-an-agent.html"
M2 = "course-02-define-done.html"
M3 = "course-03-under-the-hood.html"
M4 = "course-04-context-engineering.html"
M5 = "course-05-cost-and-caching.html"
M6 = "course-06-make-it-repeatable.html"
M7 = "course-07-tools-and-mcp.html"
M8 = "course-08-delegation-and-orchestration.html"
M9 = "course-09-permissions-and-containment.html"
M10 = "course-10-measuring-what-works.html"
M11 = "course-11-models-and-where-to-run.html"
M12 = "course-12-build-your-own-agent.html"
SNAP = "course-landscape-snapshot.html"
TB = "ai-toolbox-ivory.html"
TBR = "ai-toolbox-reference-ivory.html"

# ---------- Module 1a ----------
edit(M1A, "what-one-turn-sends", "<span>claude — ~/invoice-app</span>", "<span>claude — ~/invoice-app · 200K window</span>")
edit(M1A, "what-one-turn-sends",
     "We define context and tokens here instead of asking the room to memorize a glossary.\">",
     "We define context and tokens here instead of asking the room to memorize a glossary. The panel is simplified: the real /context counts tool results and your message under Messages. It shows a 200K window to keep the grid readable; current Claude Code models run with a 1M window by default.\">")
edit(M1A, "thinking", "<h2>The model thinks before it answers</h2>", "<h2>The model can think before it acts</h2>")
edit(M1A, "thinking",
     "Visible thinking may be a summary. Judge the result and the checks, not how convincing the narration sounds.",
     "Visible thinking is a summary, never the raw reasoning. Judge the result and the checks, not the narration.")
edit(M1A, "the-agent-loop",
     "<li><b>Check:</b> stop when the task is verified, or ask when blocked.</li>",
     "<li><b>Check:</b> the model stops when done or blocked; you verify the result.</li>")

# ---------- Module 1b ----------
edit(M1B, "permissions", "Keep the default approval flow for the demo.",
     "For the demo, start in Manual mode (claude --permission-mode manual) so approvals are visible: since Claude Code v2.1.283 the built-in starting mode is auto, which skips routine prompts.")
edit(M1B, "mcp", '<h2>MCP = "USB-C for agents"</h2>', '<h2>MCP = "USB-C for AI apps"</h2>')
edit(M1B, "mcp", "MCP standardizes how a supported client discovers and calls tools exposed by a server.",
     "MCP standardizes how a client discovers and uses the tools, data and prompts a server exposes.")
edit(M1B, "mcp", "with MCP each connects once through a shared hub", "with MCP each side implements one shared protocol")
edit(M1B, "mcp", "posting results is a separate authorized action.\">",
     "posting results is a separate authorized action. The hub in the diagram is the shared protocol, not a broker: each app still opens one connection per server it uses.\">")
edit(M1B, "your-first-agent-task", "The following two slides are source references, not another recap.",
     "The slides that follow list sources; they are not another recap.")

# ---------- Module 2 ----------
html_post = re.search(r'href="(https://claude\.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html/?)"', load(M2)).group(1)
edit(M2, "useful-html-output", 'href="https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"', f'href="{html_post}"')
edit(M2, "a-bounded-task-contract", "passes, with new cases for:", "passes, including my new cases for:")

# ---------- Module 3 ----------
edit(M3, "reasoning-and-effort",
     "Reasoning effort is a dial: more steps can help, and they cost time and tokens. Compare the supported settings on the same acceptance cases.",
     "Effort is a dial: more steps can help, but they cost time and tokens. Claude returns at most a summary of them.")
edit(M3, "reasoning-and-effort",
     "Names of effort controls and treatment of reasoning tokens depend on provider and model.",
     "Names of effort controls depend on provider and model. Claude never returns the raw steps: you get a summary if you ask for one, nothing by default on Opus 5.5, and every thinking token is billed either way. Compare settings on the same acceptance cases.")
edit(M3, "anatomy-of-a-tool-call",
     '{<span class="tp">"type"</span>: <span class="ts">"tool_use"</span>, <span class="tp">"name"</span>: <span class="ts">"Bash"</span>,',
     '{<span class="tp">"type"</span>: <span class="ts">"tool_use"</span>, <span class="tp">"id"</span>: <span class="ts">"toolu_1"</span>, <span class="tp">"name"</span>: <span class="ts">"Bash"</span>,')
edit(M3, "anatomy-of-a-tool-call",
     '{<span class="tp">"type"</span>: <span class="ts">"tool_result"</span>, <span class="tp">"is_error"</span>',
     '{<span class="tp">"type"</span>: <span class="ts">"tool_result"</span>, <span class="tp">"tool_use_id"</span>: <span class="ts">"toolu_1"</span>, <span class="tp">"is_error"</span>')
edit(M3, "call-versus-agent",
     'context += <span class="tf">permitted_tool_results</span>(response)  <span class="tc"># loop again</span>',
     'context += [response] + <span class="tf">tool_results</span>(response)  <span class="tc"># denials as errors</span>')
edit(M3, "context-growth", "Repeated history is billed as input every time, unless it comes from the cache.",
     "Repeated history is billed as input every time; cache hits bill it at a fraction of the rate.")
edit(M3, "m03-close",
     "<li><b>Only supplied facts help</b><span>The model works from what is in this request (module 4).</span></li>",
     "<li><b>Supply project facts</b><span>Beyond its training, the model sees only this request (module 4).</span></li>")
edit(M3, "client-and-server", "your message, and every tool call and result.",
     "your message, and every model reply, tool call and result.")

# ---------- Module 4 ----------
edit(M4, "m04-close", "Put one rarely needed instruction behind a skill or file reference.",
     "Put one rarely needed instruction in a skill or a path-scoped rule.")
edit(M4, "m04-agenda", "Context engineering is Anthropic&#x27;s term for curating everything",
     "Context engineering, as Anthropic&#x27;s post uses the term, means curating everything")
edit(M4, "instruction-altitude", "that gets the outcome you want", "most likely to get the outcome you want", count=2)
edit(M4, "progress-notes", '<span class="tf">features.json</span>         ', '<span class="tf">feature_list.json</span>     ')
edit(M4, "progress-notes", '<span class="tc"># start the app and run the checks</span>', '<span class="tc"># starts the dev server so checks can run</span>')
edit(M4, "compaction", 'href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching">supporting documentation',
     'href="https://code.claude.com/docs/en/context-window#what-survives-compaction">supporting documentation')

# ---------- Module 5 ----------
edit(M5, "cache-block", "the short text displayed alone is below many model minimums.",
     "the short text displayed alone is below every model's minimum (512 tokens on Opus 5.5), so it would silently not cache.")
edit(M5, "cache-tradeoffs",
     "This replaces the blanket rule against mid-session model and tool changes. Cache invalidation is a cost to measure, not a veto on needed corrections.",
     "Cache invalidation is a cost to measure, not a veto on needed corrections. On Opus 5.5 you can correct a rule without a cache reset by appending a role: system message instead of editing the system prompt; a model switch always starts a fresh cache.")

# ---------- Module 6 ----------
edit(M6, "a-plugin",
     "published through a marketplace, which is just a git repo with a catalogue file. Teammates install it with one command and get updates when you bump the version.",
     "published through a marketplace, usually a git repo with a marketplace.json catalogue. Teammates install it with one command; a version bump reaches them when they update, or automatically if auto-update is on for that marketplace (off by default for team and third-party ones).")
edit(M6, "a-plugin",
     "Installing a plugin does not bypass permissions, but read what its hooks and MCP servers do before you install it.",
     "Permission rules and the sandbox cover Claude's tool calls, not plugin code: a plugin's hooks and MCP servers run with your user privileges, so read them before you install it.")
edit(M6, "a-skill", "Then the body and its scripts load.", "Then the body loads; scripts run without entering context.")
edit(M6, "a-skill", "When a task matches, Claude loads the body, and only then any scripts or references it points to.",
     "When a task matches, Claude loads the body; it reads reference files only as needed and runs scripts without loading their code.")
edit(M6, "reusable-prompts", "All four end up as text in the context window. They differ in who writes them and when they load.",
     "The first three are text in the context window; a plugin can also ship hooks and servers that run as code.")
edit(M6, "reusable-prompts", "the key point is that all four are just text that ends up in the context window",
     "the key point is that the first three are just text that ends up in the context window, while a plugin can also ship code the harness runs")
edit(M6, "claude-md", "Other harnesses use AGENTS.md for the same idea, and Claude Code can read that too.",
     "Other harnesses use AGENTS.md for the same idea; Claude Code reads it when there is no CLAUDE.md, or you can import it with @AGENTS.md.")
edit(M6, "memory-md", "<span>~/.claude/projects/invoice-app/memory/</span>", "<span>~/.claude/projects/&lt;project&gt;/memory/</span>")
edit(M6, "memory-md", "The first 200 lines of the index load", "The first 200 lines (or 25KB) of the index load")
edit(M6, "instruction-audit", 'href="https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"',
     'href="https://code.claude.com/docs/en/memory"')
edit(M6, "advice-vs-enforcement",
     "Move a rule into a hook or a permission only when breaking it must be impossible, not just unlikely.",
     "Promote a rule to a deny rule or a blocking hook (PreToolUse, exit 2) only when it must not be broken.")
edit(M6, "advice-vs-enforcement",
     "Promote a rule to a hook or a permission only when breaking it must be impossible, not just unlikely.",
     "Promote a rule to a deny rule or a blocking hook only when it must not be broken. A blocking hook runs before the tool (PreToolUse) and exits with code 2; a hook after an edit can only report, because the edit has already happened. For a hard boundary around commands, add the sandbox.")

# ---------- Module 7 ----------
edit(M7, "load-tools-on-demand", "~77K → ~8.7K tokens of definitions", "~77K → ~8.7K tokens of context before work")
edit(M7, "load-tools-on-demand", "Servers appear as code; data is filtered before it reaches the model",
     "Servers appear as code files; the agent reads only the tools it needs")
edit(M7, "load-tools-on-demand", "about 77 thousand tokens of definitions fell to about 8.7 thousand",
     "context used before any work fell from about 77 thousand tokens to about 8.7 thousand")
edit(M7, "load-tools-on-demand", "presents servers as code APIs, so the agent filters data in code: one example",
     "presents servers as code files, so the agent reads only the tool definitions it needs and can filter data in code: one example")
edit(M7, "tool-responses", "Claude Code caps a tool response at 25,000 tokens.", "Claude Code’s default MCP output limit is 25,000 tokens.")
edit(M7, "tool-responses", "Anthropic notes that Claude Code restricts a tool response to 25,000 tokens by default.",
     "Anthropic noted that Claude Code restricts tool responses to 25,000 tokens by default; today that is the default MCP output limit, and larger results are saved to a file.")
edit(M7, "mcp-and-cli", "Tools exposed through a client/server protocol, with structured inputs and supported authentication paths.",
     "Tools, resources and prompts over a client/server protocol, with structured inputs and auth support.")

# ---------- Module 8 ----------
edit(M8, "multi-agent-cost", "<td>Performance variance explained by token usage</td>", "<td>BrowseComp variance explained by token usage</td>")
edit(M8, "multi-agent-cost", "In their research evaluation, token usage alone explained 80 percent",
     "On the BrowseComp benchmark, token usage alone explained 80 percent")
edit(M8, "multi-agent-cost", "A lead agent with subagents outperformed a single agent by 90.2 percent on their internal research eval.",
     "On their internal research eval, an Opus 4 lead with Sonnet 4 subagents outperformed single-agent Opus 4 by 90.2 percent (June 2025).")
edit(M8, "workflows",
     "Use the existing workflow diagram with role labels rather than brand tiers. Each stage needs explicit inputs; a fresh context is optional, not automatic. The retry edge is bounded at three repair attempts.",
     "Each stage needs explicit inputs: pass each helper what it needs. The loop is bounded at three attempts, the first build plus two repairs.")
edit(M8, "parallel-work",
     "Other architectures may allow direct helper messaging or shared state. Define that coordination explicitly rather than claiming all helpers are mutually invisible.",
     "Helpers are not always mutually invisible: in Claude Code agent teams, teammates share a task list and message each other directly. When helpers coordinate, define how explicitly.")
edit(M8, "five-patterns", "Patterns compose: most real setups combine two or three of them.", "Patterns compose: shape and combine them to fit the task.")
edit(M8, "five-patterns", "Real setups usually combine two or three of these.", "Anthropic presents them as building blocks to combine, not a menu.")

# ---------- Module 9 ----------
edit(M9, "sandboxing", "Through a proxy that allows listed domains only; the list starts empty.",
     "Through a proxy; allowed domains start empty, and your permission mode decides other hosts.")
edit(M9, "sandboxing", "Network traffic goes through a proxy that checks hosts against allowed domains, which start empty.",
     "Network traffic goes through a proxy that checks hosts against allowed domains, which start empty. Other hosts follow your permission mode, a prompt in Manual mode, unless you set strictAllowlist to refuse them.")
edit(M9, "boundary-exercise", "One: a deny rule or hook on tests/, plus an acceptance check",
     "One: an Edit deny rule on tests/ with the sandbox on, so scripts cannot write there either, plus an acceptance check")
edit(M9, "boundary-exercise", "Two: network sandboxing with no route to unknown hosts, and no secrets in the environment",
     "Two: a sandbox whose allowlist refuses unknown hosts (strictAllowlist), and no secrets in the environment")
edit(M9, "boundary-layers", "<td>Permissions and approvals</td>", "<td>Permissions, approvals, auto mode</td>")

# ---------- Module 10 ----------
hill = re.search(r'href="(https://claude\.dev/blog/automating-eval-design-and-hillclimbing/?)"', load(M10)).group(1)
edit(M10, "avoid-overfitting",
     'Applied example · <a href="https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents">supporting documentation</a>',
     f'Source: <a href="{hill}">Automating eval design and hillclimbing</a>')

# ---------- Module 11 ----------
edit(M11, "routing-and-escalation", "There is no universal “effort first” ladder. Re-evaluate defaults when the task or model changes.",
     "Anthropic’s guides try more effort before a bigger model; confirm that order on your own checks.")
edit(M11, "cost-per-accepted-task",
     "Remove the old benchmark collage and the arithmetic implying that five times cheaper tokens become dearer merely by using three times as many. Separate success rate from spend per successful attempt so failed runs do not disappear from the comparison.",
     "Report success rate and total spend divided by accepted tasks, so failed runs stay in the cost. Cheaper tokens can still lose if retries multiply the work; measure the whole task.")
edit(M11, "build-and-verify", "describes the author’s workflow and experiments.", "describes its author’s own workflow and experiments.")
edit(M11, "choose-authentication", "Documentation checked 3 October 2026.", "Documentation checked 18 November 2026.")

# ---------- Module 12 ----------
edit(M12, "mcp-server", '<span class="tk">from</span> mcp.server.fastmcp <span class="tk">import</span> FastMCP',
     '<span class="tk">from</span> mcp.server.mcpserver <span class="tk">import</span> MCPServer')
edit(M12, "mcp-server", 'mcp = <span class="tf">FastMCP</span>(', 'mcp = <span class="tf">MCPServer</span>(')
edit(M12, "mcp-server", "With the Python MCP SDK, FastMCP builds the schema",
     "With the Python MCP SDK version 2, MCPServer (called FastMCP before version 2) builds the schema")
edit(M12, "agent-sdk-query",
     '<span class="l"><span class="tk">from</span> claude_agent_sdk <span class="tk">import</span> query, ClaudeAgentOptions, ResultMessage</span>\n        <span class="l"></span>\n',
     '<span class="l"><span class="tk">import</span> asyncio</span>\n        <span class="l"><span class="tk">from</span> claude_agent_sdk <span class="tk">import</span> query, ClaudeAgentOptions, ResultMessage</span>\n')
edit(M12, "agent-sdk-query",
     '<span class="l hl"><span class="tk">async for</span> message <span class="tk">in</span> <span class="tf">query</span>(prompt=<span class="ts">"Fix the zero-VAT export bug"</span>, options=options):</span>\n'
     '        <span class="l">    <span class="tk">if</span> <span class="tf">isinstance</span>(message, ResultMessage):</span>\n'
     '        <span class="l">        <span class="tf">print</span>(message.subtype, message.num_turns, message.total_cost_usd)</span>\n',
     '<span class="l"><span class="tk">async def</span> <span class="tf">main</span>():</span>\n'
     '        <span class="l hl">    <span class="tk">async for</span> msg <span class="tk">in</span> <span class="tf">query</span>(prompt=<span class="ts">"Fix the zero-VAT export bug"</span>, options=options):</span>\n'
     '        <span class="l">        <span class="tk">if</span> <span class="tf">isinstance</span>(msg, ResultMessage):</span>\n'
     '        <span class="l">            <span class="tf">print</span>(msg.subtype, msg.num_turns, msg.total_cost_usd)</span>\n'
     '        <span class="l">asyncio.<span class="tf">run</span>(<span class="tf">main</span>())</span>\n')
edit(M12, "agent-sdk-query", "The final ResultMessage reports the outcome subtype, the number of turns and the cost in dollars.",
     "The final ResultMessage reports the outcome subtype, the number of turns and an estimated cost in dollars, computed client-side, not a billing record.")
edit(M12, "sdk-custom-tool",
     '<span class="l"><span class="tk">from</span> claude_agent_sdk <span class="tk">import</span> tool, create_sdk_mcp_server, ClaudeAgentOptions</span>\n        <span class="l"></span>\n',
     '<span class="l"><span class="tk">import</span> json</span>\n        <span class="l"><span class="tk">from</span> claude_agent_sdk <span class="tk">import</span> tool, create_sdk_mcp_server, ClaudeAgentOptions</span>\n        <span class="l"></span>\n')
edit(M12, "stop-reasons", "<td>Stop, and don’t run that turn’s tools</td>",
     "<td>Don’t run its tools; read <code>stop_details</code>, retry on a fallback model</td>")
edit(M12, "stop-reasons",
     "<tr><td><code>pause_turn</code></td>",
     "<tr><td><code>model_context_window_exceeded</code></td><td>The context is full: treat the output as truncated</td></tr>\n        <tr><td><code>pause_turn</code></td>")
edit(M12, "stop-reasons", "refusal: a safety classifier declined; stop and do not run that turn's tools.",
     "model_context_window_exceeded: the response filled the context window; treat it as truncated, then compact or stop. refusal: a safety classifier declined; do not run that turn's tools, read stop_details and retry on a fallback model (on Opus 5.5, the server-side fallbacks parameter). stop_sequence appears only if you set stop sequences.")
edit(M12, "own-agent-evals", "reports <code>num_turns</code> and <code>total_cost_usd</code> for each run.",
     "reports <code>num_turns</code> and an estimated <code>total_cost_usd</code> for each run.")
edit(M12, "tool-runner", "the Python and TypeScript SDKs include a tool runner, currently in beta.",
     "the official SDKs include a tool runner, currently in beta.")

# ---------- Landscape snapshot ----------
edit(SNAP, "snap-title", '<span class="lab">Revised</span>November 2026', '<span class="lab">Snapshot</span>September 2026')
edit(SNAP, "glossary", "A chunk of text ≈ ¾ of a word", "A chunk of text, roughly ½–¾ of a word")

# ---------- AI Toolbox (main and reference) ----------
for f in (TB, TBR):
    edit(f, None, "<h3>The five stories</h3>", "<h3>The stories</h3>")
    edit(f, None, "Project Vend (phases 1 &amp; 2)", "Project Vend (phase 2, with recap)")
    edit(f, None, "DeepMind — official IMO gold<", "DeepMind — IMO gold-medal standard<")
    edit(f, None, "The Super Bowl campaign &amp; results<", "The Super Bowl campaign (launch)<")
edit(TBR, None, "A chunk of text ≈ ¾ of a word.", "A chunk of text, roughly ½–¾ of a word.")

for f, s in files.items():
    open(f, "w", encoding="utf-8").write(s)
print(f"{len(log)} edits in {len(files)} files")
