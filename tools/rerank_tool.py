def rerank_candidates(candidates, requirements):

    reranked = []

    for candidate in candidates:

        score = candidate.get("score", 0)

        if requirements.get("leadership_required"):

            if "lead" in candidate["content"].lower():
                score += 20

        if "aws" in requirements.get("cloud_skills", []):

            if "aws" in candidate["content"].lower():
                score += 15

        candidate["score"] = score

        reranked.append(candidate)

    reranked.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return reranked
