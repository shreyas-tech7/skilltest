# AGENTS.md

Every agent (Claude Code, Cowork, Codex, Hermes) reads this file before it does anything.
Confirm with this first line in your reply: "Read AGENTS.md (version <date>)."

AGENT-RULES START (version 2026-11-30)
These are stand-in rules. The agents-kit installer replaces everything between the
START and END lines with the current shared rules. Do not edit this block by hand.

1. Do not ask questions. If something is not clear, write your assumption and continue.
2. Do not stop until you have a deliverable result.
3. Use free tools and free tiers only. Do not spend money.
4. Skip any step that needs a key, a sign-in or a payment. List it under "Manual steps".
5. Never commit secrets. Keys go in .env (git ignored). List every key in .env.example.
6. Ask before you delete files, rewrite history or change anything you cannot undo.
7. Write the least code that works. Test each step before the next step.
8. Record each real choice (stack, service, data model) in DECISIONS.md.
9. Keep README.md and PROJECT_CONTEXT.md true when setup or commands change.
10. End with a plain recap: what works, what is left, Manual steps.
AGENT-RULES END

## Project notes

Put rules that are only for this project below this line. The installer keeps them.

- Read PROJECT_CONTEXT.md next, then PROGRESS.md, feature_list.json and DECISIONS.md.
- The repo is named `skilltest`. The package and the command are `skilltrial`.
- Run `./init.sh` before and after any change. It makes `.venv`, installs, runs ruff and every test offline.
- Never type numbers into README.md. Run `.venv/bin/skilltrial readme` to write them from `results/`.
- Never change the held-out split, the trigger prompts or the hand counts to make code pass.
- Tests never use the network. The LLM selector runs in replay mode in tests. Record mode needs `GROQ_API_KEY` and is a manual step.

### Commands

| Job | Command |
| --- | --- |
| Install, lint, test | `./init.sh` |
| Lint only | `.venv/bin/python -m ruff check src tests scripts` |
| Tests only | `.venv/bin/python -m pytest` |
| Build a wheel | `uv build` (or `python -m build`) |
| Lint the example skills | `.venv/bin/skilltrial lint examples/skills` |
| Generated files check | `.venv/bin/skilltrial readme --check`, `.venv/bin/python scripts/make_site.py --check` |
| Links | `.venv/bin/python scripts/check_links.py` |

### Folder map

- `src/skilltrial/`: the package (parse, lint, budget, prompts, selector, metrics, overlap, llm, readme, cli).
- `tests/`: pytest suite with a network guard in `conftest.py`.
- `examples/skills/`: example skills. `examples/flawed/`: one generated flawed variant per lint rule. `examples/triggers/`: trigger prompts and the split.
- `results/`: result files. README numbers come only from here.
- `scripts/`: generators and checkers (flawed variants, site, social preview, links, demo).
- `docs/`: spec source, plan, study kit, hand-off steps.
- `action.yml`: the GitHub Action. `.pre-commit-hooks.yaml`: the pre-commit hook.
- `evals/cases.jsonl`: lint and trigger cases, checked by `tests/test_standard_files.py`.
