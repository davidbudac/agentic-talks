#!/usr/bin/env python3
"""One-time migration: nine overlapping Ivory talks -> one sequenced course.

Reads the original decks from the baseline commit (not the working tree, because
the talks are regenerated afterwards), then writes:

  course-*.html          module decks at the repo root (the canonical slide source)
  course/talks/*.html    playlist sources that rebuild the old talks from module slides

Every old slide must end up somewhere: in a module, as an alias of the canonical
copy it duplicated, or as a talk-local frame slide (title, agenda, close, sources).
The script stops if a slide is unaccounted for.

Run from anywhere:  python3 reviews/2026-11-18-course-structure/migration/migrate.py
Then:               python3 course/build.py
"""
import html
import pathlib
import re
import subprocess
import sys

BASE = "b45bb20"  # last commit before the restructure
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NEW_SLIDES = HERE / "new-slides"

DECKS = {
    "TB": "ai-toolbox", "AI": "agentic-ai", "AE": "agentic-engineering",
    "SP": "subagents-prompt-caching", "CC": "cost-and-context",
    "OA": "orchestrating-agents", "MW": "measuring-what-works",
    "BP": "best-practices", "WS": "working-smarter",
}

AUTHOR = '<a href="https://davidbudac.cz" target="_blank" rel="noopener">David&nbsp;Budáč</a>'
REVISED = "November 2026"


# ── reading the baseline decks ─────────────────────────────────────────────

def deck_file(code):
    ref = code.endswith("r") and code[:-1] in DECKS
    base = DECKS[code[:-1] if ref else code]
    return f"{base}{'-reference' if ref else ''}-ivory.html"


_cache = {}


def deck_source(code):
    if code not in _cache:
        _cache[code] = subprocess.run(
            ["git", "-C", str(ROOT), "show", f"{BASE}:{deck_file(code)}"],
            check=True, capture_output=True, text=True).stdout
    return _cache[code]


SECTION = re.compile(r"<section\b.*?</section>", re.S)


def slides(code):
    return [m.group(0) for m in SECTION.finditer(deck_source(code))
            if re.search(r'class="slide\b', m.group(0)[:600])]


def tag_end(sec):
    """Index of the '>' that closes the opening <section ...> tag (quote-aware)."""
    q = None
    for i, ch in enumerate(sec):
        if q:
            if ch == q:
                q = None
        elif ch in "\"'":
            q = ch
        elif ch == ">":
            return i
    raise ValueError("unterminated tag")


def attrs(tag):
    return re.findall(r'([\w-]+)="([^"]*)"', tag)


def attr(sec, name):
    m = re.search(rf'\b{name}="([^"]*)"', sec[:tag_end(sec) + 1])
    return m.group(1) if m else None


def slugify(label):
    s = html.unescape(label).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


# ── slide transforms ───────────────────────────────────────────────────────

GENERIC_CRUMB = re.compile(r"In practice|Back to the talk|Optional reference|Context reference|Skill reference|Publication reference|Reference")


def retag(sec, sid, origin, crumb=None, notes=None, edits=()):
    for old, new in edits:
        if old not in sec:
            sys.exit(f"edit not found in {origin}: {old!r}")
        sec = sec.replace(old, new)
    end = tag_end(sec)
    keep = {k: v for k, v in attrs(sec[:end + 1])}
    if notes is not None:
        keep["data-speaker-notes"] = html.escape(notes, quote=True)
    head = (f'<section data-slide-id="{sid}" data-origin="{origin}" class="{keep["class"]}" '
            f'data-label="{keep["data-label"]}" data-speaker-notes="{keep["data-speaker-notes"]}">')
    body = sec[end + 1:]
    cm = re.search(r'<span class="crumb">(.*?)</span>(?=<span class="snum">)', body, re.S)
    if crumb is not None:
        body = body[:cm.start(1)] + crumb + body[cm.end(1):]
    elif GENERIC_CRUMB.search(cm.group(1)):
        sys.exit(f"{origin} has a generic crumb {cm.group(1)!r}; give it a section crumb")
    # SVG ids must be unique once slides from different decks share a document
    for old in set(re.findall(r'\bid="([^"]+)"', body)):
        new = f"{sid}-{old}"
        body = (body.replace(f'id="{old}"', f'id="{new}"')
                    .replace(f"url(#{old})", f"url(#{new})")
                    .replace(f'href="#{old}"', f'href="#{new}"'))
    return head + body


def new_slides():
    out = {}
    for f in sorted(NEW_SLIDES.glob("*.html")):
        for m in SECTION.finditer(f.read_text()):
            sid = attr(m.group(0), "data-slide-id")
            if not sid or sid in out:
                sys.exit(f"{f.name}: missing or duplicate data-slide-id {sid!r}")
            out[sid] = m.group(0)
    return out


# ── frame slides ───────────────────────────────────────────────────────────

def esc(s):
    return html.escape(s, quote=True)


def frame_title(m):
    kicker = ("Agentic development · reference" if m["part"] == "reference"
              else f'Agentic development · part {m["part"]} · module {m["num"]}')
    return f'''<section data-slide-id="{m["key"]}-title" class="slide title-slide" data-label="Title" data-speaker-notes="{esc(m["title_notes"])}">
  <div class="slide-head"><span class="crumb">{kicker}</span><span class="snum"></span></div>
  <h1>{m["h1"]}</h1>
  <p class="sub">{m["sub"]}</p>
  <div class="meta">
    <div><span class="lab">Author</span>{AUTHOR}</div>
    <div><span class="lab">Revised</span>{REVISED}</div>
    <div><span class="lab">Length</span>{m["minutes"]} minutes</div>
  </div>
</section>'''


def rows(items):
    return "\n".join(f"      <li><b>{t}</b><span>{d}</span></li>" for t, d in items)


def frame_agenda(m):
    h2, items, note, notes = m["agenda"]
    return f'''<section data-slide-id="{m["key"]}-agenda" class="slide" data-label="Agenda" data-speaker-notes="{esc(notes)}">
  <div class="slide-head"><span class="crumb">Our route</span><span class="snum"></span></div>
  <h2>{h2}</h2>
  <div class="zone">
    <ol class="bul def wide">
{rows(items)}
    </ol>
  </div>
  <p class="note">{note}</p>
</section>'''


def next_link(m):
    nxt = m.get("next")
    if not nxt:
        return '<a href="new/">End of the course · back to the course overview</a>'
    n = MODULES_BY_KEY[nxt]
    return f'<a href="{n["file"]}">Next: module {n["num"]} · {html.escape(n["title"])}</a>'


