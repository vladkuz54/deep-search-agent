from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_tavily import TavilySearch

model = init_chat_model(model="gpt-5.5", model_provider="openai", temperature=0)

tavily_search_tool = TavilySearch(
    max_results=5,
    topic="general",
)

search_agent = create_agent(model, [tavily_search_tool])
