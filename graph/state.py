from typing import TypedDict, List, Dict, Any


class MatchingAgentState(TypedDict):

    mcp_client: Any

    # User Conversation
    user_query: str
    conversation_history: List[Dict[str, str]]

    # Job Understanding
    job_description: str
    extracted_requirements: Dict[str, Any]
    current_requirements: Dict[str, Any]
    previous_requirements: Dict[str, Any]

    # Retrieval
    retrieved_candidates: List[Dict]

    # Multi-Round Screening
    round1_candidates: List[Dict]
    round2_candidates: List[Dict]
    final_candidates: List[Dict]

    # Ranking
    ranked_candidates: List[Dict]

    # Explainability
    reports: List[Dict]
    ranking_explanations: List[str]

    # Comparison
    comparison_results: Dict

    # Interview Questions
    interview_questions: Dict

    # Feedback
    human_feedback: str
    rerank_reason: str

    # Final Recommendations
    hiring_recommendations: List[Dict]
