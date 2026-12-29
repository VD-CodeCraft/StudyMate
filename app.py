import builtins
import streamlit as st
from pypdf import PdfReader
from io import BytesIO
from google import genai
from google.genai import types
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

/* Main title */
h1 {
    font-family: 'Poppins', sans-serif;
    font-weight: 600;
    font-size: 48px;
    color: #285943;
}
.stApp {
    background-color: #E5F2E7;
    color: #254737;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='320' height='320' viewBox='0 0 320 320'%3E%3Cg fill='none' stroke='%23285943' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' opacity='0.35'%3E%3C!-- Open book --%3E%3Cpath d='M20 35 Q45 25 70 40 L70 75 Q45 60 20 70 Z M70 40 Q95 25 120 35 L120 70 Q95 60 70 75 Z M70 40 L70 75'/%3E%3C!-- Pencil --%3E%3Cpath d='M160 20 L175 35 L130 80 L115 65 Z M115 65 L110 85 L130 80 M160 20 L175 15 L185 25 L175 35'/%3E%3C!-- Sparkle --%3E%3Cpath d='M250 35 L255 50 L270 55 L255 60 L250 75 L245 60 L230 55 L245 50 Z'/%3E%3C!-- Light bulb --%3E%3Cpath d='M45 125 C25 125 20 150 35 165 L40 180 L60 180 L65 165 C80 150 65 125 45 125 Z M40 185 L60 185 M42 190 L58 190 M45 115 L45 105 M20 135 L10 130 M70 135 L80 130'/%3E%3C!-- Paper clip --%3E%3Cpath d='M115 130 L115 165 C115 185 145 185 145 165 L145 130 C145 115 125 115 125 130 L125 165 C125 175 135 175 135 165 L135 135'/%3E%3C!-- Star --%3E%3Cpath d='M230 125 L240 145 L262 148 L246 164 L250 186 L230 175 L210 186 L214 164 L198 148 L220 145 Z'/%3E%3C!-- Notebook --%3E%3Crect x='25' y='225' width='65' height='70' rx='5'/%3E%3Cpath d='M40 225 L40 295 M50 240 L75 240 M50 255 L75 255 M50 270 L75 270'/%3E%3C!-- Small cloud --%3E%3Cpath d='M130 260 C110 260 110 240 130 235 C135 215 165 220 170 235 C190 230 200 255 180 260 Z'/%3E%3C!-- Tiny stars --%3E%3Cpath d='M260 235 L264 245 L274 249 L264 253 L260 263 L256 253 L246 249 L256 245 Z M175 90 L179 100 L189 104 L179 108 L175 118 L171 108 L161 104 L171 100 Z'/%3E%3C/g%3E%3C/svg%3E");

    background-repeat: repeat;
    background-size: 320px 320px;
    background-attachment: fixed;
}

h1, h2, h3 {
    color: #285943;
}

label, .stMarkdown, p {
    color: #254737;
}

/* Buttons */
.stButton > button {
    background-color: #8DBF9F;
    color: #173D2D;
    border: 1px solid #72A987;
    border-radius: 10px;
}

.stButton > button:hover {
    background-color: #629B78;
    color: white;
}

/* Text input */
.stTextInput input {
    background-color: #F8FCF8;
    color: #254737;
    border: 1px solid #9FC9A8;
    border-radius: 8px;
}
/* Extracted Text box */
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border: 1px solid #9FC9A8;
    border-radius: 10px;
}
/* PDF uploader outer box */
div[data-testid="stFileUploader"] {
    background-color: #D9EEDD;
    border: 1px solid #9FC9A8;
    border-radius: 12px;
    padding: 12px;
}

/* PDF uploader inner drop area */
div[data-testid="stFileUploaderDropzone"] {
    background-color: #F1F8F2;
    border: 1px dashed #82B58F;
    border-radius: 10px;
}

/* Upload button */
div[data-testid="stFileUploaderDropzone"] button {
    background-color: #78AD89;
    color: white;
    border: 1px solid #629B78;
}

/* Uploader text */
div[data-testid="stFileUploader"] label,
div[data-testid="stFileUploader"] small {
    color: #254737 !important;
}
/* Name prompt box */
div[data-testid="stAlert"],
div[data-testid="stAlert"] > div {
    background: #FFFFFF !important;
    color: #254737 !important;
    border: 1px solid #C6DEC9 !important;
}

