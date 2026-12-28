import asyncio
import os
from pathlib import Path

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
