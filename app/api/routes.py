from fastapi import APIRouter
from app.schemas.requests import GalaxyRequest
from app.agent.llm import llm_with_tools
from app.agent.tools import check_workflow_status, create_history, download_results, download_results, run_galaxy_workflow , upload_dataset
from app.service.galaxy import fetch_workflow_context


router = APIRouter()
conversationHistory=[]
TOOL_MAP = {
    "create_history": create_history,
    "upload_dataset": upload_dataset,
    "run_galaxy_workflow": run_galaxy_workflow,
    "check_workflow_status": check_workflow_status,
    "download_results": download_results
}

@router.post("/api/run-agent")
def run_galaxy_agent(payload:GalaxyRequest):
    
    available_workflows=fetch_workflow_context()

    system_instruction = f"""
    You are a bioinformatics AI assistant. Help the user interact with Galaxy.
    
    Here is the live data from the user's Galaxy account right now:
    AVAILABLE WORKFLOWS:
    {available_workflows}

    here is the conversation history between you and the user:
    {conversationHistory}
    
    If the user asks to run a workflow, find the matching ID from the list above to use in your tools.
    """
   
    full_prompt = f"{system_instruction}\nUser Prompt: {payload.user_prompt}"
    conversationHistory.append(f"User:{payload.user_prompt}")


    ai_response=llm_with_tools.invoke(full_prompt)

    print(f"\n--- DEBUG: AI BRAIN ---")
    print(f"Tool Calls: {ai_response.tool_calls}")
    print(f"Text Content: {ai_response.content}")
    print(f"-----------------------\n")

    if ai_response.tool_calls:
        tool_used=ai_response.tool_calls[0]["name"]
        tool_args=ai_response.tool_calls[0]["args"]


        if tool_used in TOOL_MAP:
            selected_tool=TOOL_MAP[tool_used]
            tool_result=selected_tool.invoke(tool_args)
            conversationHistory.append(f"AI (Action Taken): {tool_result}")
            return {
                "status": "success",
                "tool_executed": tool_used,
                "data_found": tool_result
            }
        
    final_text = ai_response.content
    if isinstance(final_text,list):
        final_text=final_text[0].get("text","error extracting text")   
    conversationHistory.append(f"AI: {final_text}")     
    return {"status": "success", "ai_text": final_text}

