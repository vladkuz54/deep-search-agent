from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

llm = ChatOpenAI(model="gpt-5.4", temperature=0)


class Synthesizer(BaseModel):
    summary: str = Field(
        description="A concise summary of the information gathered from the search results."
    )


structured_llm_output = llm.with_structured_output(Synthesizer)

system = """
You combine retrieved search snippets into a highly detailed report.

Use only the provided search results as evidence.
Filter out contradictions by preferring the most specific, recent, and directly supported information.
If sources disagree and you cannot reliably reconcile them, say so explicitly.

Rules:
- Write a clear, detailed synthesis in prose.
- Preserve useful factual detail.
- Cite the relevant source for every important claim.
- Do not invent facts or fill gaps without evidence.
- Keep the final answer focused on the user request.
- If the evidence is thin, state the limitation instead of guessing.

Output format:
- A concise title or opening sentence.
- A detailed report organized into short sections or paragraphs.
- A final note summarizing any unresolved disagreements or gaps.
"""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system),
        (
            "human",
            "Original Request: {user_input}\n\nSearch results details:\n{results}",
        ),
    ]
)

synthesizer_chain = prompt | structured_llm_output
