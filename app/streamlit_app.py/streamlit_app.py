import streamlit as st

# -----------------------------
# TITLE
# -----------------------------
st.set_page_config(page_title="AI Interview Decision Engine", layout="centered")
st.title("AI Interview Decision Flow Controller")

st.write("Control interview progression based on candidate performance")

# -----------------------------
# SESSION STATE (Candidate State)
# -----------------------------
if "question_count" not in st.session_state:
    st.session_state.question_count = 0

if "score_history" not in st.session_state:
    st.session_state.score_history = []

if "current_topic" not in st.session_state:
    st.session_state.current_topic = "Python"

if "difficulty" not in st.session_state:
    st.session_state.difficulty = "Medium"

# -----------------------------
# INPUTS (MANUAL)
# -----------------------------
st.subheader("Enter Candidate Details")

score = st.slider("Candidate Score", 0, 100, 50)
questions = st.number_input("Questions Asked", min_value=0, max_value=20, value=st.session_state.question_count)

topic = st.selectbox("Select Topic", ["Python", "Data Structures", "DBMS", "Machine Learning"])

# -----------------------------
# DECISION ENGINE
# -----------------------------
def decision_engine(score, question_count):
    if question_count >= 10:
        return "END_INTERVIEW"

    if score < 40:
        return "ASK_EASY_QUESTION"
    elif score < 70:
        return "ASK_MEDIUM_QUESTION"
    elif score < 85:
        return "ASK_HARD_QUESTION"
    else:
        return "NEXT_TOPIC"

# -----------------------------
# CANDIDATE PROGRESSION
# -----------------------------
def update_candidate(decision, topic):
    if decision == "ASK_EASY_QUESTION":
        difficulty = "Easy"
    elif decision == "ASK_MEDIUM_QUESTION":
        difficulty = "Medium"
    elif decision == "ASK_HARD_QUESTION":
        difficulty = "Hard"
    elif decision == "NEXT_TOPIC":
        difficulty = "Hard"
        topic = "Next Topic"
    else:
        difficulty = "Completed"

    return difficulty, topic

# -----------------------------
# BUTTON ACTION
# -----------------------------
if st.button("Get Decision"):

    decision = decision_engine(score, questions)
    difficulty, new_topic = update_candidate(decision, topic)

    # update session
    st.session_state.question_count = questions
    st.session_state.score_history.append(score)
    st.session_state.current_topic = new_topic
    st.session_state.difficulty = difficulty

    # -----------------------------
    # OUTPUT
    # -----------------------------
    st.success(f"Decision: {decision}")

    st.write("### Candidate Progression")
    st.write(f"Topic: {st.session_state.current_topic}")
    st.write(f"Difficulty Level: {st.session_state.difficulty}")
    st.write(f"Questions Asked: {st.session_state.question_count}")

# -----------------------------
# SCORE HISTORY
# -----------------------------
if st.session_state.score_history:
    st.write("### Score History")
    st.line_chart(st.session_state.score_history)

# -----------------------------
# RESET BUTTON
# -----------------------------
if st.button("Reset Interview"):
    st.session_state.question_count = 0
    st.session_state.score_history = []
    st.session_state.current_topic = "Python"
    st.session_state.difficulty = "Medium"