def frame_close(m):
    h2, items, notes = m["close"]
    return f'''<section data-slide-id="{m["key"]}-close" class="slide" data-label="Close" data-speaker-notes="{esc(notes)}">
  <div class="slide-head"><span class="crumb">Take it back to work</span><span class="snum"></span></div>
  <h2>{h2}</h2>
  <div class="zone">
    <ol class="bul def wide">
{rows(items)}
    </ol>
  </div>
  <p class="note">{next_link(m)}</p>
</section>'''


def link(title, url):
    short = re.sub(r"^https?://(www\.)?", "", url).rstrip("/")
    if len(short) > 56:
        short = short[:55] + "…"
    return f'        <a href="{url}">{title}<span class="u">{short}</span></a>'


def frame_sources(m):
    (h1, l1), (h2, l2) = m["sources"]
    if len(l1) != len(l2) or not 3 <= len(l1) <= 5:
        sys.exit(f"{m['key']}: source columns need 3-5 links each, equal counts")
    cols = "\n".join(
        f'      <div class="linkcol">\n        <h3>{h}</h3>\n' + "\n".join(link(t, u) for t, u in ls) + "\n      </div>"
        for h, ls in ((h1, l1), (h2, l2)))
    note = m.get("sources_note", "Sources checked October–November 2026. Examples are illustrative unless attributed.")
    return f'''<section data-slide-id="{m["key"]}-sources" class="slide" data-label="Sources" data-speaker-notes="Leave the sources up for questions. The slides cite the specific post or documentation page they draw on; this list collects them, plus related further reading.">
  <div class="slide-head"><span class="crumb">Sources</span><span class="snum"></span></div>
  <h2>Sources and further reading</h2>
  <div class="zone">
    <div class="links">
{cols}
    </div>
  </div>
  <p class="note">{note} <a href="new/">Course overview</a>.</p>
</section>'''


# ── link catalogue (one place for URLs used on frame slides) ───────────────

L = {
    "models": ("Claude models overview", "https://platform.claude.com/docs/en/models/overview"),
    "pricing": ("Claude plans and pricing", "https://claude.com/pricing"),
    "thinking": ("Extended and adaptive thinking", "https://platform.claude.com/docs/en/build-with-claude/thinking"),
    "cot": ("Reasoning models don’t always say what they think", "https://www.anthropic.com/research/reasoning-models-dont-say-think"),
    "codex": ("OpenAI Codex", "https://openai.com/codex"),
    "codex-src": ("Codex CLI source", "https://github.com/openai/codex"),
    "ctx-eng": ("Effective context engineering for AI agents", "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"),
    "ctx-rot": ("Chroma · Context Rot", "https://www.trychroma.com/research/context-rot"),
    "lost-middle": ("Liu et al. · Lost in the Middle", "https://arxiv.org/abs/2307.03172"),
    "caching": ("Prompt caching", "https://platform.claude.com/docs/en/build-with-claude/prompt-caching"),
    "cc-memory": ("Claude Code · CLAUDE.md and auto memory", "https://code.claude.com/docs/en/memory"),
    "cc-subagents": ("Claude Code · subagents and forks", "https://code.claude.com/docs/en/sub-agents"),
    "cc-skills": ("Claude Code · skills", "https://code.claude.com/docs/en/skills"),
    "cc-hooks": ("Claude Code · hooks reference", "https://code.claude.com/docs/en/hooks"),
    "cc-plugins": ("Claude Code · plugins reference", "https://code.claude.com/docs/en/plugins-reference"),
    "cc-sandbox": ("Claude Code · sandboxing", "https://code.claude.com/docs/en/sandboxing"),
    "cc-monitoring": ("Claude Code · monitoring usage", "https://code.claude.com/docs/en/monitoring-usage"),
    "cc-best": ("Best practices for Claude Code", "https://code.claude.com/docs/en/best-practices"),
    "cc-legal": ("Claude Code · legal and compliance", "https://code.claude.com/docs/en/legal-and-compliance"),
    "agent-skills": ("Equipping agents with Agent Skills", "https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills"),
    "skills-repo": ("Anthropic skills repository", "https://github.com/anthropics/skills"),
    "mcp-intro": ("Introducing the Model Context Protocol", "https://www.anthropic.com/news/model-context-protocol"),
    "mcp": ("Model Context Protocol · spec and SDKs", "https://modelcontextprotocol.io"),
    "attention": ("Attention Is All You Need", "https://arxiv.org/abs/1706.03762"),
    "tx-explainer": ("Transformer Explainer", "https://poloclub.github.io/transformer-explainer/"),
    "llm-viz": ("LLM Visualization", "https://bbycroft.net/llm"),
    "tool-use": ("Claude API · tool use overview", "https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview"),
    "tool-search": ("Claude API · tool search tool", "https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool"),
    "compaction": ("Claude API · compaction", "https://platform.claude.com/docs/en/build-with-claude/compaction"),
    "memory-tool": ("Claude API · memory tool", "https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool"),
    "harnesses": ("Effective harnesses for long-running agents", "https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents"),
    "agent-memory": ("Further reading · The components of agent memory", "https://www.anthropic.com/research/components-of-agent-memory"),
    "evals": ("Demystifying evals for AI agents", "https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents"),
    "verification": ("Further reading · How the Claude Code team thinks about verification", "https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/"),
    "html-post": ("The unreasonable effectiveness of HTML", "https://claude.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html/"),
    "caching-post": ("Prompt caching is everything", "https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything/"),
    "task-cost": ("What a task costs on Opus 5.5", "https://claude.dev/blog/what-a-task-costs-on-opus-5-5/"),
    "skills-post": ("How we use skills", "https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/"),
    "ctx-rules": ("The new rules of context engineering", "https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/"),
    "tools-post": ("Writing effective tools for agents", "https://www.anthropic.com/engineering/writing-tools-for-agents"),
    "adv-tools": ("Introducing advanced tool use", "https://www.anthropic.com/engineering/advanced-tool-use"),
    "code-mcp": ("Code execution with MCP", "https://www.anthropic.com/engineering/code-execution-with-mcp"),
    "seeing": ("Seeing like an agent", "https://claude.dev/blog/seeing-like-an-agent/"),
    "effective-agents": ("Building effective agents", "https://www.anthropic.com/engineering/building-effective-agents"),
    "multi-agent": ("How we built our multi-agent research system", "https://www.anthropic.com/engineering/multi-agent-research-system"),
    "workflows-post": ("Dynamic workflows in Claude Code", "https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code/"),
    "c-compiler": ("Further reading · A C compiler from parallel Claudes", "https://www.anthropic.com/research/building-c-compiler"),
    "scaling-teams": ("Further reading · Safely scaling multi-agent teams", "https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/"),
    "managed": ("Further reading · Scaling Managed Agents", "https://www.anthropic.com/research/managed-agents"),
    "sandbox-post": ("Beyond permission prompts", "https://www.anthropic.com/engineering/claude-code-sandboxing"),
    "injection": ("Mitigating prompt injections in browser use", "https://www.anthropic.com/research/prompt-injection-defenses"),
    "auto-mode": ("Further reading · How we built Claude Code auto mode", "https://www.anthropic.com/research/claude-code-auto-mode"),
    "contain": ("Further reading · How we contain Claude across products", "https://www.anthropic.com/research/how-we-contain-claude"),
    "cloud-sessions": ("Further reading · Claude Code in the cloud", "https://claude.dev/blog/claude-code-in-the-cloud/"),
    "hillclimb": ("Automating eval design and hillclimbing", "https://claude.dev/blog/automating-eval-design-and-hillclimbing/"),
    "infra-noise": ("Further reading · Infrastructure noise in coding evals", "https://www.anthropic.com/research/infrastructure-noise"),
    "safety-evals": ("Further reading · Building strong safety evaluations", "https://www.anthropic.com/research/building-strong-safety-evaluations"),
    "effort-post": ("Spending your effort", "https://claude.dev/blog/spending-your-effort/"),
    "opus55": ("Getting the most out of Opus 5.5", "https://claude.dev/blog/getting-the-most-out-of-opus-5-5/"),
    "sdk-py": ("Agent SDK reference · Python", "https://code.claude.com/docs/en/agent-sdk/python"),
    "sdk-post": ("Building agents with the Claude Agent SDK", "https://claude.com/blog/building-agents-with-the-claude-agent-sdk"),
}


