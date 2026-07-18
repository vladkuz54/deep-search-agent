from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

from langgraph.graph import END, StateGraph

from graph.consts import DECOMPOSITION, SEARCH, SYNTHESIZE
from graph.nodes import decomposition, search, synthesize
from graph.state import GraphState

workflow = StateGraph(GraphState)

workflow.add_node(DECOMPOSITION, decomposition)
workflow.add_node(SEARCH, search)
workflow.add_node(SYNTHESIZE, synthesize)

workflow.set_entry_point(DECOMPOSITION)

workflow.add_edge(DECOMPOSITION, SEARCH)
workflow.add_edge(SEARCH, SYNTHESIZE)
workflow.add_edge(SYNTHESIZE, END)

app = workflow.compile()

if __name__ == "__main__":
    app.get_graph().draw_mermaid_png(output_file_path="graph.png")
