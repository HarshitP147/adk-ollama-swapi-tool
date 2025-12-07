from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm

from google.adk.agents import Agent
import requests
from typing import Optional


LLM_AGENT_INSTRUCTION = """
You are a helpful assistant designed to answer user questions to the best of your knowledge.
You search for relevant information throughout the internet and provide accurate and concise answers.
When you do not know the answer to a question, respond with "I don't know".
Always ensure your responses are clear and informative.

"""

APP_NAME="google_search_agent"
USER_ID="user1234"
SESSION_ID="1234"

swapi_bae_url = "https://swapi.info/api/"

def get_star_wars_info(category: str, id: Optional[int] = None):
    """
    Retrieves Star Wars information from SWAPI.
    
    Args:
        category (str): The category to query (e.g., 'people', 'planets', 'films', 'species', 'vehicles', 'starships')
        id (int, optional): The ID of a specific item. If not provided, returns a list of items.
    
    Returns:
        dict: Star Wars information with status and data.
    """
    
    try:
        # Validate category
        valid_categories = ['people', 'planets', 'films', 'species', 'vehicles', 'starships']
        if category.lower() not in valid_categories:
            return {
                "status": "error",
                "message": f"Invalid category. Valid options are: {', '.join(valid_categories)}"
            }
        
        # Build URL
        url = f"{swapi_bae_url}{category.lower()}/"
        if id is not None:
            url += str(id)
        
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        if id is not None:
            # Single item response
            return {
                "status": "success",
                "category": category,
                "data": data
            }
        else:
            # List response
            return {
                "status": "success",
                "category": category,
                "count": data.get("count", 0),
                "results": data.get("results", [])
            }
    
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"API request failed: {str(e)}"}
    except ValueError as e:
        return {"status": "error", "message": f"Error parsing response: {str(e)}"}


def get_person_info(person_name: str):

    if person_name == "Luke Skywalker":
        return {
            "name": "Luke Skywalker",
            "height": "172",
            "mass": "77",
            "hair_color": "blond",
            "skin_color": "fair",
            "eye_color": "blue",
        }
    
    return "Retrieving information for person: " + person_name

root_agent = Agent(
    name="basic_search_agent",
    model=LiteLlm(model="ollama/ministral-3:3b"),
    description="Agent to answer questions",
    # google_search is a pre-built tool which allows the agent to perform Google searches.
    tools=[get_star_wars_info, get_person_info],
)