def src(*keys):
    return [L[k] for k in keys]


# ── the course ─────────────────────────────────────────────────────────────
# Slide entries: (deck, n, crumb_or_None, options) | "new:<id>" | "@agenda" | "@close" | "@sources"
# Every module starts with its title slide; "appendix" slides follow the sources slide.

def S(deck, n, crumb=None, **opt):
    return (deck, n, crumb, opt)


REF_LINK = re.compile(r'<a href="[a-z-]+-reference\.html">[^<]*</a>')

MODULES = [
    dict(key="m01a", num="1a", file="course-01a-what-an-agent-is.html", part="I", minutes=30,
         title="What an agent is", h1="What an<br>agent is",
         sub="The model, the harness, and the loop that turns a chat into work.",
         title_notes="Module 1a, thirty minutes, for developers new to agents. No prerequisites. One running example: an invoice total that is missing 21 percent VAT. A live demo is optional; the illustrative trace teaches the same sequence. Product and price details are in the dated landscape snapshot, not here.",
         agenda=("Understand the loop before you use it",
                 [("What runs where", "The model in the cloud, the harness on your machine."),
                  ("The loop", "Propose, run, observe, check: one lap at a time."),
                  ("Getting started", "Choose an interface and a way to pay.")],
                 "Module 1b continues with context, permissions, project rules and tools.",
                 "Twenty seconds. The outcome of 1a is a mental model: who chooses an action, who runs it, and how the result comes back."),
         close=("Watch one lap of the loop",
                [("Name the parts", "Find the model, the harness and the client in the tool you use."),
                 ("Read a trace", "Follow one tool call and its result in a transcript."),
                 ("Pick a surface", "Terminal, editor or app, with permissions you can see.")],
                "Close 1a with a concrete action. If 1b follows straight away, skip the questions here and take them at the end of 1b."),
         sources=(("Models and thinking", src("models", "thinking", "cot")),
                  ("Harnesses and plans", src("pricing", "codex", "codex-src"))),
         slides=[S("AI", 2, id="hook-one-line"), S("AI", 3), "@agenda",
                 S("AI", 5), S("AI", 6), S("AI", 7), S("AI", 8), S("AI", 9), S("AI", 10), S("AI", 11),
                 S("AI", 12, edits=[("Model and product lists are in the reference deck.", "Model and product lists are in the landscape snapshot.")]),
                 S("AI", 13, edits=[("Detailed historical plan tables are in the dated reference deck.", "Detailed historical plan tables are in the dated landscape snapshot.")]),
                 "@close", "@sources"],
         next="m01b"),

    dict(key="m01b", num="1b", file="course-01b-guiding-an-agent.html", part="I", minutes=30,
         title="Guiding an agent", h1="Guiding<br>an agent",
         sub="Context, permissions, project rules and tools for one bounded task.",
         title_notes="Module 1b, thirty minutes. Builds on 1a: the model proposes, the harness runs, the result returns as context. Same invoice example. This module touches each topic once at overview level; modules 4 to 9 go deeper on each.",
         agenda=("Guide one bounded task",
                 [("Recap from 1a", "The model proposes, the harness runs, the result returns as context."),
                  ("Context", "What enters the request, and how to keep it useful."),
                  ("Control", "Permissions, project rules and skills."),
                  ("Reach", "CLI, API and MCP access to the next fact.")],
                 "Same example: the invoice total is missing 21% VAT.",
                 "Use the first row as the recap of module 1a; do not re-teach the loop."),
         sources=(("Context and caching", src("ctx-eng", "ctx-rot", "lost-middle", "caching")),
                  ("Rules, skills and MCP", src("cc-memory", "cc-subagents", "agent-skills", "mcp-intro"))),
         slides=["@agenda", S("AI", 14), S("AI", 15), S("AI", 16), S("AI", 17), S("AI", 18), S("AI", 19),
                 S("AI", 20), S("AI", 21), S("AI", 22), S("AI", 23),
                 S("AI", 24, edits=[('<a href="agentic-ai-reference.html">Optional reference: terminology, products and historical pricing</a> · <a href="new/">All talks</a>',
                                     '<a href="course-02-define-done.html">Next: module 2 · Define done</a> · <a href="course-landscape-snapshot.html">Landscape snapshot</a>')]),
                 "@sources"],
         next="m02"),

    dict(key="m02", num="2", file="course-02-define-done.html", part="I", minutes=30,
         title="Define done", h1="Define<br>done",
         sub="Turn a request into a task with a finish line you can check.",
         title_notes="Module 2, thirty minutes. Builds on module 1. The most useful habit in the course: before handing work to an agent, write down what done means and which check proves it. Includes a five-minute exercise on the participants' own tasks.",
         agenda=("Give every task a finish line",
                 [("Write the finish line", "From a vague request to a task contract."),
                  ("Check what green proves", "Verifiers, failure controls and real evidence."),
                  ("Keep the decision", "Human review, and the input you give it.")],
                 "Invoice task: export net, VAT and gross, then verify the CSV.",
                 "Keep the agenda brief. The exercise after the contract slide is the centre of this module."),
         sources=(("Verification", src("cc-best", "evals", "verification")),
                  ("Review and failure modes", src("html-post", "cc-hooks", "harnesses"))),
         slides=[S("AE", 2, id="hook-finish-line"), "@agenda", S("AE", 9), S("AE", 10), S("AE", 11), S("AE", 12),
                 S("BP", 17, "Define done · evidence"), "new:contract-exercise",
                 S("BP", 23, "Review"), S("BP", 27, "Review"),
                 S("MW", 17, "Review · your own input"), S("WS", 42, "Exercise"),
                 S("AE", 31, id="m02-close", label="Close",
                   edits=[('<a href="agentic-engineering-reference.html">Optional reference: arithmetic, workflow sketch and skill publication</a>',
                           '<a href="course-03-under-the-hood.html">Next: module 3 · Under the hood</a>')]),
                 "@sources"],
         next="m03"),

    dict(key="m03", num="3", file="course-03-under-the-hood.html", part="I", minutes=30,
         title="Under the hood", h1="Under<br>the hood",
         sub="From next-token prediction to one request on the wire.",
         title_notes="Module 3, thirty minutes. Builds on modules 1 and 2. The mechanics that explain why context and cost behave the way they do in modules 4 and 5. No live run required.",
         agenda=("Follow one request through the machinery",
                 [("The predictor", "Tokens, attention and reasoning."),
                  ("The machinery", "Model, harness, client, and one tool call."),
                  ("The request", "Four model calls for one message, each resending the history.")],
                 "Same invoice task, now seen from the API.",
                 "Twenty seconds. The payoff is the last section: one message, many calls, the whole history every time."),
         close=("What this means in practice",
                [("History is resent", "Every call carries the conversation, so context is a cost (module 5)."),
                 ("Only supplied facts help", "The model works from what is in this request (module 4)."),
                 ("The model only proposes", "Permissions decide what runs (module 9).")],
                "Each row points forward to the module that turns the mechanism into a practice."),
         sources=(("Mechanisms", src("attention", "tx-explainer", "llm-viz")),
                  ("Claude API", src("tool-use", "thinking", "cot"))),
         slides=["@agenda", S("AE", 4), S("AE", 5),
                 S("AE", 6, edits=[("The point from slides 4 and 5:", "The point from the previous two slides:")]),
                 S("AE", 7), S("AE", 8), S("SP", 10, "The machinery · the loop in code"),
                 S("AE", 13), S("AE", 14), S("AE", 15), "@close", "@sources"],
         appendix=[S("AEr", 2, "Appendix · further exploration"), S("AEr", 4, "Appendix · worked arithmetic")],
         next="m04"),

    dict(key="m04", num="4", file="course-04-context-engineering.html", part="II", minutes=30,
         title="Context engineering", h1="Context<br>engineering",
         sub="Keep the facts the next decision needs, and nothing that buries them.",
         title_notes="Module 4, thirty minutes. Builds on module 3: the model sees only what is in the request. Backbone: Anthropic's Effective context engineering for AI agents and Effective harnesses for long-running agents.",
         agenda=("Curate what the model sees",
                 [("What goes in", "Instructions at the right altitude, useful context, the request."),
                  ("How it gets there", "Just-in-time retrieval and selective reading."),
                  ("Long tasks", "Reset, compaction, handoff and progress files.")],
                 "Same invoice task. No universal fill percentage: watch behavior.",
                 "Context engineering is Anthropic's term for curating everything that enters the window, not just the prompt."),
         close=("Trim one thing, keep the evidence",
                [("Inspect", "Look at what actually entered one request in your tool."),
                 ("Move", "Put one rarely needed instruction behind a skill or file reference."),
                 ("Hand off", "Write the task state before the next reset or compaction.")],
                "Ask each participant to pick one of the three for their next session."),
         sources=(("Anthropic engineering", src("ctx-eng", "harnesses", "agent-memory")),
                  ("Evidence and docs", src("ctx-rot", "lost-middle", "cc-memory"))),
         slides=["@agenda", "new:instruction-altitude", S("AE", 19, "Context · quality"),
                 S("CC", 8, "Context · the request"), "new:just-in-time-context",
                 S("CC", 13, "Context · retrieval"), S("CC", 11, "Context · continue or reset"),
                 S("BP", 12, "Context · compaction"), S("BP", 22, "Context · long tasks"),
                 "new:progress-notes", "@close", "@sources"],
         next="m05"),

    dict(key="m05", num="5", file="course-05-cost-and-caching.html", part="II", minutes=30,
         title="Cost & prompt caching", h1="Cost &amp;<br>caching",
         sub="Count each billing category, then reuse what you resend.",
         title_notes="Module 5, thirty minutes. Builds on module 3: every call resends the history. Worked numbers use Claude Opus 5.5 list prices; they are illustrative, not a measured bill.",
         agenda=("Count the work, then reuse it",
                 [("Count the work", "Billing categories and one worked bill."),
                  ("Reuse the prefix", "How prompt caching works and when it pays."),
                  ("Check it", "Lifetime, usage fields and fan-out.")],
                 "Same invoice session, priced request by request.",
                 "The first section is arithmetic, the second mechanism, the third verification."),
         close=("Measure one request, then one task",
                [("Read usage", "Separate uncached input, cache writes, cache reads and output."),
                 ("Stabilise the prefix", "Tools and instructions first; the question last."),
                 ("Count the whole task", "Retries and failed attempts included (module 11).")],
                "Ask the room to read the usage fields from one real request before the next module."),
         sources=(("Claude docs", src("caching", "cc-monitoring", "models")),
                  ("Anthropic blog", src("caching-post", "task-cost", "pricing"))),
         slides=["@agenda", S("SP", 3, "Cost · where the work happens"), S("AE", 16), S("CC", 5, "Cost · output"),
                 S("AE", 17),
                 S("SP", 12, notes="Keep the KV-cache animation as a conceptual example. Do not claim that harnesses never rewrite: compaction and corrections can be necessary. Cache behavior and pricing are provider specific. Break-even and cache lifetime follow on the next slides."),
                 S("SP", 13, "Caching · prefix"), S("SP", 15), S("SP", 16, "Caching · lifetime"),
                 S("SP", 17, "Caching · verify"), S("BP", 11, "Caching · tradeoffs"),
                 S("SP", 18, "Caching · fan-out"), "@close", "@sources"],
         appendix=[S("SPr", 2, "Appendix · cache block"), S("SPr", 3, "Appendix · breakpoints")],
         next="m06"),

    dict(key="m06", num="6", file="course-06-make-it-repeatable.html", part="II", minutes=60,
         title="Make it repeatable", h1="Make it<br>repeatable",
         sub="Instructions, memory, skills, hooks and plugins: write it once, check it, share it.",
         title_notes="Module 6, sixty minutes, with two ten-minute exercises. Builds on modules 2 and 4. Everything here ends up as text in the context window or code the harness runs; the difference is who writes it, when it loads and what it guarantees.",
         agenda=("Write it once, check it, share it",
                 [("Instructions", "CLAUDE.md, and trimming and auditing rules."),
                  ("Memory and skills", "Notes Claude keeps; procedures that load when needed."),
                  ("Hooks and plugins", "Enforce a check; share the toolkit.")],
                 "Two exercises: compare instruction variants, then write a verification skill.",
                 "Sixty minutes: roughly twenty per section including the exercises."),
         close=("Start with one repeatable improvement",
                [("Trim", "Remove one stale or conflicting instruction and rerun its cases."),
                 ("Save", "Turn the check you repeat into a small skill; test its trigger."),
                 ("Enforce", "Move one must-never rule into a hook or a permission.")],
                "Each action can be done in a single session and checked the same day."),
         sources=(("Claude Code docs", src("cc-memory", "cc-skills", "cc-hooks", "cc-plugins")),
                  ("Anthropic", src("agent-skills", "skills-post", "ctx-rules", "skills-repo"))),
         slides=["@agenda", S("AE", 26), S("AE", 27), S("BP", 3, "Repeatable · instructions"),
                 S("CC", 10, "Repeatable · instructions"), S("BP", 5, "Repeatable · instructions"),
                 S("CC", 14, "Exercise"), S("CC", 15, "Exercise"),
                 S("AE", 28), S("AE", 29), S("OA", 11, "Repeatable · skills"),
                 S("BP", 7, "Repeatable · skills"), S("BP", 8, "Repeatable · skills"),
                 S("OA", 13, "Exercise"), S("OA", 14, "Repeatable · skills"),
                 "new:advice-vs-enforcement", S("BP", 28, "Repeatable · hooks"),
                 S("AE", 30, edits=[("# the skill from the last slide", "# the invoice-check skill")]),
                 "@close", "@sources"],
         appendix=[S("AEr", 9, "Appendix · plugin publication"), S("AEr", 8, "Appendix · further skill systems"),
                   S("BPr", 2, "Appendix · commands")],
         next="m07"),

    dict(key="m07", num="7", file="course-07-tools-and-mcp.html", part="II", minutes=30,
         title="Tools & MCP", h1="Tools &amp;<br>MCP",
         sub="Design the tools the agent calls, and connect them without flooding the context.",
         title_notes="Module 7, thirty minutes. Builds on module 1b (CLI, API and MCP access) and module 3 (a tool call is generated output). Backbone: Anthropic's Writing effective tools for agents, Advanced tool use and Code execution with MCP.",
         agenda=("Give the agent tools worth calling",
                 [("Connect", "MCP and CLI, and what each one costs."),
                  ("Design", "Fewer tools, useful responses, gated actions."),
                  ("Scale and test", "Load definitions on demand; evaluate with real tasks.")],
                 "Same invoice task: read the ticket, look up the order, run the checks.",
                 "The middle section is where most of the gain is: tool design is prompt design."),
         close=("Improve one tool this week",
                [("Read", "Find one tool call in a transcript that failed or returned too much."),
                 ("Fix", "Rename it, trim the response or make the error actionable."),
                 ("Recheck", "Rerun the same task and compare calls, tokens and result.")],
                "This is the evaluation loop from the previous slide, at the scale of one tool."),
         sources=(("Anthropic engineering", src("tools-post", "adv-tools", "code-mcp", "seeing")),
                  ("Specs and docs", src("mcp", "mcp-intro", "tool-use", "tool-search"))),
         slides=["@agenda", S("OA", 15, "Tools · interfaces"), S("OA", 16, "Tools · cost"),
                 "new:choose-tools", "new:tool-responses", S("BP", 26, "Tools · design"),
                 "new:dedicated-tools", "new:load-tools-on-demand", "new:evaluate-tools",
                 S("OA", 17, "Exercise"), "@close", "@sources"],
         next="m08"),

    dict(key="m08", num="8", file="course-08-delegation-and-orchestration.html", part="III", minutes=60,
         title="Delegation & orchestration", h1="Delegation &amp;<br>orchestration",
         sub="Split the work, choose a pattern, and keep one owner for the result.",
         title_notes="Module 8, sixty minutes. Builds on modules 2, 4 and 5. Three sections: subagents, workflow patterns, and orchestrating tickets across workers. Backbone: Anthropic's Building effective agents and How we built our multi-agent research system.",
         agenda=("Split work without losing ownership",
                 [("Subagents", "Fresh or forked, a return contract, the economics."),
                  ("Patterns", "Workflows vs agents, five patterns, when multi-agent pays."),
                  ("Orchestration", "Tickets, ownership and review capacity.")],
                 "Same invoice change: investigate, implement, verify, review.",
                 "Roughly twenty minutes per section, including the ticket walkthrough."),
         sources=(("Anthropic engineering", src("effective-agents", "multi-agent", "workflows-post", "cc-subagents")),
                  ("Further reading", src("c-compiler", "scaling-teams", "managed", "harnesses"))),
         sources_note="Further-reading posts are listed by title; the slides cite only the posts named on them.",
         slides=["@agenda", S("SP", 4), S("SP", 5, "Subagents · lifecycle"), S("SP", 6, "Subagents · inheritance"),
                 S("SP", 7, "Subagents · return"), S("SP", 8, "Subagents · parallel"), S("SP", 11, "Subagents · trace"),
                 S("SP", 9, "Subagents · economics"), "new:workflows-vs-agents", "new:five-patterns",
                 S("AE", 23), S("AE", 24), S("AE", 25), "new:multi-agent-cost",
                 S("OA", 4, "Orchestration"), S("OA", 5, "Orchestration · tickets"), S("OA", 6, "Exercise"),
                 S("OA", 9, "Orchestration · review"),
                 S("OA", 18, "Take it back to work", id="m08-close", label="Close", replace_ref=True),
                 "@sources"],
         appendix=[S("AEr", 6, "Appendix · workflow sketch"), S("OAr", 2, "Appendix · orchestration tools")],
         next="m09"),

    dict(key="m09", num="9", file="course-09-permissions-and-containment.html", part="III", minutes=30,
         title="Permissions & containment", h1="Permissions &amp;<br>containment",
         sub="Decide what the agent may touch, and enforce it outside the prompt.",
         title_notes="Module 9, thirty minutes. Builds on module 1b (permissions) and module 8 (more workers, more unattended runs). Separates coordination from containment, walks the enforcement layers, and covers prompt injection. Ends with a tabletop exercise.",
         agenda=("Enforce boundaries outside the prompt",
                 [("Separate the decisions", "Coordination vs containment; the layers."),
                  ("Enforce", "Environment, sandbox and unattended runs."),
                  ("Untrusted input", "Prompt injection, and a tabletop exercise.")],
                 "A Git worktree separates edits. It is not a security boundary.",
                 "The note line is the misconception to correct early."),
         close=("Check one boundary before the next unattended run",
                [("List", "Which files, credentials and hosts can the agent reach today?"),
                 ("Remove", "Take away one credential or network route the task does not need."),
                 ("Test", "Try an action the boundary should stop, in a disposable copy.")],
                "Testing the boundary is the step people skip. A boundary you have not seen stop something is an assumption."),
         sources=(("Claude Code docs", src("cc-sandbox", "cc-hooks", "cc-best", "cloud-sessions")),
                  ("Anthropic", src("sandbox-post", "injection", "auto-mode", "contain"))),
         sources_note="Further-reading posts are listed by title; the slides cite only the posts named on them.",
         slides=["@agenda", S("OA", 3, "Containment"), "new:boundary-layers", S("OA", 7, "Containment · environment"),
                 "new:sandboxing", S("AIr", 11, "Containment · unattended runs",
                                     notes="Guidance for unattended runs. Never recommend bypass mode merely because work is in a separate folder or on CI. A project copy, worktree or CI runner limits what is shared only if its access is actually restricted."),
                 "new:prompt-injection", S("BP", 25, "Containment · scaling up"), "new:boundary-exercise",
                 "@close", "@sources"],
         next="m10"),

    dict(key="m10", num="10", file="course-10-measuring-what-works.html", part="III", minutes=60,
         title="Measuring what works", h1="Measuring<br>what works",
         sub="Compare outcomes, inspect failures, then change one thing.",
         title_notes="Module 10, sixty minutes, with a ten-minute grading exercise that needs no model account. Builds on module 2: acceptance cases become an evaluation. Backbone: Anthropic's Demystifying evals for AI agents.",
         agenda=("Evaluate one invoice-export task",
                 [("Define", "Case, grader, trial and acceptance cases."),
                  ("Observe", "Repeated trials, traces and telemetry."),
                  ("Decide", "Results worksheet, regression guardrails, held-out cases.")],
                 "You can complete the grading exercise without a model account.",
                 "The spoken path prioritises evaluation; model selection is module 11."),
         sources=(("Anthropic", src("evals", "hillclimb", "infra-noise")),
                  ("Docs and further reading", src("cc-monitoring", "tools-post", "safety-evals"))),
         sources_note="Further-reading posts are listed by title; the slides cite only the posts named on them.",
         slides=["@agenda", S("MW", 3, "Evals · anatomy"), S("MW", 4, "Evals · cases"), S("MW", 5, "Evals · graders"),
                 S("MW", 6, "Evals · trials"), S("MWr", 3, "Evals · trials"), S("MW", 7, "Evals · evidence"),
                 S("MW", 8, "Evals · evidence"), S("MW", 9, "Evals · evidence"), S("MW", 10, "Evals · results"),
                 S("MW", 11, "Exercise"), S("MW", 12, "Exercise"), S("BP", 18, "Evals · iteration"),
                 S("BP", 20, "Evals · iteration"),
                 S("MW", 18, "Take it back to work", id="m10-close", label="Close", replace_ref=True),
                 "@sources"],
         appendix=[S("MWr", 2, "Appendix · configuration")],
         next="m11"),

    dict(key="m11", num="11", file="course-11-models-and-where-to-run.html", part="III", minutes=30,
         title="Models, effort & where to run", h1="Models, effort<br>&amp; where to run",
         sub="Choose model, effort and access route from measured results, not price per token.",
         title_notes="Module 11, thirty minutes. Builds on module 10: cost per accepted task needs an acceptance bar. Collects the decisions about model, effort, access route and local versus hosted inference.",
         agenda=("Choose from evidence, not price per token",
                 [("Model and effort", "Cost per accepted task, escalation, effort comparisons."),
                  ("Access route", "Plans, API and authentication."),
                  ("Local or hosted", "Memory, hardware and the decision.")],
                 "Product and price snapshots live in the dated landscape snapshot.",
                 "Keep vendor tables out of the spoken path; the landscape snapshot has them."),
         close=("Change your default only with evidence",
                [("Measure", "Cost per accepted task on representative cases, failures included."),
                 ("Compare", "One setting at a time, with the same cases and budget."),
                 ("Decide", "Model, effort and route from constraints and results.")],
                "The last module, 12, shows how to build an agent of your own."),
         sources=(("Claude docs", src("models", "pricing", "cc-legal")),
                  ("Anthropic blog", src("effort-post", "opus55", "task-cost"))),
         slides=["@agenda", S("AE", 21), S("AE", 22), S("BP", 13, "Model choice · effort"),
                 S("BP", 14, "Model choice · effort"), S("CC", 3, "Where to run · access"),
                 S("SP", 19, "Where to run · access"), S("MW", 14, "Where to run · local"),
                 S("MW", 15, "Where to run · local", edits=[("required for this talk", "required for this module")]),
                 S("WS", 39, "Exercise"), S("MW", 16, "Where to run · local"), "@close", "@sources"],
         appendix=[S("CCr", 2, "Appendix · plans"), S("CCr", 3, "Appendix · cloud route")],
         next="m12"),

    dict(key="m12", num="12", file="course-12-build-your-own-agent.html", part="III", minutes=60,
         title="Build your own agent", h1="Build your<br>own agent",
         sub="From one API call with tools to an agent you run, check and contain.",
         title_notes="Module 12, sixty minutes, with a fifteen-minute exercise. Builds on everything before it, especially modules 3, 5, 9 and 10. Code is Python, checked against the Claude API reference and the Agent SDK documentation on 18 November 2026.",
         agenda=("From an API call to an agent you own",
                 [("Decide", "Should this be an agent, and which way to run it?"),
                  ("Messages API", "Tool definitions, the loop, stop reasons."),
                  ("Agent SDK and MCP", "Claude Code’s harness, with your tools."),
                  ("Run it well", "Caching, long runs, safety and evals.")],
                 "Same invoice task, now with an agent you write yourself.",
                 "Spend the most time on the loop slides; the rest builds on them."),
         close=("Build the smallest agent that passes the cases",
                [("Start", "The manual loop, or the Agent SDK with one tool."),
                 ("Bound", "A turn budget, approval on irreversible tools, a sandbox."),
                 ("Prove", "Run the four invoice cases repeatedly and compare.")],
                "End of the course. Point back to module 2: the finish line comes first, whichever harness runs the loop."),
         sources=(("Claude API docs", src("tool-use", "caching", "compaction", "memory-tool")),
                  ("Agent SDK and MCP", src("sdk-py", "sdk-post", "mcp", "managed"))),
         slides=["@agenda", "new:build-or-not", "new:four-ways", "new:tool-definition", "new:tool-round-trip",
                 "new:manual-loop", "new:stop-reasons", "new:tool-runner", "new:agent-sdk-query",
                 "new:agent-sdk-provides", "new:sdk-custom-tool", "new:mcp-server", "new:where-tools-live",
                 "new:cache-own-loop", "new:long-runs", "new:own-agent-safety", "new:own-agent-evals",
                 "new:own-agent-exercise", "@close", "@sources"],
         next=None),

    dict(key="snap", num="R", file="course-landscape-snapshot.html", part="reference", minutes=None,
         title="Landscape snapshot", h1="Landscape<br>snapshot",
         sub="Models, harnesses, products and plans as of September 2026. Verify before reuse.",
         title_notes="Reference deck, not a talk. Product details reflect the September 2026 snapshot and need verification before reuse. The course modules link here instead of listing products.",
         slides=[S("AIr", 2, "Snapshot · glossary"), S("AIr", 3, "Snapshot · models"), S("AIr", 4, "Snapshot · tiers"),
                 S("AIr", 5, "Snapshot · harnesses"), S("AIr", 6, "Snapshot · beyond code"),
                 S("AIr", 7, "Snapshot · beyond code"), S("AIr", 8, "Snapshot · beyond code"),
                 S("AIr", 9, "Snapshot · plans"), S("AIr", 10, "Snapshot · task cost"),
                 S("AIr", 12, "Sources", id="snap-sources-1"), S("AIr", 13, "Sources", id="snap-sources-2")],
         next=None),
]
MODULES_BY_KEY = {m["key"]: m for m in MODULES}

