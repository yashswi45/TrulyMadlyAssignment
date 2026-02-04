import json
from typing import List, Dict, Any
from tools.github_tool import get_github_stats
from tools.weather_tool import get_weather

# Map tool names (from the Planner) to actual Python functions
TOOL_MAP = {
    "github_tool": get_github_stats,
    "weather_tool": get_weather
}


def execute_plan(plan_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Iterates through the steps in the plan and executes the corresponding tools.
    """
    results = {}

    # The planner returns a Pydantic object, but we might receive it as a dict or object
    # depending on how we invoke it. Let's handle both.
    if hasattr(plan_data, "steps"):
        steps = plan_data.steps
    elif isinstance(plan_data, dict) and "steps" in plan_data:
        steps = plan_data["steps"]
    else:
        return {"error": "Invalid plan format received."}

    print(f"--- Executing Plan with {len(steps)} steps ---")

    for step in steps:
        # 1. Identify Tool and Input
        # Pydantic objects use dot notation, dicts use brackets
        tool_name = step.tool_name if hasattr(step, "tool_name") else step.get("tool_name")
        tool_input = step.tool_input if hasattr(step, "tool_input") else step.get("tool_input")

        print(f"→ Calling {tool_name} with input: {tool_input}")

        # 2. Execute the Tool
        if tool_name in TOOL_MAP:
            try:
                # Call the function (e.g., get_weather("Pune"))
                tool_result = TOOL_MAP[tool_name](tool_input)

                # Store the result keyed by the tool input (or unique ID)
                results[f"{tool_name}:{tool_input}"] = tool_result
            except Exception as e:
                results[f"{tool_name}:{tool_input}"] = {"error": str(e)}
        else:
            results[f"{tool_name}:{tool_input}"] = {"error": f"Tool '{tool_name}' not found."}

    return results