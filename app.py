import streamlit as st
from modules.questions import generate_questions
from modules.evaluator import evaluate_answer

# Page setup
st.set_page_config(
    page_title="PrepAI - AI Mock Interview Simulator",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 PrepAI – AI Mock Interview Simulator")
st.write("Generate role-specific interview questions, submit your answers, and get instant AI feedback.")

# Initialize session state so generated questions persist across button clicks
if "questions_text" not in st.session_state:
    st.session_state.questions_text = ""
if "evaluation_text" not in st.session_state:
    st.session_state.evaluation_text = ""

# Sidebar: Interview Configuration
st.sidebar.header("Interview Configuration")

role = st.sidebar.selectbox(
    "Select Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Data Scientist",
        "Machine Learning Engineer",
        "Web Developer",
        "Software Engineer"
    ]
)

experience = st.sidebar.selectbox(
    "Experience Level",
    ["Beginner", "Intermediate", "Advanced"]
)

category = st.sidebar.selectbox(
    "Interview Category",
    ["Technical", "Behavioral", "Mixed"]
)

if st.sidebar.button("Generate Interview Questions", use_container_width=True):
    with st.spinner("Generating questions with Qwen 2.5..."):
        st.session_state.questions_text = generate_questions(role, experience, category)
        st.session_state.evaluation_text = ""

# Main Layout: Two columns (Questions on left, Answer & Feedback on right)
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("1. Generated Interview Questions")
    if st.session_state.questions_text:
        st.markdown(st.session_state.questions_text)
    else:
        st.info("Configure your role on the left sidebar and click **Generate Interview Questions** to begin.")

with col2:
    st.subheader("2. Submit Your Answer")
    selected_question = st.text_input(
        "Paste or type the question you are answering:",
        placeholder="e.g., What is the difference between a list and a tuple in Python?"
    )

    user_answer = st.text_area(
        "Your Answer:",
        height=180,
        placeholder="Write your detailed answer here..."
    )

    if st.button("Evaluate My Answer", type="primary"):
        if not selected_question.strip() or not user_answer.strip():
            st.warning("Please enter both the question and your answer before evaluating.")
        else:
            with st.spinner("Evaluating your answer..."):
                st.session_state.evaluation_text = evaluate_answer(
                    role=role,
                    question=selected_question,
                    answer=user_answer
                )

    if st.session_state.evaluation_text:
        st.divider()
        st.subheader("3. AI Evaluation & Feedback")
        st.markdown(st.session_state.evaluation_text)