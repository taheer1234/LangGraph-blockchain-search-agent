import os
from pydantic import BaseModel, Field
from langchain_core.tools import BaseTool

class SearchTheInternetArgs(BaseModel):
    search_query: str = Field(description="The seacrh query you want to search on the internet")

class SearchTheInternet(BaseTool):
    name: str =  "Searching the Internet"
    description: str = "This tool is useful when the agent needs to search the internet for information."
    args_schema= SearchTheInternetArgs

    def _run(self, search_query: str):
        from tavily import TavilyClient

        client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
        search_results = client.search(query=search_query, topic="finance")
        return f"\nFor search query: {search_query} \n\n\nResults: {search_results}\n"

tools = [SearchTheInternet()]