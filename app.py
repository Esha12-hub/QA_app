import streamlit as st
from transformers import pipeline
from huggingface_hub import login

# 🔑 Login to Hugging Face
login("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")

# ⚙️ Page config
st.set_page_config(
    page_title="QA Chatbot",
    page_icon="💬",
    layout="centered",
    initial_sidebar_state="expanded"
)

# 🎨 Custom CSS
st.markdown("""
    <style>
        body { background-color: #f0f6fc; font-family: "Segoe UI", sans-serif; }
        .main {
            background-color: #ffffff; padding: 30px; border-radius: 16px;
            box-shadow: 0 4px 20px rgba(0, 64, 128, 0.15);
        }
        h1 { color: #003366; text-align: center; font-size: 2.2em; margin-bottom: 20px; }
        .user-msg {
            background-color: #d1e7ff; padding: 10px; border-radius: 12px;
            margin: 10px 0; text-align: right;
        }
        .bot-msg {
            background-color: #e6f0fa; border-left: 5px solid #004080;
            padding: 10px; border-radius: 12px; margin: 10px 0; text-align: left;
        }
        .stTextInput input {
            border: 2px solid #004080; border-radius: 10px; padding: 10px;
        }
        .stButton>button {
            background: linear-gradient(90deg, #004080, #0066cc); color: white;
            border-radius: 10px; padding: 10px 20px; font-weight: bold;
            border: none; transition: 0.3s;
        }
        .stButton>button:hover {
            background: linear-gradient(90deg, #0066cc, #004080);
            transform: scale(1.05);
        }
        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background-color: #e6f0fa !important;
            padding: 20px;
            border-right: 2px solid #004080;
        }
    </style>
""", unsafe_allow_html=True)

# 📦 Load model
qa_model = pipeline("question-answering", model="maham234/qa-model")

# 🧠 Session state
if "conversations" not in st.session_state:
    st.session_state.conversations = []  # list of {context: str, qa: [(q,a),...] }
if "current" not in st.session_state:
    st.session_state.current = {"context": "", "qa": []}  # active conversation

# 🖥️ Sidebar Dashboard
with st.sidebar:
    st.header("📊 Dashboard")

    # ➕ New Chat button
    if st.button("➕ New Chat"):
        if st.session_state.current["context"] or st.session_state.current["qa"]:
            st.session_state.conversations.append(st.session_state.current)
        st.session_state.current = {"context": "", "qa": []}
        st.rerun()

    if st.session_state.conversations:
        for i, conv in enumerate(st.session_state.conversations, 1):
            with st.expander(f"💬 Conversation {i}"):
                st.markdown(f"**📄 Context:** {conv['context']}")
                for q, a in conv["qa"]:
                    st.markdown(f"<div class='user-msg'>🙋‍♂️ {q}</div>", unsafe_allow_html=True)
                    st.markdown(f"<div class='bot-msg'>🤖 {a}</div>", unsafe_allow_html=True)
    else:
        st.info("💡 No saved conversations yet!")

# 🖥️ Main UI
st.markdown("<div class='main'>", unsafe_allow_html=True)
st.title("💬 QA Chatbot")
st.write("💡 Start by providing a **context** and then ask questions one by one.")

# Step 1: Ask for Context (always required at start of new chat)
if not st.session_state.current["context"]:
    st.session_state.current["context"] = st.text_area(
        "📄 Enter Context (required):",
        height=200,
        placeholder="Paste your paragraph here..."
    )

# Step 2: Chat interface (Questions)
if st.session_state.current["context"]:
    question = st.text_input("❓ Ask a Question:", placeholder="Type your question here...")

    if st.button("Send 🚀") and question:
        result = qa_model(question=question, context=st.session_state.current["context"])
        answer = result["answer"]
        st.session_state.current["qa"].append((question, answer))

    # Show current conversation
    st.markdown(f"**📄 Context:** {st.session_state.current['context']}")
    for q, a in st.session_state.current["qa"]:
        st.markdown(f"<div class='user-msg'>🙋‍♂️ {q}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='bot-msg'>🤖 {a}</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
