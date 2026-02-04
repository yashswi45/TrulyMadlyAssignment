from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI  # Or ChatGoogleGenerativeAI
from pydantic import BaseModel, Field
from typing import List, Literal


# 1. Define the Strict Schema for the Plan
class ToolCall(BaseModel):
    tool_name: Literal["github_tool", "weather_tool"] = Field(..., description="The exact name of the tool to call")
    tool_input: str = Field(..., description="The input argument for the tool (e.g., 'facebook/react' or 'Pune')")
    reasoning: str = Field(..., description="Why this step is needed")


class Plan(BaseModel):
    steps: List[ToolCall] = Field(..., description="List of steps to execute the user's request")


# 2. Setup the Planner Logic
def plan_task(user_query: str, llm_model):
    """
    Generates a structured plan from a natural language query.
    """

    # Force the LLM to output ONLY our 'Plan' schema
    structured_llm = llm_model.with_structured_output(Plan)

    system_prompt = """
    You are an expert Planner Agent. Your job is to break down a user request into executable steps.

    Available Tools:
    1. github_tool: Use this for retrieving repository stats (stars, forks). Input format: 'owner/repo'.
    2. weather_tool: Use this for retrieving current weather. Input format: 'City Name'.

    Rules:
    - Only use the available tools.
    - If a user asks for both weather and github stats, create a plan with both steps.
    - Do not execute the steps, just plan them.
    """

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("user", "{input}")
    ])

    chain = prompt | structured_llm

    try:
        result = chain.invoke({"input": user_query})
        return result
    except Exception as e:
        return f"Planning Error: {e}"


# Example Usage (for testing only)
if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()

    # Initialize your LLM here (e.g., Gemini or OpenAI)
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    sample_query = "Check the stars for the langchain-ai/langchain repo and check the weather in Pune."
    print(plan_task(sample_query, llm))