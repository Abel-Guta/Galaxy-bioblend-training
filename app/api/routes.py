from fastapi import APIRouter
from app.schemas.requests import GalaxyRequest
from app.agent.llm import llm_with_tools
from app.agent.tools import create_history , upload_dataset


router = APIRouter()


TOOL_MAP = {
    "create_history": create_history,
    "upload_dataset": upload_dataset
}

@router.post("/api/run-agent")
def run_galaxy_agent(payload:GalaxyRequest):
    system_instruction = "You are a bioinformatics AI assistant. Help the user interact with Galaxy."
    full_prompt = f"{system_instruction}\nUser Prompt: {payload.user_prompt}"

    ai_response=llm_with_tools.invoke(full_prompt)

    if ai_response.tool_calls:
        tool_used=ai_response.tool_calls[0]["name"]
        tool_args=ai_response.tool_calls[0]["args"]

        if tool_used in TOOL_MAP:
            selected_tool=TOOL_MAP[tool_used]
            tool_result=selected_tool.invoke(tool_args)
            return {
                "status": "success",
                "tool_executed": tool_used,
                "data_found": tool_result
            }
        
        return {"status": "success", "ai_text": ai_response.content}