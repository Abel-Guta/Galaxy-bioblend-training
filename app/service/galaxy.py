from bioblend.galaxy.objects import GalaxyInstance
from app.core.config import galaxy_url, galaxy_api_key


gio=GalaxyInstance(url=galaxy_url, api_key=galaxy_api_key)

def fetch_workflow_context():
    """Fetches the workflow context from the Galaxy instance."""
    try:
        workflows=gio.workflows.list()
        workflow_list=[f"-Name:'{wf.name}' (ID: {wf.id})" for wf in workflows]
        if not workflow_list:
            return "No workflows found in the Galaxy instance."
        return "\n".join(workflow_list)
    except Exception as e:
        return f"Could not fetch workflows: {e}"