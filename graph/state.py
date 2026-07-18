from typing import List, TypedDict


class GraphState(TypedDict):
    """
    Represents the state of a graph.

    user_input: The input string representing the request of user.
    queries: A list of queries based on the input.
    results: A list of results obtained from the internet search.
    summary: A summary of the search results.
    """

    user_input: str
    queries: List[str]
    results: List[str]
    summary: str
