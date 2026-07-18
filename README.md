# Deep Search Agent

Deep Search Agent is a small LangGraph-based research workflow that takes a complex user request, breaks it into focused search queries, runs web searches with Tavily, and then synthesizes the retrieved results into a structured answer.

The pipeline is:

1. Decompose the user request into 3 to 4 highly specific queries.
2. Search the web for each query.
3. Combine the search snippets into a detailed final summary.

## Features

- Request decomposition into smaller search queries.
- Tavily-powered web search.
- LLM-based synthesis of search results.
- Simple LangGraph workflow with separate nodes for each stage.

## Requirements

- Python 3.13+
- An OpenAI API key
- A Tavily API key

## Installation

This project uses `uv` for dependency management.

1. Clone the repository.
2. Install dependencies:

```bash
uv sync
```

3. Create a `.env` file in the project root and add your API keys:

```env
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

## Running the project

To run the example graph from the command line:

```bash
uv run python main.py
```

This will execute the workflow with the sample prompt defined in `main.py` and print the result to the terminal.

## How it works

The workflow is defined in `graph/graph.py` and uses three nodes:

- `decomposition` creates search queries from the original input.
- `search` runs each query through Tavily.
- `synthesize` combines the search results into a final summary.

The shared state for the graph is defined in `graph/state.py` and includes:

- `input`
- `queries`
- `results`
- `summary`

## Project structure

```text
main.py
pyproject.toml
graph/
	consts.py
	graph.py
	state.py
	chains/
		decomposition_chain.py
		search_chain.py
		synthesizer_chain.py
	nodes/
		decomposition_node.py
		search_node.py
		synthesizer_node.py
```

## Notes

- The project expects API keys to be available through environment variables.
- The current example in `main.py` uses a finance comparison prompt, but you can replace it with any research question.
