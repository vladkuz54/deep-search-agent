from typing import List, TypedDict


class GraphState(TypedDict):
    """
    Represents the state of a graph.

    input: The input string representing the request of user.
    queries: A list of queries based on the input.
    results: A list of results obtained from the internet search.
    output: The final output string derived from the search results.
    """

    input: str
    queries: List[str]
    results: List[str]
    output: str
