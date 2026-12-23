
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from ddgs import DDGS


# Define the search input
class SearchInput(BaseModel):

    query: str = Field(
        description="Search query for finding research information"
    )


# Create DuckDuckGo search tool
class DuckDuckGoSearchTool(BaseTool):

    name: str = "DuckDuckGo Search"

    description: str = (
        "Search the internet for research information. "
        "Returns webpage titles, URLs and descriptions."
    )

    args_schema: type[BaseModel] = SearchInput

    def _run(self, query: str) -> str:

        try:

            search_engine = DDGS()

            results = search_engine.text(
                query,
                max_results=5
            )

            results = list(results)

            if not results:
                return "No search results found."

            output = []

            for i, result in enumerate(results, start=1):

                title = result.get("title", "Unknown title")

                url = result.get("href", "No URL")

                description = result.get(
                    "body",
                    "No description available"
                )

                output.append(
                    f"""
                    Source {i}
                    Title: {title}
                    URL: {url}
                    Description: {description}
                    """
                )

            return "\n".join(output)

        except Exception as e:

            return f"Search failed: {str(e)}"