/* PDF uploader */
div[data-testid="stFileUploader"] section,
div[data-testid="stFileUploader"] [data-testid="stFileUploaderDropzone"] {
    background: #FFFFFF !important;
    color: #254737 !important;
}

/* Upload button */
div[data-testid="stFileUploader"] button {
    background: #FFFFFF !important;
    color: #254737 !important;
    border: 1px solid #9FC9A8 !important;
}
</style>
""", unsafe_allow_html=True)
st.title("StudyMate")
if "messages" not in st.session_state:
    st.session_state.messages = []
st.write("Your personal AI study assistant!")
st.subheader("Welcome to StudyMate!")

student_name = st.text_input(
    "What should I call you?"
)

if student_name.strip():
    st.success(f"Hey {student_name}! Welcome aboard! 😊")
else:
    st.info("Enter your name to get started!")

uploaded_file = st.file_uploader("Upload your study PDF", type="pdf")

if uploaded_file is not None:

    reader = PdfReader(BytesIO(uploaded_file.getvalue()))

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    st.subheader("Your Study Notes")
    st.text_area("Extracted Text", text, height=250)
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])
    st.subheader("Ask a Question")

    answer_mode = st.radio(
    "How should I answer?",
    ["From my PDF", "Use general knowledge"]
    )

    question = st.text_input("Ask Your AI Buddy anything!")
    if st.button("Get Answer"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            st.session_state.messages.append({
            "role": "user",
            "content": question
        })
            with st.spinner("Finding the answer..."):
                try:
                    client = genai.Client(
                        api_key=st.secrets["GEMINI_API_KEY"],
                        http_options=types.HttpOptions(timeout=30000)
                    )
                    if answer_mode == "From my PDF":
                        prompt = (
                            "Answer using only the notes below. " 
                            "If the answer is not in the notes, say so. "
                            f"Address the student as {student_name}. "
                            "Be friendly, patient, supportive and encouraging. "
                            "Explain difficult concepts in simple language. "
                            "If the student is confused, break the explanation into smaller steps. "
                            "Be friendly, patient, supportive and encouraging. "
                            "Appreciate the student's efforts and progress. "
                            "If the student makes a mistake, gently correct them without judging. "
                            "If the student feels tired or discouraged, respond with empathy and suggest a small manageable break or step. "
                            "Never shame, pressure or discourage the student. "
                            "Never make the student feel bad for asking questions.\n\n"
                            "If the answer is not in the notes, say so.\n\n"
                            "NOTES:\n" + text +
                            "\n\nQUESTION:\n" + question
                        )
                    else:

                        prompt = (

                            "You are StudyMate AI, a helpful and knowledgeable AI study assistant. "

                            "Answer the student's question using your general knowledge. "

                            "Do not restrict your answer to the uploaded PDF or the notes provided. "

                            "You may use your own knowledge to answer questions about any topic, "

                            "even if the information is not mentioned in the PDF. "

                            "If the question is related to the PDF, you may use the PDF as additional context, "

                            "but do not limit your answer to it. "

                            "If the question is unrelated to the PDF, answer it normally using your general knowledge. "

                            f"Address the student as {student_name}. "

                            "Be friendly, patient, supportive and encouraging. "

                            "Explain difficult concepts in simple language. "

                            "If the student is confused, break the explanation into smaller steps. "

                            "Appreciate the student's efforts and progress. "

                            "If the student makes a mistake, gently correct them without judging. "

                            "If the student feels tired or discouraged, respond with empathy and suggest a small manageable break or step. "

                            "Never shame, pressure or discourage the student. "

                            "Never make the student feel bad for asking questions. "

                            "Answer the question directly and accurately. "

                            "If you are unsure about an answer, be honest about it.\n\n"

                            "NOTES (optional context):\n" + text +

                            "\n\nQUESTION:\n" + question

                        )

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response.text
                    })

                    st.rerun()

                except builtins.Exception as e:
                    error_message = builtins.str(e)

                    if "504" in error_message or "DEADLINE_EXCEEDED" in error_message:
                        st.error(
                            "The AI is taking too long to respond. "
                            "Please try again later."
                        )
                    elif "503" in error_message or "UNAVAILABLE" in error_message:
                        st.error(
                            "The AI service is temporarily unavailable. "
                            "Please try again later."
                        )
                    else:
                        st.error(f"Something went wrong: {e}")

    if st.button("Generate Summary"):

        if not text.strip():
            st.warning("No text found in this PDF.")

        else:
            with st.spinner("AI is preparing your summary..."):

                try:
                    client = genai.Client(
                        api_key=st.secrets["GEMINI_API_KEY"],
                        http_options=types.HttpOptions(timeout=30000)
                    )

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=f"Summarize these notes in simple bullet points:\n{text}"
                    )

                    st.subheader("AI Summary")
                    st.write(response.text)

                except builtins.Exception as e:
                    error_message = builtins.str(e)

                    if "504" in error_message or "DEADLINE_EXCEEDED" in error_message:
                        st.error(
                            "The AI is taking too long to respond. "
                            "Please try again later."
                        )
                    elif "503" in error_message or "UNAVAILABLE" in error_message:
                        st.error(f"AI service unavailable. Details: {error_message}")
                    else:
                        st.error(f"Something went wrong: {e}")

    if st.button("Generate MCQs"):
        mcq_prompt = (
            "Create exactly 10 multiple-choice questions from these notes.\n"
            "Use this exact format for every question:\n\n"
            "**Question 1:** Write the question here\n\n"
            "A) Option one\n"
            "B) Option two\n"
            "C) Option three\n"
            "D) Option four\n\n"
            "**Correct Answer:** "
            "B) Correct option\n\n"
            "Keep each question and its options clearly separated. "
            "Use simple language and avoid duplicate questions.\n\n"
            "NOTES:\n" + text
        )
        with st.spinner("Generating MCQs..."):
            try:
                client = genai.Client(
                    api_key=st.secrets["GEMINI_API_KEY"],
                    http_options=types.HttpOptions(timeout=30000)
                )

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=mcq_prompt
                )

                st.subheader("Generated MCQs")
                with st.container(border=True):
                    st.markdown(response.text)

            except builtins.Exception as e:
                    error_message = builtins.str(e)

                    if "504" in error_message or "DEADLINE_EXCEEDED" in error_message:
                        st.error(
                            "The AI is taking too long to respond. "
                            "Please try again later."
                        )
                    elif "503" in error_message or "UNAVAILABLE" in error_message:
                        st.error(
                            "The AI service is temporarily unavailable. "
                            "Please try again later."
                        )
                    else:
                        st.error(f"Something went wrong: {e}")

    if st.button("Generate Flashcards"):
        flashcard_prompt = (
            "Create exactly 5 study flashcards from these notes.\n"
            "Use this exact format for every flashcard:\n\n"
            "**Flashcard 1**\n"
            "**Question:** Write a short question\n\n"
            "**Answer:** Write a clear, simple answer\n\n"
            "Separate each flashcard clearly. "
            "Use simple language and cover important concepts. "
            "Avoid duplicate questions.\n\n"
            "NOTES:\n" + text[:5000]
        )

        with st.spinner("Generating flashcards..."):
            try:
                client = genai.Client(
                    api_key=st.secrets["GEMINI_API_KEY"],
                    http_options=types.HttpOptions(timeout=30000)
                )

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=flashcard_prompt,
                    config=types.GenerateContentConfig(
                        max_output_tokens=1000
                    )
                )
                

                st.subheader("Generated Flashcards")

                flashcards = response.text.split("**Flashcard")

                for i, flashcard in builtins.enumerate(flashcards[1:], start=1):
                    with st.container(border=True):
                        st.markdown(f"### Flashcard {i}")
                        st.markdown(flashcard)
            except builtins.Exception as e:
                    error_message = builtins.str(e)

                    if "504" in error_message or "DEADLINE_EXCEEDED" in error_message:
                        st.error(
                            "The AI is taking too long to respond. "
                            "Please try again later."
                        )
                    elif "503" in error_message or "UNAVAILABLE" in error_message:
                        st.error(
                            "The AI service is temporarily unavailable. "
                            "Please try again later."
                        )
                    else:
                        st.error(f"Something went wrong: {e}")