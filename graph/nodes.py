from tools.requirement_extractor import extract_requirements
from tools.rag_search import rag_search_candidates
from tools.comparison_tool import compare_candidates
from tools.interview_questions import generate_interview_questions
from tools.explanation_tool import explain_ranking
from tools.rerank_tool import rerank_candidates


# -------------------------------------------------
# Intent Detection
# -------------------------------------------------

def detect_intent_node(state):

    query = state["user_query"].lower()

    intent = "search"

    if "compare" in query:
        intent = "compare"

    elif "why" in query:
        intent = "explain"

    elif "re-rank" in query or "only include" in query:
        intent = "rerank"

    return {
        "intent": intent
    }


# -------------------------------------------------
# Extract Requirements
# -------------------------------------------------

def extract_requirements_node(state):

    query = state["user_query"]

    requirements = extract_requirements(query)

    return {
        "current_requirements": requirements,
        "extracted_requirements": requirements
    }


# -------------------------------------------------
# Search Resumes
# -------------------------------------------------

def search_resumes_node(state):

    requirements = state["current_requirements"]

    query = str(requirements)

    candidates = rag_search_candidates(query)

    return {
        "retrieved_candidates": candidates
    }


# -------------------------------------------------
# Round 1 Screening
# -------------------------------------------------

def round1_screening_node(state):

    candidates = state["retrieved_candidates"]
    requirements = state["current_requirements"]

    shortlisted = []

    for c in candidates:

        score = 0

        for skill in requirements.get("must_have_skills", []):

            if skill.lower() in c["content"].lower():
                score += 10

        if c.get("experience", 0) >= requirements.get("min_experience", 0):
            score += 20

        c["score"] = score

        shortlisted.append(c)

    shortlisted.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return {
        "round1_candidates": shortlisted[:10]
    }


# -------------------------------------------------
# Round 2 Deep Analysis
# -------------------------------------------------

def round2_analysis_node(state):

    candidates = state["round1_candidates"]

    analyzed = []

    for candidate in candidates:

        score = candidate["score"]

        content = candidate["content"].lower()

        if "microservices" in content:
            score += 15

        if "architecture" in content:
            score += 20

        if "team lead" in content:
            score += 20

        if "aws" in content:
            score += 10

        candidate["deep_score"] = score

        analyzed.append(candidate)

    analyzed.sort(
        key=lambda x: x["deep_score"],
        reverse=True
    )

    return {
        "round2_candidates": analyzed[:3]
    }


# -------------------------------------------------
# Final Ranking
# -------------------------------------------------

def rank_candidates_node(state):

    candidates = state["round2_candidates"]

    ranked = sorted(
        candidates,
        key=lambda x: x["deep_score"],
        reverse=True
    )

    return {
        "ranked_candidates": ranked,
        "final_candidates": ranked
    }


# -------------------------------------------------
# Explainability Reports
# -------------------------------------------------

def generate_report_node(state):

    candidates = state["final_candidates"]

    reports = []

    for candidate in candidates:

        strengths = []
        gaps = []
        improvements = []

        content = candidate["content"].lower()

        if "aws" in content:
            strengths.append("Strong AWS experience")
        else:
            gaps.append("Missing AWS experience")
            improvements.append("Gain AWS cloud exposure")

        if "lead" in content:
            strengths.append("Leadership experience")
        else:
            gaps.append("Limited leadership exposure")
            improvements.append("Work on leadership opportunities")

        if "kubernetes" not in content:
            gaps.append("Missing Kubernetes exposure")
            improvements.append("Learn Kubernetes basics")

        report = {
            "candidate": candidate["name"],
            "score": candidate["deep_score"],
            "strengths": strengths,
            "gaps": gaps,
            "improvements": improvements
        }

        reports.append(report)

    return {
        "reports": reports
    }


# -------------------------------------------------
# Comparison Node
# -------------------------------------------------

def comparison_node(state):

    candidates = state["final_candidates"][:3]

    result = compare_candidates(candidates)

    return {
        "comparison_results": result
    }


# -------------------------------------------------
# Ranking Explanation Node
# -------------------------------------------------

def explain_ranking_node(state):

    candidates = state["final_candidates"]

    if len(candidates) < 2:
        return {
            "ranking_explanations": ["Not enough candidates"]
        }

    explanation = explain_ranking(
        candidates[0],
        candidates[1]
    )

    return {
        "ranking_explanations": [explanation]
    }


# -------------------------------------------------
# Interview Questions Node
# -------------------------------------------------

def interview_questions_node(state):

    candidates = state["final_candidates"]

    questions = {}

    for candidate in candidates:

        q = generate_interview_questions(candidate)

        questions[candidate["name"]] = q

    return {
        "interview_questions": questions
    }


# -------------------------------------------------
# Re-ranking Node
# -------------------------------------------------

def rerank_node(state):

    candidates = state["ranked_candidates"]

    requirements = state["current_requirements"]

    reranked = rerank_candidates(
        candidates,
        requirements
    )

    return {
        "ranked_candidates": reranked
    }


# -------------------------------------------------
# Final Recommendation Node
# -------------------------------------------------

def final_recommendation_node(state):

    candidates = state["final_candidates"]

    recommendations = []

    for candidate in candidates:

        score = candidate["deep_score"]

        recommendation = "No Hire"

        if score >= 90:
            recommendation = "Strong Hire"

        elif score >= 75:
            recommendation = "Hire"

        recommendations.append({
            "candidate": candidate["name"],
            "score": score,
            "recommendation": recommendation
        })

    return {
        "hiring_recommendations": recommendations
    }
