import streamlit as st
import openai
import json
import os

st.set_page_config(page_title="AI Code Review Assistant", layout="wide")

st.title("AI Code Review Assistant")
st.write(
    "A lightweight AI-powered pre-review layer for Kotlin Android code. "
    "Focuses on architecture, concurrency, maintainability, testability, and performance."
)

openai.api_key = os.getenv("OPENAI_API_KEY")

code_input = st.text_area("Paste Kotlin Code Here", height=300)

if st.button("Review Code"):

    if not code_input.strip():
        st.warning("Please paste Kotlin code before reviewing.")
    else:
        prompt = f"""
You are a senior Android architect reviewing production Kotlin code.

Analyze the following snippet.

Return output strictly in this JSON format:

{{
  "architecture_issues": [],
  "concurrency_risks": [],
  "maintainability_improvements": [],
  "testability_concerns": [],
  "performance_observations": [],
  "positive_note": ""
}}

Rules:
- Maximum 2 items per array
- Each item under 20 words
- Be precise and actionable
- Do not assume missing context
- If no issues, return empty array

Code:
{code_input}
"""

        try:
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
            )

            result = response["choices"][0]["message"]["content"]

            parsed = json.loads(result)

            st.subheader("Review Results")

            st.write("### Architecture Issues")
            st.json(parsed.get("architecture_issues", []))

            st.write("### Concurrency Risks")
            st.json(parsed.get("concurrency_risks", []))

            st.write("### Maintainability Improvements")
            st.json(parsed.get("maintainability_improvements", []))

            st.write("### Testability Concerns")
            st.json(parsed.get("testability_concerns", []))

            st.write("### Performance Observations")
            st.json(parsed.get("performance_observations", []))

            st.write("### Positive Note")
            st.success(parsed.get("positive_note", ""))

        except Exception as e:
            st.error(f"Error during review: {str(e)}")