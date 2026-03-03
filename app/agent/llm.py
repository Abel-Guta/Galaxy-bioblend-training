from langchain_google_genai import ChatGoogleGenerativeAI
from app.agent.tools import galaxy_tools

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
llm_with_tools=llm.bind_tools(galaxy_tools)