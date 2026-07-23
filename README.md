# Study Helper — Multi-Agent System

A collaborative multi-agent AI system that helps students study through active recall — combining question generation, grading, and teaching in one automated loop.

## How it works
Three specialized AI agents collaborate, each with a distinct role:
- **Question Generator Agent** — creates a practice question on a given topic
- **Grader Agent** — evaluates the student's answer and determines if it's correct
- **Explainer Agent** — if the answer is wrong, explains the correct concept in simple, encouraging terms

The agents pass information to each other in sequence (question → answer → grade → explanation), demonstrating agent-to-agent collaboration and orchestration rather than a single model handling everything end-to-end.

## Tech Stack
- Python
- Google Gemini API (free tier)
- Google Colab

## How to Run
1. Open `study_helper_agents.ipynb` in Google Colab
2. Get a free API key from [Google AI Studio](https://aistudio.google.com)
3. Run the cells in order — paste your API key when prompted
4. Enter a topic and answer the generated question to see the full agent loop in action

## Status
Working prototype with a functional 3-agent loop.
