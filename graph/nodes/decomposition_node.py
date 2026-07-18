from typing import Any, Dict

from graph.chains.decomposition_chain import decomposition_chain
from graph.state import GraphState


def decomposition(state: GraphState) -> Dict[str, Any]:
    print("---DECOMPOSING INPUT---")

    input = state.get("input", "")

    decomposition_result = decomposition_chain.invoke({"input": input})

    return {
        "queries": decomposition_result.queries,
    }
