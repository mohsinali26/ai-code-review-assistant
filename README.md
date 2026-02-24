# AI Code Review Assistant

## Problem Statement

High-velocity engineering teams often face review fatigue, inconsistent feedback, and architectural drift. In large mobile systems handling real-time state, concurrency, and network operations, subtle mistakes can slip into production.

Manual code review remains critical but is limited by human attention and time constraints.

## Solution Overview

This project introduces a lightweight AI-powered pre-review assistant for Kotlin Android code.

The assistant evaluates snippets across five categories:

- Architecture issues
- Concurrency risks
- Maintainability improvements
- Testability concerns
- Performance observations

It returns structured, constrained feedback to augment — not replace — human reviewers.

## Why Code Review?

Code review is a high-leverage intervention point in the engineering lifecycle. Improving pre-review quality reduces cognitive load, increases consistency, and accelerates iteration speed across teams.

## Architecture

User input flows through a Streamlit interface into a constrained LLM prompt. The model returns strictly structured JSON output, which is parsed and rendered into categorized sections.

See `architecture.md` for details.

## Design Principles

- AI as augmentation, not automation
- Structured outputs over free-form responses
- Limited feedback volume for high signal density
- Explicit constraints to reduce hallucination risk

## Limitations

- Snippet-level analysis only
- No repository-wide context awareness
- Dependent on LLM response consistency

## Future Enhancements

- GitHub PR bot integration
- Diff-aware review pipeline
- Internal model fine-tuning on organization codebase
- Engineering quality metrics dashboard
- Automated lint rule generation from recurring patterns

## How to Run

1. Install dependencies:

pip install -r requirements.txt

2. Set your OpenAI API key:

export OPENAI_API_KEY=your_key_here

3. Run:

streamlit run app.py