from typing import Any, Dict

from graph.chains.synthesizer_chain import synthesizer_chain
from graph.state import GraphState


def synthesize(state: GraphState) -> Dict[str, Any]:
    print("---SYNTHESIZING RESULTS---")

    results = state.get("results", [])

    synthesizer_result = synthesizer_chain.invoke({"results": results})

    return {
        "summary": synthesizer_result.summary,
    }
