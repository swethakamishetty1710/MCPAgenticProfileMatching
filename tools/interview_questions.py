from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o")


def generate_interview_questions(candidate):

    prompt = f"""
Generate:
- Technical questions
- Leadership questions
- Scenario questions

For candidate:
{candidate}
"""

    result = llm.invoke(prompt)

    return result.content
