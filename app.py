import streamlit as st
import google.generativeai as genai

st.title("Study Helper — Multi-Agent System")
st.write("Three AI agents work together to generate a question, grade your answer, and explain concepts you get wrong.")

# Configure Gemini using a securely stored key
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-flash-lite-latest")

class Agent:
    def __init__(self, name, role_instructions):
        self.name = name
        self.role_instructions = role_instructions

    def act(self, user_input):
        full_prompt = f"{self.role_instructions}\n\nTask: {user_input}"
        response = model.generate_content(full_prompt)
        return response.text

question_agent = Agent(
    name="Question Generator",
    role_instructions="You are an expert teacher. Generate one clear practice question for the given topic."
)

grader_agent = Agent(
    name="Grader",
    role_instructions="You are a strict but fair grader. Given a question and a student's answer, say if it's correct and explain briefly why."
)

explainer_agent = Agent(
    name="Explainer",
    role_instructions="You are a patient tutor. Given a question and why the student's answer was wrong, explain the correct concept in simple, encouraging terms with a small example."
)

# --- Streamlit's "memory" across clicks ---
if "question" not in st.session_state:
    st.session_state.question = None
if "asked_questions" not in st.session_state:
    st.session_state.asked_questions = []

topic = st.text_input("What topic do you want to study?")

if st.button("Generate Question"):
    avoid_text = ""
    if st.session_state.asked_questions:
        avoid_text = f"\n\nDo not repeat these previous questions: {st.session_state.asked_questions}"
    st.session_state.question = question_agent.act(topic + avoid_text)
    st.session_state.asked_questions.append(st.session_state.question)

if st.session_state.question:
    st.subheader("Question")
    st.write(st.session_state.question)

    your_answer = st.text_area("Your answer")

    if st.button("Submit Answer"):
        grading_prompt = f"Question: {st.session_state.question}\n\nStudent's answer: {your_answer}"
        feedback = grader_agent.act(grading_prompt)
        st.subheader("Feedback")
        st.write(feedback)

        if "incorrect" in feedback.lower():
            explain_prompt = f"Question: {st.session_state.question}\n\nWhy the student was wrong: {feedback}"
            explanation = explainer_agent.act(explain_prompt)
            st.subheader("Explanation")
            st.write(explanation)
