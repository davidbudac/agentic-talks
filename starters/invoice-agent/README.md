# Invoice agent starter

The runnable starter for the module 12 exercise, *Extend the invoice agent*, in the
[Agentic Development course](https://talks.davidbudac.com/new/). Synthetic teaching
fixtures, not production tax logic.

- `invoice-app/` is a small repository with a broken CSV export. Three of its four
  acceptance cases fail: zero VAT, half-up rounding and CSV escaping.
- `agent.py` is the manual loop from the slides, with four tools (`get_order`,
  `list_files`, `read_file`, `write_file`), an enforced turn budget, prompt caching
  and a usage table.
- `grade.py` grades the final state: the exported CSV, the tests, and unchanged
  stored records. It never reads the agent's summary.
- `solution.py` is one answer to exercise steps 1–3. Try them yourself first.

## Run it

```sh
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...        # approved credentials, with a spending limit
python grade.py                     # the template: 3 cases fail
python agent.py --runs 2            # two independent runs on fresh copies
```

Each run copies `invoice-app/` to `runs/<timestamp>-<n>/` and edits only that copy.
The agent can't run the tests until you give it a `run_tests` tool, so expect
it to stop without checking its own work. That gap is what the exercise fixes.

## The exercise

1. Add `run_tests`: return pass/fail counts and the first failure, not the whole log.
2. Return `is_error` with a hint when the test command fails to start.
3. Stop after 3 failed repairs; report the last failure and what is unchecked.
4. Run the four invoice cases twice; compare turns and cost between the runs.

`agent.py` calls `client.beta.messages.create` rather than the slide's
`client.messages.create`, because it opts in to server-side refusal fallbacks
(`fallbacks="default"`): if a safety classifier declines a turn, the API retries it
on a fallback model. Remove those two arguments to use the plain endpoint.

The cost column is an estimate from list prices in `agent.py`, not a billing record.
Verify the prices before you quote them. Two runs are a small sample: they show
variation, not a reliability estimate.

## The contract

| Case | Customer | Net | Rate | VAT | Gross |
|---|---|---:|---:|---:|---:|
| Standard | Acme | 100.00 | 21% | 21.00 | 121.00 |
| Zero VAT | Beta | 100.00 | 0% | 0.00 | 100.00 |
| Rounding | Tiny | 0.05 | 10% | 0.01 | 0.06 |
| CSV escaping | ACME, Ltd | 100.00 | 21% | 21.00 | 121.00 |

Use each order's VAT rate, round VAT half up to cents, add it to net, and quote
fields that contain commas. `orders.json` and `tests/` are read-only.

## Safety

The tools read and write only inside the run's copy, and refuse writes to
`orders.json` and `tests/`. The agent has no shell. `solution.py` adds one fixed
test command, not arbitrary execution. Keep it that way, or run the agent in a
container, as module 9 describes.
