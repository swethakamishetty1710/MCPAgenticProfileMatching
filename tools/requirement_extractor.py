from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

llm = ChatOpenAI(model="gpt-4o")

prompt = PromptTemplate(
    input_variables=["query"],
    template="""
Extract hiring requirements from the user query.

Return JSON in this format:

{{
    "must_have_skills": [],
    "nice_to_have_skills": [],
    "min_experience": 0,
    "leadership_required": false,
    "cloud_skills": [],
    "role": ""
}}

Query:
{query}
"""
)

def extract_requirements(query: str):

    chain = prompt | llm | JsonOutputParser()

    return chain.invoke({
        "query": query
    })