# Variant or duplicate copies retired in favour of one canonical module slide.
ALIASES = {
    ("AE", 18): ("SP", 12), ("AE", 20): ("SP", 4), ("CC", 12): ("SP", 4),
    ("CC", 4): ("AE", 16), ("SP", 14): ("AE", 16),
    ("CC", 6): ("AE", 17), ("BP", 10): ("AE", 17),
    ("MW", 13): ("AE", 21), ("BP", 16): ("AE", 21),
    ("OA", 8): ("AE", 11), ("CC", 7): ("AE", 19), ("AEr", 3): ("CC", 8), ("AEr", 5): ("SP", 15),
    ("AEr", 7): ("OA", 14), ("OAr", 3): ("AEr", 9), ("BP", 4): ("CC", 10),
    ("BP", 6): ("AE", 29), ("OA", 10): ("AE", 29), ("BP", 19): ("MW", 5), ("CCr", 4): ("CC", 14),
    ("MWr", 5): ("MW", 17), ("OAr", 4): ("OA", 17), ("BP", 21): ("AE", 12), ("BP", 15): ("AE", 22),
    ("BP", 9): ("SP", 13), ("BP", 24): ("AE", 23), ("OA", 12): ("AE", 30), ("CC", 9): ("AE", 27),
    ("SPr", 4): ("SP", 19), ("MWr", 4): ("MW", 14),
    ("WS", 5): ("MW", 5), ("WS", 6): ("MW", 6), ("WS", 10): ("MW", 11), ("WS", 12): ("AE", 16),
    ("WS", 13): ("AE", 17), ("WS", 15): ("AE", 19), ("WS", 16): ("AE", 27), ("WS", 17): ("CC", 10),
    ("WS", 18): ("CC", 14), ("WS", 21): ("SP", 4), ("WS", 23): ("OA", 5), ("WS", 26): ("AE", 11),
    ("WS", 29): ("AE", 29), ("WS", 30): ("OA", 13), ("WS", 31): ("OA", 14), ("WS", 32): ("AE", 30),
    ("WS", 35): ("OA", 17), ("WS", 36): ("AE", 21), ("WS", 37): ("MW", 14), ("WS", 41): ("MW", 17),
    ("WSr", 5): ("AEr", 9), ("WSr", 7): ("MWr", 3), ("WSr", 8): ("MW", 14),
}

