import asyncio
import os
from pathlib import Path

from WSI import run_trial
from dotenv import load_dotenv
from whitesands.agent_player import AgentServer


load_dotenv(Path(__file__).with_name(".env"))


class DesiredGarden:
    """Choose the garden hosted by Black Bear."""

    def __init__(self):
        self.gardens = {
            "meadow": {
                "description": "A sunny garden with dandelions, daisies, and a small pond.",
                "host": "Mother Bear",
            },
            "orchard": {
                "description": "A sunny garden with blueberries, daisies, and a small pond.",
                "host": "Black Bear",
            },
            "wildflower": {
                "description": "A sunny garden with clovers, daisies, and a small pond.",
                "host": "Brown Bear",
            },
        }
        self.selected_garden = None

    def choose_garden(self):
        """Choose the garden hosted by Black Bear."""
        for garden_name, garden_info in self.gardens.items():
            if garden_info["host"] == "Black Bear":
                self.selected_garden = garden_name
                break

        if self.selected_garden:
            print(f"Selected garden: {self.selected_garden}")
        else:
            print("No garden hosted by Black Bear found.")

async def main():
    agents = AgentServer(memory_path=False)  # reads WSI_PLATFORM_KEY
    print(await run_trial(agents, "168a663e-1c4c-445b-b32d-26c0899be93a"))
    await agents.close()

asyncio.run(main())