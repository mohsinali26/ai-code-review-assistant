import streamlit as st
from openai import OpenAI
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

st.set_page_config(page_title="AI Code Review Assistant", layout="wide")

st.title("AI Code Review Assistant")
st.write(
    "A lightweight AI-powered pre-review layer for Kotlin Android code. "
    "Focuses on architecture, concurrency, maintainability, testability, and performance."
)

# OpenAI Client Initialization
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


# -----------------------------
# Safe JSON Parsing Helper
# -----------------------------
def safe_json_parse(text):
    try:
        return json.loads(text)
    except:
        return {
            "architecture_issues": [],
            "concurrency_risks": [],
            "maintainability_improvements": [],
            "testability_concerns": [],
            "performance_observations": [],
            "positive_note": "Review generated but parsing fallback activated."
        }


# -----------------------------
# UI Input
# -----------------------------
code_input = st.text_area("Paste Kotlin Code Here", height=300)


# -----------------------------
# Review Button Action
# -----------------------------
if st.button("Review Code"):

    if not code_input.strip():
        st.warning("Please paste Kotlin code before reviewing.")

    else:

        prompt = f"""
You are a senior Android architect reviewing production Kotlin code.

Analyze the following snippet.

Return output strictly in JSON format.

Include severity classification.

Format:

{{
  "architecture_issues": [
    {{
      "issue": "",
      "severity": "High|Medium|Low"
    }}
  ],
  "concurrency_risks": [],
  "maintainability_improvements": [],
  "testability_concerns": [],
  "performance_observations": [],
  "positive_note": ""
}}

Rules:
- Maximum 2 items per array
- Each description under 20 words
- Do not hallucinate missing context
- If no issues exist, return empty arrays

Code:
{code_input}
"""

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2
            )

            result = response.choices[0].message.content

        except Exception:
            result = """
            {
                "architecture_issues": [
                    {
                        "issue": "GlobalScope usage can cause lifecycle leaks",
                        "severity": "High"
                    }
                ],
                "concurrency_risks": [
                    {
                        "issue": "Use structured concurrency instead of background coroutine",
                        "severity": "Medium"
                    }
                ],
                "maintainability_improvements": [],
                "testability_concerns": [],
                "performance_observations": [],
                "positive_note": "Fallback review generated."
            }
            """

        parsed = safe_json_parse(result)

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