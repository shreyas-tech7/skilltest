# Runbook

skilltrial is a command-line tool, a GitHub Action and a pre-commit hook. There is no server and no database.

## Start

```bash
./init.sh
source .venv/bin/activate
skilltrial lint examples/skills
skilltrial budget examples/skills
skilltrial trigger examples/skills --prompts examples/triggers
```

## Stop

Every command ends by itself. Press Ctrl+C to stop one early. Nothing is left running.

## Deploy

- The tool: people install it from the repo with `pip install -e .`.
- The Action: other repos use it with `uses: shreyas-tech7/skilltest@<ref>`. A merge to `main` changes what `@main` runs.
- Publishing to PyPI is an owner step in docs/HUMAN_STEPS.md.

## Roll back

- A merged change on `main`: revert the merge commit with `git revert -m 1 <merge sha>` and open a PR.
- Users of the Action can pin an older commit SHA in `uses:` until the fix lands.

## Check health

- `./init.sh` must end with `init.sh: all checks passed`.
- `.venv/bin/skilltrial readme --check` must say the README matches the results files.
- The CI run on `main` must be green.

## Rotate a key (owner steps)

Only record mode of the LLM selector uses a key, `GROQ_API_KEY`.

1. Create a new key in the Groq console (free tier).
2. Replace the `GROQ_API_KEY` secret in the repo settings, under Secrets and variables, Actions.
3. Delete the old key in the Groq console.
4. Run the Record LLM selector workflow by hand once to confirm it still works.

## Common errors

| Error | What it means | Fix |
| --- | --- | --- |
| `no skill folders found under ...` | The path holds no folder with a SKILL.md. | Point at the folder above your skills. |
| `no prompt folder at ...` | `trigger` cannot find prompts. | Pass `--prompts examples/triggers` or your own folder. |
| `...: not valid YAML` | A trigger prompt file does not parse. | Fix the YAML in that file. |
| `no recording for this prompt` | Replay mode found no saved answer. | Run record mode once (manual, needs `GROQ_API_KEY`). |
| `provider answered ...` | Record mode got an error from Groq. | Check the key and the free-tier limits, then retry later. |
| `--check` steps fail in CI | Generated files do not match the result files. | Run the matching command without `--check` and commit the result. |
