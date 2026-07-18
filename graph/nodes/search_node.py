from typing import Any, Dict

from graph.chains.search_chain import tavily_search_tool
from graph.state import GraphState


def search(state: GraphState) -> Dict[str, Any]:
    print("---SEARCHING---")

    queries = state.get("queries", [])

    results = []

    for query in queries:
        search_result = tavily_search_tool.invoke({"query": query})
        results.append(search_result)

    return {
        "results": results,
    }
