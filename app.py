import os
import streamlit as st

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #101827, #1e293b);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: bold;
    color: #38bdf8;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    margin-bottom: 30px;
}

.stChatMessage {
    background-color: #263449;
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 12px;
}

.stChatInput textarea {
    background-color: #263449;
    color: white;
}

</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_model():
    return ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.7,
        api_key=os.getenv("GROQ_API_KEY")
    )

llm = load_model()


if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(
            content="You are a very helpful AI assistant."
        )
    ]

st.markdown(
    '<div class="main-title">🤖 My AI Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your intelligent AI assistant ✨</div>',
    unsafe_allow_html=True
)

with st.sidebar:
    st.title("⚙️ Settings")

    st.write("Welcome to My AI Chatbot!")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = [
            SystemMessage(
                content="You are a very helpful AI assistant."
            )
        ]
        st.rerun()

    st.markdown("---")
    st.caption("Powered by Groq + LangChain")

for message in st.session_state.messages[1:]:

    if isinstance(message, HumanMessage):
        with st.chat_message("user", avatar="👤"):
            st.markdown(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(message.content)

user_input = st.chat_input("Ask me anything...")

if user_input:

    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    st.session_state.messages.append(
        HumanMessage(content=user_input)
    )

    with st.chat_message("assistant", avatar="🤖"):

        with st.spinner("Thinking... 💭"):

            try:
                response = llm.invoke(
                    st.session_state.messages
                )

                answer = response.content

                st.markdown(answer)

                st.session_state.messages.append(
                    AIMessage(content=answer)
                )

            except Exception as e:
                st.error(f"Error: {e}")