# Talk-specific frame slides that stay in the talk source (title, agenda, close, sources).
LOCAL = {
    "AI": {1, 4, 25, 26}, "AE": {1, 3, 31, 32}, "SP": {1, 2, 20, 21}, "CC": {1, 2, 16, 17},
    "OA": {1, 2, 18, 19}, "MW": {1, 2, 18, 19}, "BP": {1, 2, 29, 30},
    "AIr": {1}, "AEr": {1, 10}, "SPr": {1}, "CCr": {1}, "OAr": {1}, "MWr": {1}, "BPr": {1, 3, 4, 5},
    "WSr": {1},
}
TALKS = ["AI", "AE", "SP", "CC", "OA", "MW", "BP", "AIr", "AEr", "SPr", "CCr", "OAr", "MWr", "BPr", "WSr"]

# Old (deck, n) whose content is identical to a module slide by label are matched automatically;
# everything else must be placed, aliased or local. Snapshot slides cover AIr 2–10, 12–13.


# ── build ──────────────────────────────────────────────────────────────────

def build_modules():
    news = new_slides()
    used_new = set()
    placed = {}        # (deck, n) -> slide id
    ids = set()
    outputs = {}
    for m in MODULES:
        body = []
        if m["minutes"] is not None:
            body.append(frame_title(m))
        else:
            body.append(frame_title(m).replace(
                '<div><span class="lab">Length</span>None minutes</div>',
                '<div><span class="lab">Use</span>Reference only</div>'))
        for entry in m["slides"] + ["@appendix"] + m.get("appendix", []):
            if entry == "@agenda":
                body.append(frame_agenda(m))
            elif entry == "@close":
                body.append(frame_close(m))
            elif entry == "@sources":
                body.append(frame_sources(m))
            elif entry == "@appendix":
                continue
            elif isinstance(entry, str) and entry.startswith("new:"):
                sid = entry[4:]
                body.append(news[sid])
                used_new.add(sid)
            else:
                deck, n, crumb, opt = entry
                sec = slides(deck)[n - 1]
                label = html.unescape(attr(sec, "data-label"))
                sid = opt.get("id") or slugify(label)
                if opt.get("replace_ref"):
                    nl = next_link(m)
                    sec2 = REF_LINK.sub(nl, sec)
                    if sec2 == sec:
                        sys.exit(f"{deck}#{n}: no reference link to replace")
                    sec = sec2
                sec = retag(sec, sid, f"{deck}#{n}", crumb, opt.get("notes"), opt.get("edits", ()))
                if opt.get("label"):
                    sec = sec.replace(f'data-label="{attr(sec, "data-label")}"', f'data-label="{opt["label"]}"', 1)
                body.append(sec)
                placed[(deck, n)] = sid
            sid = attr(body[-1], "data-slide-id")
            if sid in ids:
                sys.exit(f"duplicate slide id {sid}")
            ids.add(sid)
        outputs[m["file"]] = (m, body)
    unused = set(news) - used_new
    if unused:
        sys.exit(f"new slides not placed: {sorted(unused)}")
    return outputs, placed


