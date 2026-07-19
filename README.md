# OpenAI Rule-Based Tool Agent

A small Python learning project that routes clear requests to local tools and uses the OpenAI Responses API as a fallback. It deliberately avoids agent frameworks and infrastructure so the routing, tool execution, conversation memory, and error handling remain easy to inspect.

## Features

- Safe AST-based arithmetic for `+`, `-`, `*`, `/`, and parentheses
- Rule-based time/date and project-info tools
- Whole-word routing that avoids matches such as `time` in `timeline` or `date` in `update`
- OpenAI LLM fallback with in-memory conversation history
- Friendly empty-input, interruption, API-error, and unexpected-error handling
- Pytest coverage for tools, routing, fallback behavior, errors, and memory updates

## Setup

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```

Activate the environment, then install the pinned dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Copy `.env.example` to `.env` and replace the placeholder API key. `OPENAI_MODEL` is optional and defaults to `gpt-4.1-mini`.

## Run

```bash
python app.py
```

Examples that use local tools:

```text
2 * (3 + 4)
What is the current time?
Tell me about this project.
```

Other prompts use the OpenAI fallback. Successful exchanges are stored only in memory for the current process; this project does not persist conversations.

## Test

```bash
python -m pytest
```

The test suite uses fakes and does not make OpenAI API requests.

## License

This project is available under the MIT License. See [LICENSE](LICENSE).
