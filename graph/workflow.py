from langgraph.graph import StateGraph, END

from graph.state import MatchingAgentState

from graph.nodes import (
    detect_intent_node,
    extract_requirements_node,
    search_resumes_node,
    round1_screening_node,
    round2_analysis_node,
    rank_candidates_node,
    generate_report_node,
    comparison_node,
    explain_ranking_node,
    interview_questions_node,
    rerank_node,
    final_recommendation_node
)


workflow = StateGraph(MatchingAgentState)


workflow.add_node("detect_intent", detect_intent_node)
workflow.add_node("extract_requirements", extract_requirements_node)
workflow.add_node("search_resumes", search_resumes_node)
workflow.add_node("round1_screening", round1_screening_node)
workflow.add_node("round2_analysis", round2_analysis_node)
workflow.add_node("rank_candidates", rank_candidates_node)
workflow.add_node("generate_report", generate_report_node)
workflow.add_node("comparison", comparison_node)
workflow.add_node("explain_ranking", explain_ranking_node)
workflow.add_node("interview_questions", interview_questions_node)
workflow.add_node("rerank", rerank_node)
workflow.add_node("final_recommendation", final_recommendation_node)


workflow.set_entry_point("detect_intent")

workflow.add_edge("detect_intent", "extract_requirements")
workflow.add_edge("extract_requirements", "search_resumes")
workflow.add_edge("search_resumes", "round1_screening")
workflow.add_edge("round1_screening", "round2_analysis")
workflow.add_edge("round2_analysis", "rank_candidates")
workflow.add_edge("rank_candidates", "generate_report")
workflow.add_edge("generate_report", "comparison")
workflow.add_edge("comparison", "explain_ranking")
workflow.add_edge("explain_ranking", "interview_questions")
workflow.add_edge("interview_questions", "final_recommendation")
workflow.add_edge("final_recommendation", END)


app = workflow.compile()
