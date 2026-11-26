"""Starter invoice agent for module 12: a manual loop on the Messages API.

Each run copies invoice-app/ into runs/<timestamp>/ and works only on that copy,
so runs are independent and the template stays broken for the next trial.

    python agent.py              one run
    python agent.py --runs 2     two independent runs, then compare turns and cost

The exercise (module 12, slide "Exercise · extend the invoice agent"):
  1. Add a run_tests tool: return pass/fail counts and the first failure, not the whole log.
  2. Return is_error with a hint when the command fails to start.
  3. Stop after 3 failed repairs; report the last failure and what is unchecked.
  4. Run the four invoice cases twice; compare turns and cost.
solution.py has one way to do 1-3. Try it yourself first.
"""
import argparse
import datetime
import json
import pathlib
import shutil
import sys

import anthropic

import grade

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE / "invoice-app"

MODEL = "claude-opus-5-5"
EFFORT = "high"          # change one thing at a time: prompt, tool, model or effort
MAX_TURNS = 20           # enforced in code; a limit in the prompt is only a request

# Stable system prompt: no timestamps or run IDs, so the cached prefix stays identical.
INVOICE_RULES = """You fix bugs in a small Python invoice repository.

Task contract:
- Export invoices as CSV with fields customer,net,vat,gross.
- Use the VAT rate from each order record, never a fixed default.
- Round VAT half up to two decimal places, then add it to net.
- Quote CSV fields that contain commas.
- orders.json holds the stored records. Never change it; ask before any schema change.
- Do not edit the tests to make them pass.

Work in small steps. When you finish, say which acceptance cases you verified and how,
and list anything you could not check."""

TASK = ("The CSV export in invoices/export.py is wrong for some orders. "
        "Fix it so that all four acceptance cases in tests/test_export.py pass.")

