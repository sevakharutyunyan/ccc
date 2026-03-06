# ccc

Agentic coding assistant powered by ReAct strategy.

## Setup

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/sevakharutyunyan/ccc.git
cd ccc
uv sync
```

Create a `.env` file with your API keys:

```bash
OPENAI_API_KEY=sk-...
TAVILY_API_KEY=tvly-...
```

Optionally set the model (defaults to `openai/gpt-4o`):

```bash
CCC_MODEL=openai/gpt-4o
```

## Usage

```bash
uv run ccc
```

Type your task and press Enter. Type `exit` to quit.
