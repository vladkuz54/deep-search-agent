from typing import Any, Dict

from graph.chains.decomposition_chain import decomposition_chain
from graph.state import GraphState


def decomposition(state: GraphState) -> Dict[str, Any]:
    print("---DECOMPOSING INPUT---")

    user_input = state.get("user_input", "")

    decomposition_result = decomposition_chain.invoke({"user_input": user_input})

    return {
        "queries": decomposition_result.queries,
    }
