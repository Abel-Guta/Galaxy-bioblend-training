from pydantic import BaseModel

class GalaxyRequest(BaseModel):
    user_prompt: str