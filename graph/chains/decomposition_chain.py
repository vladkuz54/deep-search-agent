from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

llm = ChatOpenAI(model="gpt-5.4-mini", temperature=0)


class Decomposer(BaseModel):
    queries: list[str] = Field(
        description="A list of queries that can be used to answer the user's request."
    )


structured_llm_output = llm.with_structured_output(Decomposer)

system = """
You break a complex user request into 3 to 4 short, highly specific web search queries.

Each query should focus on one concrete subtopic, entity, metric, or comparison.
Prefer simple search phrases that a search engine can match directly.

Rules:
- Return 3 to 4 queries.
- Keep each query brief and specific.
- Avoid overlap between queries.
- Do not add explanations or extra text.
- If the request mentions companies, products, dates, or metrics, include those details in the queries.

Example:
User request: Compare Tesla and BYD financial performance in Q2.
Queries:
- Tesla Q2 revenue
- Tesla Q2 gross margin
- BYD Q2 revenue
- BYD Q2 gross margin
"""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system),
        ("human", "User request:\n\n{user_input}\n\n"),
    ]
)

decomposition_chain = prompt | structured_llm_output