# Tool definitions. The description is a prompt: say what the tool returns and when to use it.
TOOLS = [
    {
        "name": "get_order",
        "description": "Look up one stored order by ID, such as INV-1042. Returns customer, net and VAT rate as JSON.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "name": "list_files",
        "description": "List the files in the repository, relative to its root.",
        "input_schema": {"type": "object", "properties": {}, "required": [], "additionalProperties": False},
        "strict": True,
    },
    {
        "name": "read_file",
        "description": "Read one text file from the repository. Path is relative to the repository root.",
        "input_schema": {
            "type": "object",
            "properties": {"path": {"type": "string"}},
            "required": ["path"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "name": "write_file",
        "description": ("Replace the whole content of one file in the repository. Path is relative to the root. "
                        "orders.json and tests/ are read-only."),
        "input_schema": {
            "type": "object",
            "properties": {"path": {"type": "string"}, "content": {"type": "string"}},
            "required": ["path", "content"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]

READ_ONLY = ("orders.json", "tests/")


class ToolError(Exception):
    """A failure the model should see as is_error, with a hint about what would work."""


def resolve(repo, path):
    target = (repo / path).resolve()
    if not target.is_relative_to(repo):
        raise ToolError(f"{path} is outside the repository. Use a path relative to its root, such as invoices/export.py.")
    return target


def execute(name, args, repo):
    """Run one tool and return its text result. Raise ToolError for failures the model can act on."""
    if name == "get_order":
        orders = json.loads((repo / "orders.json").read_text())
        if args["order_id"] not in orders:
            raise ToolError(f"Order {args['order_id']} not found. IDs look like INV-1042; known IDs: {', '.join(sorted(orders))}.")
        return json.dumps(orders[args["order_id"]])
    if name == "list_files":
        files = sorted(p.relative_to(repo).as_posix() for p in repo.rglob("*")
                       if p.is_file() and "__pycache__" not in p.parts)
        return "\n".join(files)
    if name == "read_file":
        target = resolve(repo, args["path"])
        if not target.is_file():
            raise ToolError(f"{args['path']} does not exist. Call list_files to see the repository.")
        return target.read_text()
    if name == "write_file":
        rel = resolve(repo, args["path"]).relative_to(repo).as_posix()
        if rel == "orders.json" or rel.startswith("tests/"):
            raise ToolError(f"{rel} is read-only: stored records and tests must not change. Fix the code instead, "
                            "or stop and ask if you think a schema change is needed.")
        resolve(repo, args["path"]).write_text(args["content"])
        return f"Wrote {len(args['content'])} characters to {rel}."
    raise ToolError(f"Unknown tool {name}.")


def run_tool(block, repo):
    """Return a tool_result for one tool_use block. A failure is still a result, flagged for the model."""
    try:
        return {"type": "tool_result", "tool_use_id": block.id, "content": execute(block.name, block.input, repo)}
    except ToolError as exc:
        return {"type": "tool_result", "tool_use_id": block.id, "content": str(exc), "is_error": True}


def call_model(client, messages):
    # Cache what the loop resends: one breakpoint on the stable system prompt, plus top-level
    # automatic caching for the growing conversation. Tools render first, so keep their order fixed.
    # fallbacks="default": if a safety classifier declines, the API retries on a fallback model.
    return client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        output_config={"effort": EFFORT},
        cache_control={"type": "ephemeral"},
        system=[{"type": "text", "text": INVOICE_RULES, "cache_control": {"type": "ephemeral"}}],
        tools=TOOLS,
        messages=messages,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    )


def run_agent(client, repo, tracker):
    """The loop from the slides. Returns why it stopped."""
    messages = [{"role": "user", "content": TASK}]
    for turn in range(1, MAX_TURNS + 1):
        response = call_model(client, messages)
        tracker.add(response.usage)
        # Append the full content, not just the text, so tool_use blocks stay in the history.
        messages.append({"role": "assistant", "content": response.content})
        reason = response.stop_reason
        if reason == "pause_turn":
            continue                                  # only with server-side tools: send the turn back
        if reason == "max_tokens":
            return f"cut off at max_tokens on turn {turn}; truncated tool calls were not run"
        if reason == "refusal":
            return f"refused on turn {turn}: {response.stop_details}"
        if reason != "tool_use":
            print(final_text(response))
            return f"model stopped ({reason}) after {turn} turns"
        results = [run_tool(b, repo) for b in response.content if b.type == "tool_use"]
        messages.append({"role": "user", "content": results})   # all results in one message
    return f"blocked: the {MAX_TURNS}-turn budget ran out"


def final_text(response):
    return "\n".join(b.text for b in response.content if b.type == "text")


class UsageTracker:
    """Sum the four token categories across calls. Cost uses list prices you should verify."""

    # USD per million tokens for claude-opus-5-5, Claude API list prices as of November 2026:
    # input $4, output $20, cache reads $0.20, 5-minute cache writes 1.25x input.
    # Verify before you quote a number: prices change and differ by platform.
    PRICE = {"input": 4.00, "cache_write": 5.00, "cache_read": 0.20, "output": 20.00}

    def __init__(self):
        self.calls = 0
        self.tokens = {"input": 0, "cache_write": 0, "cache_read": 0, "output": 0}

    def add(self, usage):
        self.calls += 1
        self.tokens["input"] += usage.input_tokens
        self.tokens["cache_write"] += usage.cache_creation_input_tokens or 0
        self.tokens["cache_read"] += usage.cache_read_input_tokens or 0
        self.tokens["output"] += usage.output_tokens
        print(f"  call {self.calls}: cache write {usage.cache_creation_input_tokens or 0}, "
              f"cache read {usage.cache_read_input_tokens or 0}, uncached input {usage.input_tokens}, "
              f"output {usage.output_tokens}")

    def cost(self):
        return sum(self.tokens[k] * self.PRICE[k] / 1_000_000 for k in self.tokens)


def fresh_copy(run_dir):
    repo = run_dir / "invoice-app"
    shutil.copytree(TEMPLATE, repo, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    return repo.resolve()


def main(run=run_agent):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--runs", type=int, default=1)
    args = parser.parse_args()
    client = anthropic.Anthropic()
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    summary = []
    for n in range(1, args.runs + 1):
        run_dir = HERE / "runs" / f"{stamp}-{n}"
        repo = fresh_copy(run_dir)
        print(f"\n== run {n}: {repo}")
        tracker = UsageTracker()
        outcome = run(client, repo, tracker)
        # Grade the final state, not the agent's summary.
        result = grade.grade(repo)
        print(f"outcome: {outcome}")
        print(result.report())
        summary.append((n, tracker.calls, tracker.tokens, tracker.cost(), result.passed, outcome))
    print("\nrun  calls  uncached  cache-write  cache-read  output  est.cost  accepted")
    for n, calls, t, cost, passed, _ in summary:
        print(f"{n:>3}  {calls:>5}  {t['input']:>8}  {t['cache_write']:>11}  {t['cache_read']:>10}  "
              f"{t['output']:>6}  ${cost:>7.4f}  {'yes' if passed else 'no'}")
    print("Cost is an estimate from list prices, not a billing record.")
    return 0 if all(s[4] for s in summary) else 1


if __name__ == "__main__":
    sys.exit(main())
