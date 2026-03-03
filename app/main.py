from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Rejuve-Bio AI Agent")

# Plug in our routes
app.include_router(router)