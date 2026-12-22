
# STEP 9: STREAMLIT CHATBOT INTERFACE

import streamlit as st

from main import collection, ask_question

# PAGE CONFIGURATION

st.set_page_config(
    page_title="CareerCraft AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CUSTOM CSS

st.markdown("""
<style>

.stApp {
    background: #F5F7FB;
}

header {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #172554;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #64748B;
    font-size: 16px;
    margin-bottom: 30px;
}

[data-testid="stChatMessage"] {
    background: white;
    border-radius: 15px;
    padding: 15px;
    border: 1px solid #E2E8F0;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border-radius: 15px;
}

[data-testid="stSidebar"] {
    background: #111827;
}

[data-testid="stSidebar"] * {
    color: white;
}

.stButton button {
    border-radius: 10px;
    border: 1px solid #CBD5E1;
    font-weight: 600;
    width: 100%;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# SIDEBAR

with st.sidebar:

    st.markdown("# 🎓 CareerCraft AI")

    st.caption("Your Personal Career Assistant")

    st.divider()

    st.markdown("### 📚 Knowledge Base")

    st.success("Knowledge Base Connected")

    st.metric(
        "Total Documents",
        collection.count()
    )

    st.divider()

    st.markdown("### 💬 Quick Topics")

    topics = [
        "Python Course",
        "Data Science Course",
        "Course Fees",
        "Admission Process",
        "Placement Support"
    ]

    for topic in topics:

        if st.button(topic, key=topic):
            st.session_state.pending_question = (
                f"Tell me about {topic}"
            )

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.session_state.pending_question = None
        st.rerun()

    st.markdown("---")

    st.markdown("### 📞 Contact Us")

    st.write("+91 8006223390")

    st.caption("Lal Kuan, Ghaziabad")


# MAIN HEADER

st.markdown(
    '<div class="main-title">Welcome to CareerCraft! 👋</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask anything about our courses, fees, admissions and career guidance.'
    '</div>',
    unsafe_allow_html=True
)


# WELCOME MESSAGE

if len(st.session_state.messages) == 0:

    st.info(
        "Hello! I am CareerCraft AI. "
        "How can I help you today?"
    )

    st.markdown("### ✨ Suggested Questions")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("🐍 Python Course Details"):
            st.session_state.pending_question = (
                "Tell me about Python course"
            )

        if st.button("💰 Course Fees"):
            st.session_state.pending_question = (
                "What are the course fees?"
            )

    with col2:

        if st.button("📝 Admission Process"):
            st.session_state.pending_question = (
                "Explain the admission process"
            )

        if st.button("🚀 Placement Support"):
            st.session_state.pending_question = (
                "Tell me about placement support"
            )


# DISPLAY CHAT HISTORY

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# PROCESS QUESTION

def process_question(question):

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    try:

        with st.spinner("CareerCraft AI is thinking..."):

            answer = ask_question(question)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:

        st.error(f"Something went wrong: {e}")

    st.rerun()


# CHAT INPUT

question = st.chat_input(
    "Ask anything about courses, fees or admission..."
)

if question and question.strip():

    process_question(question.strip())


# HANDLE SUGGESTED QUESTIONS

if st.session_state.pending_question:

    pending = st.session_state.pending_question

    st.session_state.pending_question = None

    process_question(pending)


# FOOTER

st.markdown("---")

st.caption(
    "🎓 CareerCraft Technologies | "
    "Your Future, Our Guidance"
)
