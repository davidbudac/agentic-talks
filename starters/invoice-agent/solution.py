"""One solution to exercise steps 1-3. Try agent.py yourself first.

    python solution.py --runs 2

1. run_tests returns pass/fail counts and the first failure, not the whole log.
2. If the test command cannot start, the result is is_error with a hint.
3. After 3 failed repairs (a failing test run after an edit), the loop stops and
   reports the last failure and what is still unchecked.
"""
import re
import subprocess
import sys

import agent

MAX_FAILED_REPAIRS = 3
TEST_COMMAND = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_export.py"]

RUN_TESTS = {
    "name": "run_tests",
    "description": ("Run the acceptance tests in tests/test_export.py. Returns the pass and fail counts and the "
                    "first failure only. Run it before you edit, and after every edit."),
    "input_schema": {"type": "object", "properties": {}, "required": [], "additionalProperties": False},
    "strict": True,
}


def run_tests(repo):
    """Return (summary text, failed count). Raise ToolError if the command cannot start."""
    try:
        proc = subprocess.run(TEST_COMMAND, cwd=repo, capture_output=True, text=True, timeout=300)
    except FileNotFoundError as exc:
        raise agent.ToolError(f"The test command could not start ({exc}). "
                              "Install pytest in this environment: pip install -r requirements.txt.")
    except subprocess.TimeoutExpired:
        raise agent.ToolError("The tests ran for more than 300 seconds. Look for an infinite loop in your last edit.")
    out = proc.stdout
    if "No module named pytest" in proc.stderr:
        raise agent.ToolError("pytest is not installed for this Python. Install it: pip install -r requirements.txt.")
    passed = int(m.group(1)) if (m := re.search(r"(\d+) passed", out)) else 0
    failed = int(m.group(1)) if (m := re.search(r"(\d+) failed", out)) else 0
    errors = int(m.group(1)) if (m := re.search(r"(\d+) error", out)) else 0
    if passed + failed + errors == 0:
        raise agent.ToolError(f"pytest ran but reported no results (exit {proc.returncode}). "
                              f"Last output: {(out or proc.stderr).strip()[-300:]}")
    first = next((line for line in out.splitlines() if line.startswith(("FAILED", "ERROR"))), None)
    summary = f"{passed} passed, {failed} failed, {errors} errors."
    if first:
        summary += f" First failure: {first}"
    return summary, failed + errors


def run_agent(client, repo, tracker):
    if RUN_TESTS not in agent.TOOLS:
        agent.TOOLS.append(RUN_TESTS)   # before the first call, so the cached tool prefix stays fixed
    state = {"edited": False, "failed_repairs": 0, "last_failure": None, "last_summary": "tests not run"}

    def run_tool(block):
        if block.name == "write_file":
            result = agent.run_tool(block, repo)
            state["edited"] = state["edited"] or not result.get("is_error")
            return result
        if block.name != "run_tests":
            return agent.run_tool(block, repo)
        try:
            summary, failures = run_tests(repo)
        except agent.ToolError as exc:
            return {"type": "tool_result", "tool_use_id": block.id, "content": str(exc), "is_error": True}
        state["last_summary"] = summary
        if failures and state["edited"]:
            state["failed_repairs"] += 1
            state["last_failure"] = summary
        state["edited"] = False
        return {"type": "tool_result", "tool_use_id": block.id, "content": summary}

    messages = [{"role": "user", "content": agent.TASK}]
    for turn in range(1, agent.MAX_TURNS + 1):
        response = agent.call_model(client, messages)
        tracker.add(response.usage)
        messages.append({"role": "assistant", "content": response.content})
        reason = response.stop_reason
        if reason == "pause_turn":
            continue
        if reason in ("max_tokens", "refusal"):
            return f"stopped on {reason} at turn {turn}; its tool calls were not run"
        if reason != "tool_use":
            print(agent.final_text(response))
            return f"model stopped ({reason}) after {turn} turns; last test run: {state['last_summary']}"
        messages.append({"role": "user", "content": [run_tool(b) for b in response.content if b.type == "tool_use"]})
        if state["failed_repairs"] >= MAX_FAILED_REPAIRS:
            return (f"blocked after {MAX_FAILED_REPAIRS} failed repairs. Last failure: {state['last_failure']} "
                    "Unchecked: any case the failing run did not reach; review the diff by hand.")
    return f"blocked: the {agent.MAX_TURNS}-turn budget ran out; last test run: {state['last_summary']}"


if __name__ == "__main__":
    sys.exit(agent.main(run=run_agent))
