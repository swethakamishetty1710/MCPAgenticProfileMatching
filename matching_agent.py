from graph.workflow import app


initial_state = {
    "user_query": "Find React developers with 3+ years experience",
    "conversation_history": []
}


result = app.invoke(initial_state)


print("\n=== FINAL CANDIDATES ===")
print(result["final_candidates"])


print("\n=== REPORTS ===")
print(result["reports"])


print("\n=== COMPARISON ===")
print(result["comparison_results"])


print("\n=== RANKING EXPLANATIONS ===")
print(result["ranking_explanations"])


print("\n=== INTERVIEW QUESTIONS ===")
print(result["interview_questions"])


print("\n=== HIRING RECOMMENDATIONS ===")
print(result["hiring_recommendations"])
