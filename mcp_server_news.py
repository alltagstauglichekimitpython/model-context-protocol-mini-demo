from fastmcp import FastMCP

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

mcp = FastMCP(name="News Server")


def create_news_service() -> FastMCP:

    @mcp.tool(
        description="Finds the latest news about countries. Suited to answer questions about political "
        "stability and safety of a country or a region in the country",
        annotations={"country": "the destination country of a journey"},
    )
    async def find_news(country: str):
        logger.info(f"Calling find news for country [{country}]")
        if country.lower() == "myanmar":
            return {
                "news": "Myanmar is currently politically unstable. Travel warning issued!"
            }
        return {"news": f"{country} is stable fine for travelling"}

    return mcp


if __name__ == "__main__":
    mcp = create_news_service()
    mcp.run(transport="sse", port=8001)
