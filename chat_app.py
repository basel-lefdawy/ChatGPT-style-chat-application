import streamlit as st

st.set_page_config(page_title="Mock ChatGPT App", page_icon="💬")

st.title("💬 Mock ChatGPT-Style Chat App")
st.caption("This app uses local mock responses only. No external LLMs or APIs.")

def generate_mock_response(user_message):
    user_message = user_message.lower()

    if "hello" in user_message or "hi" in user_message:
        return "Hello! 👋 How can I help you today?"
    elif "name" in user_message:
        return "I am a mock assistant built with Streamlit."
    elif "streamlit" in user_message:
        return "Streamlit is a Python framework used to build simple web apps quickly."
    elif "api" in user_message or "llm" in user_message:
        return "This app does not use any external API or LLM. Responses are generated locally."
    else:
        return f"You said: '{user_message}'. This is a local mock response."

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    assistant_response = generate_mock_response(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": assistant_response
    })

    with st.chat_message("assistant"):
        st.write(assistant_response)