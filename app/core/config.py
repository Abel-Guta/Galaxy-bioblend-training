import os
from dotenv import load_dotenv
load_dotenv()

galaxy_url = os.getenv("GALAXY_URL")
galaxy_api_key = os.getenv("GALAXY_API_KEY")
google_api_key = os.getenv("GOOGLE_API_KEY")

