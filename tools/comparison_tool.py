from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o")


def compare_candidates(candidates):

    prompt = f"""
Compare these candidates side by side.

Candidates:
{candidates}

Compare:
- skills
- experience
- leadership
- architecture exposure
- communication

Return structured comparison.
"""

    result = llm.invoke(prompt)

    return result.content
