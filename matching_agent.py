from graph.workflow import app

from filesystem_mcp_server import server
from mcp_client import MCPClient


# =====================================================
# MCP Client
# =====================================================

client = MCPClient(server)


# =====================================================
# Get User Query
# =====================================================

query = input(
    "\nEnter Hiring Requirement: "
)

if not query.strip():

    query = (
        "Find React developers with 3+ years experience"
    )

    print(
        f"\nNo query entered. Using default query:\n{query}"
    )


# =====================================================
# Initial State
# =====================================================

initial_state = {
    "user_query": query,

    "conversation_history": [],

    "mcp_client": client
}


# =====================================================
# Execute LangGraph Workflow
# =====================================================

print("\nRunning Agent Workflow...\n")

result = app.invoke(
    initial_state
)


# =====================================================
# Display Results
# =====================================================

print("\n====================================")
print("FINAL CANDIDATES")
print("====================================")

print(
    result.get(
        "final_candidates",
        []
    )
)

print("\n====================================")
print("REPORTS")
print("====================================")

print(
    result.get(
        "reports",
        []
    )
)

print("\n====================================")
print("COMPARISON")
print("====================================")

print(
    result.get(
        "comparison_results",
        ""
    )
)

print("\n====================================")
print("RANKING EXPLANATIONS")
print("====================================")

print(
    result.get(
        "ranking_explanations",
        []
    )
)

print("\n====================================")
print("INTERVIEW QUESTIONS")
print("====================================")

print(
    result.get(
        "interview_questions",
        {}
    )
)

print("\n====================================")
print("HIRING RECOMMENDATIONS")
print("====================================")

print(
    result.get(
        "hiring_recommendations",
        []
    )
)

print("\nWorkflow Completed Successfully.")