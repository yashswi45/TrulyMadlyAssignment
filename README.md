# AI Operations Assistant

A multi-agent AI system designed to plan, execute, and verify natural language tasks using real-time API integrations. This project demonstrates an autonomous agent architecture (Planner → Executor → Verifier) capable of tool usage and self-correction.

##  Features

* **Multi-Agent Architecture:**
    * **Planner:** Deconstructs complex queries into a structured JSON execution plan.
    * **Executor:** Iterates through the plan and triggers the appropriate tools.
    * **Verifier:** Validates tool outputs and synthesizes a final natural language response.
* **Real-World Integrations:** Live connection to GitHub and OpenWeatherMap APIs.
* **Local Execution:** Fully runnable on localhost using Streamlit.
* **Model Agnostic:** Supports Groq (Llama 3), OpenAI (GPT-4o), and Google Gemini.

## 🛠 Architecture

The system follows a linear state-based flow:

1.  **User Input:** The user provides a natural language request (e.g., "Check weather in Pune and stars for LangChain").
2.  **Planner Agent:** Uses an LLM to parse the intent and outputs a strict JSON plan:
    ```json
    [{"tool": "weather_tool", "input": "Pune"}, {"tool": "github_tool", "input": "langchain-ai/langchain"}]
    ```
3.  **Executor Agent:** Loops through the steps, calling the mapped Python functions (`tools/weather_tool.py`, etc.).
4.  **Verifier Agent:** Analyzes the raw JSON results from the tools. If data is valid, it generates the final answer. If data is missing (e.g., API error), it flags the issue.

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone <repo-link>
cd ai_ops_assistant
