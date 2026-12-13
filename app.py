from datetime import datetime
from pathlib import Path
import pandas as pd
import streamlit as st
from modules.questions import generate_questions, parse_questions
from modules.evaluator import evaluate_answer, parse_scores

HISTORY_PATH = Path("data/interview_history.csv")
COLUMNS = [
    "Date",
    "Job_Role",
    "Experience",
    "Technical_Score",
    "Communication_Score",
    "Overall_Score",
]

st.set_page_config(
    page_title="PrepAI - AI Mock Interview Simulator",
    page_icon="🎯",
    layout="wide",
)


def init_history_file():
    HISTORY_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not HISTORY_PATH.exists() or HISTORY_PATH.stat().st_size == 0:
        pd.DataFrame(columns=COLUMNS).to_csv(HISTORY_PATH, index=False)


def load_history():
    init_history_file()
    df = pd.read_csv(HISTORY_PATH)
    for col in ["Technical_Score", "Communication_Score", "Overall_Score"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def save_attempt(role, experience, tech_score, comm_score, overall_score):
    df = load_history()
    new_row = pd.DataFrame(
        [
            {
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Job_Role": role,
                "Experience": experience,
                "Technical_Score": tech_score,
                "Communication_Score": comm_score,
                "Overall_Score": overall_score,
            }
        ],
        columns=COLUMNS,
    )
    updated = pd.concat([df, new_row], ignore_index=True)
    updated.to_csv(HISTORY_PATH, index=False)


st.title("🎯 PrepAI – AI Mock Interview Simulator")
st.write("Practice role-specific interviews, get instant AI scoring, and track your progress.")

if "questions_text" not in st.session_state:
    st.session_state.questions_text = ""
if "parsed_questions" not in st.session_state:
    st.session_state.parsed_questions = []
if "evaluation_text" not in st.session_state:
    st.session_state.evaluation_text = ""
if "latest_scores" not in st.session_state:
    st.session_state.latest_scores = None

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
        "Software Engineer",
    ],
)

experience = st.sidebar.selectbox(
    "Experience Level",
    ["Beginner", "Intermediate", "Advanced"],
)

category = st.sidebar.selectbox(
    "Interview Category",
    ["Technical", "Behavioral", "Mixed"],
)

if st.sidebar.button("Generate Interview Questions", use_container_width=True):
    with st.spinner("Generating questions with Qwen 2.5..."):
        raw_questions = generate_questions(role, experience, category)
        st.session_state.questions_text = raw_questions
        st.session_state.parsed_questions = parse_questions(raw_questions)
        st.session_state.evaluation_text = ""
        st.session_state.latest_scores = None

tab_interview, tab_dashboard = st.tabs(["🎤 Mock Interview", "📊 Performance Dashboard"])

with tab_interview:
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("1. Generated Interview Questions")
        if st.session_state.questions_text:
            st.markdown(st.session_state.questions_text)
        else:
            st.info("Select your configuration on the sidebar and click **Generate Interview Questions**.")

    with col2:
        st.subheader("2. Submit Your Answer")

        if st.session_state.parsed_questions:
            selected_question = st.selectbox(
                "Choose a generated question:",
                st.session_state.parsed_questions,
            )
            custom_question = st.text_input(
                "Or override with a custom question (optional):",
                placeholder="Leave blank to answer the selected question above",
            )
            question_to_evaluate = custom_question.strip() if custom_question.strip() else selected_question
        else:
            question_to_evaluate = st.text_input(
                "Question you are answering:",
                placeholder="Generate questions on the left or type a question here...",
            )

        user_answer = st.text_area(
            "Your Answer:",
            height=180,
            placeholder="Explain your approach, architecture, or technical reasoning clearly...",
        )

        if st.button("Evaluate & Save Answer", type="primary"):
            if not question_to_evaluate.strip() or not user_answer.strip():
                st.warning("Please select or enter a question and write your answer first.")
            else:
                with st.spinner("Evaluating your answer and saving to history..."):
                    eval_out = evaluate_answer(role, question_to_evaluate, user_answer)
                    tech, comm, overall = parse_scores(eval_out)
                    save_attempt(role, experience, tech, comm, overall)
                    st.session_state.evaluation_text = eval_out
                    st.session_state.latest_scores = (tech, comm, overall)

        if st.session_state.evaluation_text:
            st.divider()
            st.subheader("3. Scores & AI Feedback")
            if st.session_state.latest_scores:
                t_score, c_score, o_score = st.session_state.latest_scores
                m1, m2, m3 = st.columns(3)
                m1.metric("Technical Score", f"{t_score}/10")
                m2.metric("Communication Score", f"{c_score}/10")
                m3.metric("Overall Score", f"{o_score}/10")
            st.markdown(st.session_state.evaluation_text)

with tab_dashboard:
    st.subheader("Interview Performance History")
    history_df = load_history()

    if history_df.empty:
        st.info("No completed evaluations yet. Complete an evaluation in the **Mock Interview** tab to see your analytics.")
    else:
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Total Attempts", len(history_df))
        k2.metric("Avg Technical", f"{history_df['Technical_Score'].mean():.1f}/10")
        k3.metric("Avg Communication", f"{history_df['Communication_Score'].mean():.1f}/10")
        k4.metric("Avg Overall", f"{history_df['Overall_Score'].mean():.1f}/10")

        st.markdown("### Score Progression Across Attempts")
        chart_df = history_df[["Technical_Score", "Communication_Score", "Overall_Score"]].copy()
        chart_df.index = [f"Attempt {i + 1}" for i in range(len(chart_df))]
        st.line_chart(chart_df)

        st.markdown("### Logged Attempts")
        st.dataframe(history_df, use_container_width=True)

        if st.button("Clear History"):
            pd.DataFrame(columns=COLUMNS).to_csv(HISTORY_PATH, index=False)
            st.rerun()