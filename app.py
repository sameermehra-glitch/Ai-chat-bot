
import streamlit as st
import g4f

st.set_page_config(
    page_title="G4F AI Chat",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 G4F AI Chat")
st.caption("AI Chat powered by G4F")

# Sidebar settings
with st.sidebar:
    st.header("Settings")

    provider_name = st.selectbox(
        "Provider",
        ["KiloCode", "DeepSeek", "Gemini", "Pollinations"]
    )

    models = {
        "KiloCode": ["kilo-auto/free"],
        "DeepSeek": ["deepseek-chat", "deepseek-r1"],
        "Gemini": ["gemini-2.5-flash", "gemini-2.5-pro"],
        "Pollinations": ["openai"]
    }

    model = st.selectbox("Model", models[provider_name])

    if st.button("New Chat"):
        st.session_state.messages = []
        st.rerun()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Ask anything...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    provider = getattr(g4f.Provider, provider_name)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                response = g4f.ChatCompletion.create(
                    model=model,
                    provider=provider,
                    messages=st.session_state.messages,
                    stream=False
                )

                answer = str(response)

        except Exception as e:
            answer = f"Error: {type(e).__name__}: {e}"

        st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
