from typing import Any, Dict

from graph.chains.synthesizer_chain import synthesizer_chain
from graph.state import GraphState


def synthesize(state: GraphState) -> Dict[str, Any]:
    print("---SYNTHESIZING RESULTS---")

    user_input = state.get("user_input", "")
    results = state.get("results", [])

    synthesizer_result = synthesizer_chain.invoke(
        {"user_input": user_input, "results": results}
    )

    return {
        "summary": synthesizer_result.summary,
    }