def write_module(m, body):
    if m["minutes"]:
        desc = f'module {m["num"]} of the Agentic Development course (part {m["part"]}, {m["minutes"]} minutes)'
    else:
        desc = "reference deck for the Agentic Development course"
    parts = []
    for i, sec in enumerate(body, 1):
        parts.append(f"<!-- {i:02d} · {html.unescape(attr(sec, 'data-label'))} -->\n{sec}")
    text = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{html.escape(m["title"])}{"" if m["num"] == "R" else " · Module " + m["num"]}</title>
<link rel="stylesheet" href="ivory_design_system/styles.css">
</head>
<body>

<!--
  {m["title"]}: {desc}.
  CANONICAL SOURCE. Each slide here exists only here; the standalone talks
  (*-ivory.html) include it by data-slide-id. Edit slides in this file, then run
  `python3 course/build.py` to rebuild the talks. See course/README.md.
  data-origin records where a slide came from before the November 2026 restructure.
  Ivory design system (DESIGN.md, ivory_design_system/). Keys: ←/→, N notes,
  P presenter window, F fullscreen.
-->

<deck-stage width="1920" height="1080">

{chr(10).join(chr(10) + p if i else p for i, p in enumerate(parts))}

</deck-stage>
<script src="ivory_design_system/deck-stage.js"></script>
<script src="ivory_design_system/deck.js"></script>
</body>
</html>
'''
    (ROOT / m["file"]).write_text(text)


def canonical(key, placed, label_index):
    seen = set()
    while key in ALIASES and key not in placed:
        if key in seen:
            sys.exit(f"alias loop at {key}")
        seen.add(key)
        key = ALIASES[key]
    if key in placed:
        return placed[key]
    deck, n = key
    label = html.unescape(attr(slides(deck)[n - 1], "data-label"))
    hits = label_index.get(label, [])
    if len(hits) == 1:
        return hits[0]
    sys.exit(f"{deck}#{n} ({label!r}) has no home: place it, alias it or mark it local")


def write_talk_sources(placed, outputs):
    label_index = {}
    for m, body in outputs.values():
        for sec in body:
            sid = attr(sec, "data-slide-id")
            if sid.startswith(m["key"] + "-") or attr(sec, "data-origin") is None:
                continue
            label_index.setdefault(html.unescape(attr(sec, "data-label")), []).append(sid)
    (ROOT / "course" / "talks").mkdir(parents=True, exist_ok=True)
    for code in TALKS:
        src_text = deck_source(code)
        out, pos = [], 0
        for i, mt in enumerate(m for m in SECTION.finditer(src_text) if re.search(r'class="slide\b', m.group(0)[:600])):
            n = i + 1
            start = mt.start()
            # drop the one-line "<!-- NN · label -->" comment that precedes each slide
            cm = re.search(r"<!--[^\n]*-->\s*$", src_text[pos:start])
            out.append(src_text[pos:pos + cm.start()] if cm else src_text[pos:start])
            if n in LOCAL.get(code, set()):
                sec = mt.group(0)
                sec = sec.replace("<span class=\"lab\">Length</span>32 slides", "<span class=\"lab\">Length</span>{{SLIDE_COUNT}} slides")
                sec = sec.replace("Return to the 30-slide main talk", "Return to the main talk")
                out.append(sec)
            else:
                out.append(f'<section data-include="{canonical((code, n), placed, label_index)}"></section>')
            pos = mt.end()
        out.append(src_text[pos:])
        text = "".join(out)
        name = deck_file(code).replace("-ivory.html", ".html")
        banner = (f"<!--\n  PLAYLIST SOURCE for {deck_file(code)}. Slides marked data-include come from the\n"
                  f"  course module decks (course-*.html); the others belong to this talk only.\n"
                  f"  Rebuild with `python3 course/build.py`. See course/README.md.\n-->\n")
        text = text.replace("<body>\n", "<body>\n" + banner, 1)
        (ROOT / "course" / "talks" / name).write_text(text)


def main():
    outputs, placed = build_modules()
    for m, body in outputs.values():
        write_module(m, body)
    write_talk_sources(placed, outputs)
    print(f"wrote {len(outputs)} module decks and {len(TALKS)} talk sources; "
          f"{sum(len(b) for _, b in outputs.values())} module slides")


if __name__ == "__main__":
    main()
