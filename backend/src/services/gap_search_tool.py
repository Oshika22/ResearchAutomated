
import requests
from langchain_core.tools import tool


@tool
def paper_web_search(query: str) -> dict:
    """
    Search Tavily for academic research papers.
    Returns structured JSON results.
    """
    if not TAVILY_API_KEY:
        return {
            "error": "Tavily API key missing",
            "query": query
        }

    try:
        response = requests.post(
            "https://api.tavily.com/search",
            json={
                "api_key": TAVILY_API_KEY,
                "query": query,
                "search_depth": "basic",
                "max_results": 5,
                "include_domains": [
                    "arxiv.org",
                    "ieeexplore.ieee.org",
                    "springer.com",
                    "sciencedirect.com",
                    "acm.org",
                    "semanticscholar.org"
                ]
            },
            timeout=15
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        return {
            "error": "Request timed out",
            "query": query
        }

    except requests.exceptions.HTTPError:
        return {
            "error": f"HTTP error {response.status_code}",
            "details": response.text,
            "query": query
        }

    except Exception as e:
        return {
            "error": "Unexpected error",
            "details": str(e),
            "query": query
        }