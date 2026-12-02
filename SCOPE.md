# Scope

skilltrial makes one kind of model call: the optional LLM selector in record mode.
This file says what that call may do, what it must never do, and which steps need a human.

## What it may do

- Send a skill's name and description plus one synthetic trigger prompt from this repo to a free OpenAI-compatible endpoint (Groq by default) over https.
- Read the key from the `GROQ_API_KEY` env var.
- Save the answer (one skill name or `none`) as a recording under `fixtures/llm/`.

## What it must never do

- Send real user text, private skills or anything outside `examples/`.
- Print, log or save the key.
- Call any endpoint that is not https.
- Run in tests. Tests use replay mode only, and a network guard in `tests/conftest.py` blocks sockets.
- Take any action beyond picking a skill name. It sends nothing, posts nothing and changes no files outside its recordings.

## Steps that need a human yes

- Running record mode at all. It runs only from the manual Record LLM selector workflow or by hand with a key the owner adds.
- Committing new recordings, because they change the published numbers.
- Changing the held-out split or the trigger prompts.
