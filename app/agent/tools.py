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
        return f"Uploaded dataset '{dataset.name}' to history '{target_history.name}' with ID {target_history.id}."
    except Exception as e:
        return f"Error uploading dataset: {e}"


galaxy_tools=[create_history,upload_dataset]

