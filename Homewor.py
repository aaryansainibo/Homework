import streamlit as st
from google import genai

# Page config
st.set_page_config(page_title="Homework Helper", page_icon="📚")

# Configure API
try:
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
except Exception as e:
    st.error(f"API Setup Error: {e}")
    st.stop()

# UI
st.title("📚 AI Homework Helper")
st.markdown("### Don't just get the answer. Understand the logic.")

subject = st.selectbox(
    "Select Subject:",
    ["Math", "Physics", "Chemistry", "History", "Other"]
)

question = st.text_area(
    "Paste your question here:",
    placeholder="e.g., Explain why the sky is blue."
)

# Button logic
if st.button("Guide Me"):
    if question.strip():
        with st.spinner("Preparing a lesson..."):
            try:
                prompt = f"""
You are a kind and expert {subject} tutor.

The student has this question:
{question}

Do NOT just give the final answer immediately.

1. Explain the Core Concept simply
2. Provide Step-by-Step Logic
3. Give a Follow-up Question

Use clear headings and highlight key terms.
"""

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                st.markdown("---")

                if response and response.text:
                    st.markdown(response.text)
                else:
                    st.error("No response generated.")

            except Exception as e:
                st.error(f"Generation Error: {e}")
    else:
        st.warning("Please enter a question!")
