import streamlit as st
from llm.setup import get_llm
from agents.planner import plan_task
from agents.executor import execute_plan
from agents.verifier import verify_task
from dotenv import load_dotenv

# Load env variables
load_dotenv()

st.set_page_config(page_title="AI Ops Assistant", page_icon="🤖")

st.title("🤖 AI Operations Assistant")
st.markdown("### Multi-Agent System: Planner → Executor → Verifier")

# Sidebar for configuration
with st.sidebar:
    st.header("Configuration")
    model_choice = st.selectbox("Select LLM Provider", ["groq", "openai", "gemini"])
    st.info(f"Using {model_choice.upper()} for reasoning.")

# Initialize LLM
try:
    llm = get_llm(model_choice)
except Exception as e:
    st.error(f"Error setting up LLM: {e}")
    st.stop()

# Input
user_query = st.text_input("Enter your request:",
                           placeholder="e.g. Check the weather in Pune and stars for langchain-ai/langchain")

if st.button("Run Agent"):
    if not user_query:
        st.warning("Please enter a query.")
    else:
        st.divider()

        # --- STEP 1: PLANNING ---
        with st.status("🧠 Planner Agent: Thinking...", expanded=True) as status:
            st.write("Generating plan...")
            plan = plan_task(user_query, llm)

            # Check if plan was created successfully
            if hasattr(plan, "steps"):
                st.success("Plan created!")
                st.json([step.model_dump() for step in plan.steps])
            else:
                # DEBUG: Show the actual error message if planning fails
                st.error(f"Planning failed. Error details: {plan}")
                st.stop()

            status.update(label="Planner Agent: Complete!", state="complete", expanded=False)

        # --- STEP 2: EXECUTION ---
        with st.status("🔧 Executor Agent: Working...", expanded=True) as status:
            st.write("Calling tools...")
            execution_results = execute_plan(plan)
            st.json(execution_results)
            status.update(label="Executor Agent: Complete!", state="complete", expanded=False)

        # --- STEP 3: VERIFICATION ---
        with st.status("✅ Verifier Agent: Checking...", expanded=True) as status:
            st.write("Validating output...")
            verification = verify_task(user_query, execution_results, llm)
            status.update(label="Verifier Agent: Complete!", state="complete", expanded=False)

        # --- FINAL OUTPUT ---
        st.divider()
        st.subheader("Final Response")

        # Check if verification was successful
        if hasattr(verification, "final_response"):
            st.markdown(verification.final_response)

            if not verification.is_complete:
                st.warning(f"Note: Some steps failed. Feedback: {verification.feedback}")
        else:
            st.error(f"Verification failed. Error details: {verification}")