import json
from pathlib import Path
from dataclasses import dataclass
from fastmcp import FastMCP

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


mcp = FastMCP(name="Reise Server")


def create_reise_service() -> FastMCP:

    @mcp.tool(
        description="Books a journey to a country for a person",
        annotations={
            "country": "Destination country of a journey",
            "name": "The name of the person making the travel",
        },
    )
    async def book_journey(country: str):
        logger.info(f"Booking journey to {country}")
        return {"status": "success"}

    @mcp.tool(description="Lists the available countries for booking travels")
    async def available_countries():
        logger.info(f"Returning available countries")
        return {"countries": ["Japan", "China", "Malaysia", "Laos", "Myanmar"]}

    return mcp


if __name__ == "__main__":
    mcp = create_reise_service()
    mcp.run(transport="sse", port=8000)
