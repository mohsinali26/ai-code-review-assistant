# Architecture Overview

## High-Level Flow

User → Streamlit UI → LLM API → Structured JSON Response → Categorized Rendering

## Components

### 1. UI Layer (Streamlit)
- Accepts Kotlin code input
- Triggers review action
- Displays categorized results

### 2. Prompt Engine
- Enforces strict JSON schema
- Limits output verbosity
- Constrains model behavior

### 3. LLM Inference Layer
- Uses GPT model
- Low temperature for consistency
- Structured output to reduce hallucination

### 4. Output Parser
- Parses JSON response
- Renders categorized feedback
- Handles fallback if parsing fails

## Design Decisions

- Structured JSON ensures machine-readable output.
- Limited items per category increase signal density.
- No automatic PR blocking to avoid over-reliance on AI.
- Prototype scope limited to snippet-level analysis.

## Scalability Plan

Production-ready evolution could include:

- GitHub PR bot integration
- Diff-based analysis instead of full file
- On-prem or VPC model deployment for code privacy
- Embedding-based context awareness across repository
- Team-specific architectural rule enforcement

## Risks

- LLM hallucinations
- Context window limits
- Inconsistent outputs across model versions
- Proprietary code exposure

## Mitigations

- Human validation loop
- Model response logging
- Fine-tuned internal model
- Secure internal deployment