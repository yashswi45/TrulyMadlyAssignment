from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field


# 1. Define the Structure for Verification
class VerificationResult(BaseModel):
    is_complete: bool = Field(...,
                              description="True if all questions were answered successfully, False if data is missing.")
    final_response: str = Field(..., description="The final natural language answer to the user.")
    feedback: str = Field(..., description="If incomplete, what is missing? If complete, leave empty.")


# 2. Setup the Verifier Logic
def verify_task(user_query: str, execution_results: dict, llm_model):
    """
    Validates results and generates the final answer.
    """

    # Force structured output so our main loop knows if it should retry or stop
    structured_llm = llm_model.with_structured_output(VerificationResult)

    system_prompt = """
    You are a strict Quality Assurance Verifier.

    Your Job:
    1. specificy: Look at the User's Query and the Execution Results from the tools.
    2. Check: Did the tools return valid data? (Look for "error" keys).
    3. Decide: 
       - If the data is sufficient, set 'is_complete' to True and generate a helpful final answer.
       - If the data is missing or error-filled, set 'is_complete' to False and explain what went wrong in 'final_response'.

    Data to Verify:
    {results}
    """

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("user", "User Query: {query}")
    ])

    chain = prompt | structured_llm

    try:
        # Convert results to string so the LLM can read them
        results_str = str(execution_results)
        result = chain.invoke({"query": user_query, "results": results_str})
        return result
    except Exception as e:
        return f"Verification Error: {e}"