from pathlib import Path
from html import escape

import requests
import streamlit as st
import streamlit.components.v1 as components


# 1. APPLICATION CONFIGURATION

BASE = Path(__file__).resolve().parent

st.set_page_config(
    page_title="AI Interview Simulator",
    page_icon="🎯",
    layout="wide"
)

st.title("AI Interview Simulator")
st.write("Practice. Improve. Succeed.")


# 2. OLLAMA CONFIGURATION

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = "qwen2.5:3b"


# 3. FUNCTION TO CONTACT THE AI

def ask_ai(prompt):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"]


# 4. USER INPUTS

st.header("Start Your Interview")

field = st.selectbox(
    "Choose your professional field:",
    ["Marketing", "Management", "Finance",
     "Human Resources", "Business"]
)

level = st.selectbox(
    "Experience level:",
    ["Beginner", "Intermediate", "Advanced"]
)


# 5. GENERATE A QUESTION

if st.button("Generate Interview Question"):

    prompt = f"""
    You are a professional interview coach.
    Generate one interview question for {field}.
    Candidate level: {level}.
    Ask only one question.
    """

    try:
        with st.spinner("Generating question..."):
            question = ask_ai(prompt)

        st.session_state["question"] = question
        st.session_state.pop("feedback", None)

    except requests.RequestException:
        st.error("Cannot connect to Ollama. Check that it is running.")

    except (ValueError, KeyError):
        st.error("Invalid response from the AI model.")


# 6. DISPLAY QUESTION AND COLLECT ANSWER

if "question" in st.session_state:

    st.subheader("Your Interview Question")
    st.info(st.session_state["question"])

    answer = st.text_area(
        "Write your answer:",
        max_chars=2000
    )

    if st.button("Evaluate My Answer"):

        if not answer.strip():
            st.warning("Please enter your answer.")

        else:

            prompt = f"""
            You are a professional interview coach.

            Field: {field}
            Level: {level}

            Question: {st.session_state["question"]}

            Candidate answer: {answer}

            Provide educational feedback including:
            1. Score out of 10.
            2. Strengths.
            3. Weaknesses.
            4. Suggestions for improvement.
            5. An example of a better answer.

            Be constructive and clear.
            """

            try:
                with st.spinner("Analyzing your answer..."):
                    feedback = ask_ai(prompt)

                st.session_state["feedback"] = feedback

            except requests.RequestException:
                st.error("Cannot connect to Ollama.")

            except (ValueError, KeyError):
                st.error("Invalid response from the AI model.")


# 7. DISPLAY FEEDBACK USING HTML5 AND CSS3

if "feedback" in st.session_state:

    st.subheader("Educational Feedback")

    try:
        css = (BASE / "style.css").read_text(encoding="utf-8")
        template = (BASE / "index.html").read_text(encoding="utf-8")

        page = template.replace("/* CSS */", css)
        page = page.replace(
            "{{RESULT}}",
            escape(st.session_state["feedback"])
        )

        components.html(
            page,
            height=500,
            scrolling=True
        )

        st.download_button(
            "Download Feedback as HTML",
            data=page,
            file_name="interview_feedback.html",
            mime="text/html"
        )

    except OSError:
        st.error("Please check that index.html and style.css exist.")
