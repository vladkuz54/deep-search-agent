from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

from langgraph.graph import END, StateGraph

from graph.consts import DECOMPOSITION
from graph.nodes import decomposition
from graph.state import GraphState

workflow = StateGraph(GraphState)

workflow.add_node(DECOMPOSITION, decomposition)

workflow.set_entry_point(DECOMPOSITION)

workflow.add_edge(DECOMPOSITION, END)

app = workflow.compile()

app.get_graph().draw_mermaid_png(output_file_path="graph.png")
