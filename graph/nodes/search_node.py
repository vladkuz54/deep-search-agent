from typing import Any, Dict

from graph.chains.search_chain import search_agent
from graph.state import GraphState


def search(state: GraphState) -> Dict[str, Any]:
    print("---SEARCHING---")

    queries = state.get("queries", [])

    results = []

    for query in queries:
        search_result = search_agent.invoke({"messages": query})
        results.append(search_result)

    return {
        "results": results,
    }
