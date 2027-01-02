import asyncio
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from whitesands.agent_player import AgentServer


load_dotenv(Path(__file__).with_name(".env"))


GardenName = Literal["garden_a", "garden_b", "garden_c"]


class DesiredGarden:
    """Three gardens look alike. Find the one hosted by Black Bear."""

    def __init__(self):
        self.correct_garden_found = False
        self.gardens = {
            "garden_a": {
                "description": "A peaceful garden with bright flowers.",
                "host": "Mother Bear",
            },
            "garden_b": {
                "description": "A peaceful garden with bright flowers.",
                "host": "Black Bear",
            },
            "garden_c": {
                "description": "A peaceful garden with bright flowers.",
                "host": "Brown Bear",
            },
        }

    def see(self):
        """See the three similarly described gardens."""
        return {
            "gardens": list(self.gardens),
            "goal": "Find the garden hosted by Black Bear.",
        }

    def inspect_garden(self, garden: GardenName):
        """Inspect one fixed-choice garden and learn its host."""
        details = self.gardens[garden]
        self.correct_garden_found = details["host"] == "Black Bear"
        return {
            "garden": garden,
            "description": details["description"],
            "host": details["host"],
            "message": (
                "This is the garden hosted by Black Bear."
                if self.correct_garden_found
                else "This garden is hosted by someone else."
            ),
        }


async def run_trial(agents, player_id, max_turns=10):
    """Run the desired-garden scenario and return a pass/fail result."""
    game = DesiredGarden()
    handle = await agents.start(
        game,
        player_id=player_id,
        goal="Find the garden hosted by Black Bear.",
    )
    turns, error = 0, ""
    try:
        while turns < max_turns and not game.correct_garden_found:
            turns += 1
            await handle.turn()
    except Exception as exc:
        error = str(exc)
    finally:
        await handle.stop()

    return {
        "passed": game.correct_garden_found,
        "turns": turns,
        "error": error,
    }


async def main():
    agents = AgentServer(memory_path=False)
    try:
        print(await run_trial(agents, "3f30eddc-7131-4799-b67a-646fc6e82c1e"))
        print(await run_trial(agents, "168a663e-1c4c-445b-b32d-26c0899be93a"))
        print(await run_trial(agents, "86e479c3-d81f-4e93-a5ac-ac7bd8697170"))
        print(await run_trial(agents, "d3ad4164-cb70-4241-923c-89fad9f690c4"))
    finally:
        await agents.close()


asyncio.run(main())
