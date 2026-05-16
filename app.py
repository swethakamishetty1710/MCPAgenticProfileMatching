import streamlit as st

from graph.workflow import app


st.title("AI Hiring Agent")


if "history" not in st.session_state:
    st.session_state.history = []


query = st.chat_input(
    "Ask hiring questions"
)


if query:

    st.session_state.history.append({
        "role": "user",
        "content": query
    })


    result = app.invoke({
        "user_query": query,
        "conversation_history": st.session_state.history
    })


    st.subheader("Top Candidates")

    st.write(result["final_candidates"])


    st.subheader("Detailed Reports")

    st.write(result["reports"])


    st.subheader("Comparison")

    st.write(result["comparison_results"])


    st.subheader("Ranking Explanations")

    st.write(result["ranking_explanations"])


    st.subheader("Interview Questions")

    st.write(result["interview_questions"])


    st.subheader("Final Recommendations")

    st.write(result["hiring_recommendations"])
