from langchain_core.tools import tool
from app.service.galaxy import gio

@tool
def create_history(workspacename: str) -> str:
    """Use this tool to create a new history in the user's Galaxy account."""
    try:
        new_history = gio.histories.create(name=workspacename)
        return f"Created a new history named '{new_history.name}' with ID {new_history.id}."
    except Exception as e:
        return f"Error creating history: {e}"
@tool
def upload_dataset(historyid:str,file_path:str)->str:
    """use this tool to upload a dataset to a specific history in the user's Galaxy account.
    """
    try:
        target_history=gio.histories.get(historyid)
        dataset=target_history.upload_dataset(file_path)
        return f"Uploaded dataset '{dataset.name}' with ID {dataset.id} to history '{target_history.name}' with ID {target_history.id}."
    except Exception as e:
        return f"Error uploading dataset: {e}"
@tool
def run_galaxy_workflow(workflowId:str,historyId:str,datasetId:str)->str:
    """Use this tool to run a workflow in the user's Galaxy account. You will need the workflow ID, history ID, and dataset ID to execute."""
    try:
        workflow=gio.workflows.get(workflowId)
        history=gio.histories.get(historyId)
        dataset=gio.datasets.get(datasetId)

        invocation=workflow.invoke(inputs={'0':dataset},history=history)
        return f"Workflow '{workflow.name}' has been invoked on dataset '{dataset.name}' in history '{history.name}'. Invocation ID: {invocation.id}."
    except Exception as e:
        return f"Error running workflow: {e}"
@tool
def check_workflow_status(workflowId:str)->str:
    """Use this tool to check the status of a workflow invocation in the user's Galaxy account. You will need the workflow invocation ID to check its status."""
    try:
     invocation=gio.invocations.get(workflowId)
     state=invocation.state
     return f"The current status of workflow invocation {workflowId} is: {state.upper()}."
    except Exception as e:

        return f"Error checking workflow status: {e}"     

@tool
def download_results(datasetId:str)->str:
    """Use this tool to download the results of a completed workflow invocation in the user's Galaxy account. You will need the dataset ID of the results to download."""
    try:
        dataset=gio.datasets.get(datasetId)
        clean_name = dataset.name.replace('.fasta', '')
        file_name = f"./{clean_name}_downloaded.fasta"
       
        gio.gi.datasets.download_dataset(dataset.id, file_path=file_name,use_default_filename=False)
        
        return f"Success! I downloaded '{dataset.name}' directly to your computer as {file_name}."
    except Exception as e:
        return f"Error downloading results: {e}"



galaxy_tools=[create_history,upload_dataset,run_galaxy_workflow,check_workflow_status,download_results]

