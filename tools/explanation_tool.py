from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o")


def explain_ranking(candidate_a, candidate_b):

    prompt = f"""
Explain why candidate A ranked higher than candidate B.

Candidate A:
{candidate_a}

Candidate B:
{candidate_b}

Focus on:
- skill match
- experience
- leadership
- architecture exposure
- project complexity
"""

    result = llm.invoke(prompt)

    return result.content
