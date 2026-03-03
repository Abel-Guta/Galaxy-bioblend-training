from bioblend.galaxy.objects import GalaxyInstance
from app.core.config import galaxy_url, galaxy_api_key


gio=GalaxyInstance(url=galaxy_url, api_key=galaxy_api_key)