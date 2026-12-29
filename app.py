import streamlit as st
from openai import OpenAI
from datetime import datetime, timezone

st.set_page_config(page_title="BLUE AI", page_icon="🔵", layout="centered")

SYSTEM_PROMPT = """
You are BLUE AI, a helpful, concise, and intelligent public AI assistant.
Always be direct, clear, and polite.
If asked for the current date or time, note that you can provide UTC server time.
"""

if "OPENROUTER_API_KEY" not in st.secrets:
    st.error("Missing OPENROUTER_API_KEY in Streamlit Secrets.")
    st.stop()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=st.secrets["OPENROUTER_API_KEY"],
)

MODEL_NAME = "openrouter/free"

st.title("🔵 BLUE AI")
st.caption("Public AI Agent — Powered by OpenRouter Free Tier")

with st.sidebar:
    st.header("About BLUE AI")
    st.write("A custom public AI assistant hosted on Streamlit Community Cloud.")
    st.write(f"**Server Time (UTC):** {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')}")
    if st.button("Clear Chat"):
        st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask BLUE AI anything..."):
    if len(prompt) > 2000:
        st.warning("Please keep messages under 2,000 characters.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("BLUE AI is thinking..."):
            try:
                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=st.session_state.messages,
                )
                reply = response.choices[0].message.content
            except Exception as e:
                reply = f"Sorry, I hit a temporary limit or error. Please try again in a moment.\n\n*(Details: {e})*"
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
