# The Agentic Development course

Thirteen module decks, taken in order, plus a dated reference deck. Every slide lives in
exactly one module. The standalone talks and the workshop are *playlists*: they are built
from module slides, so a fix made once reaches every talk that uses the slide.

## Modules

| Part | Module | File | Length |
|---|---|---|---|
| I · Foundations | 1a What an agent is | `course-01a-what-an-agent-is.html` | 30 min |
| | 1b Guiding an agent | `course-01b-guiding-an-agent.html` | 30 min |
| | 2 Define done | `course-02-define-done.html` | 30 min |
| | 3 Under the hood | `course-03-under-the-hood.html` | 30 min |
| II · Daily practice | 4 Context engineering | `course-04-context-engineering.html` | 30 min |
| | 5 Cost & prompt caching | `course-05-cost-and-caching.html` | 30 min |
| | 6 Make it repeatable | `course-06-make-it-repeatable.html` | 60 min |
| | 7 Tools & MCP | `course-07-tools-and-mcp.html` | 30 min |
| III · Scaling up | 8 Delegation & orchestration | `course-08-delegation-and-orchestration.html` | 60 min |
| | 9 Permissions & containment | `course-09-permissions-and-containment.html` | 30 min |
| | 10 Measuring what works | `course-10-measuring-what-works.html` | 60 min |
| | 11 Models, effort & where to run | `course-11-models-and-where-to-run.html` | 30 min |
| | 12 Build your own agent | `course-12-build-your-own-agent.html` | 60 min |
| Reference | Landscape snapshot (September 2026) | `course-landscape-snapshot.html` | — |

Each module has the same frame: title, agenda, the content, a "take it back to work" close
that links to the next module, and a sources slide. Worksheets, formulas and recipes sit as
appendix slides after the sources slide. The invoice app is the running example in every
module.

The module decks sit at the repo root, next to `ivory_design_system/`, like every other
Ivory deck (see `DESIGN.md`).

## Editing

- **Change a slide:** edit it in its module deck. Find it by its `data-slide-id`
  (`grep -l 'data-slide-id="worked-cost-example"' course-*.html`).
- **Then rebuild the talks:** `python3 course/build.py`. Use `--check` to see whether any
  talk is out of date (for example before committing), and `--list` to see which module
  each talk's slides come from.
- **Never edit a generated talk** (`agentic-engineering-ivory.html`, `cost-and-context-ivory.html`,
  the workshop and their `-reference-ivory.html` decks). Each starts with a GENERATED comment.
  The rebuild overwrites them.
- `data-slide-id` is the slide's address. Keep it stable when you edit a slide, because
  the playlists refer to it. Ids are unique across all modules; the build stops on a
  duplicate.
- `data-origin` records where a slide came from before the restructure (`AE#10` =
  Agentic Engineering, slide 10, at commit `b45bb20`).

## Standalone talks (playlists)

`course/talks/<name>.html` is a talk source. It holds the talk's own frame slides (title,
agenda, close, sources) and placeholders for module slides:

```html
<section data-include="worked-cost-example"></section>
```

`build.py` replaces each placeholder with the module slide and writes
`<name>-ivory.html` at the repo root. To make a new talk, copy a source file, change the
frame slides and list the slide ids you want.

| Talk | Source | Notes |
|---|---|---|
| Intro to Agentic AI | `talks/agentic-ai.html` | Modules 1a + 1b as one hour |
| Agentic Engineering | `talks/agentic-engineering.html` | Original running order |
| Subagents & Prompt Caching | `talks/subagents-prompt-caching.html` | Original running order |
| Cost & Context | `talks/cost-and-context.html` | Original running order |
| Orchestrating Agents | `talks/orchestrating-agents.html` | Original running order |
| Measuring What Works | `talks/measuring-what-works.html` | Original running order |
| Claude Best Practices | `talks/best-practices.html` | Original running order |
| Working Smarter (workshop) | `talks/working-smarter.html` | Rebuilt as four blocks: recap + exercises |
| Reference decks | `talks/*-reference.html` | Appendix slides from the modules |

Where an old talk had a drifted copy of a slide, its playlist now uses the one canonical
copy in the module. That is the only content change in those talks.

## The AI Toolbox

`ai-toolbox-ivory.html` is a separate, non-technical track and is not part of the course.
It is still a hand-edited deck.

## How the restructure was done

The migration from nine overlapping decks to this course is recorded in
`reviews/2026-11-18-course-structure/`:
- `COURSE-MAP.md` is the before-state map.
- `PROPOSED-STRUCTURE.md` is the plan and its outcome.
- `migration/` holds the one-time script and the new slides it placed.

Do not re-run the migration once module decks have been edited by hand: it regenerates
them from the October baseline.
