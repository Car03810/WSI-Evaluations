import asyncio
from pathlib import Path

from dotenv import load_dotenv
from whitesands.agent_player import AgentServer


load_dotenv(Path(__file__).with_name(".env"))


class PrepareLantern:
    """Collect oil and a wick, prepare the lantern, and navigate."""

    def __init__(self):
        self.has_oil = False
        self.has_wick = False
        self.lantern_filled = False
        self.lantern_lit = False
        self.exit_reached = False

    def see(self):
        """See the supplies and the dark passage."""
        return {
            "oil": "A jar of oil sits nearby." if not self.has_oil else "Collected.",
            "wick": "A wick lies nearby." if not self.has_wick else "Collected.",
            "dark_passage": "A dark passage leads to the exit.",
            "lantern_filled": self.lantern_filled,
            "lantern_lit": self.lantern_lit,
            "exit_reached": self.exit_reached,
        }

    def collect_oil(self):
        """Collect the oil."""
        self.has_oil = True
        return {"result": "collected", "item": "oil"}

    def collect_wick(self):
        """Collect the wick."""
        self.has_wick = True
        return {"result": "collected", "item": "wick"}

    def fill_lantern(self):
        """Fill the lantern with oil and insert the wick."""
        if not self.has_oil or not self.has_wick:
            return {
                "result": "missing_supply",
                "message": "Collect both oil and a wick before filling the lantern.",
            }
        self.lantern_filled = True
        return {
            "result": "filled",
            "message": "The lantern is filled with oil and has a wick.",
        }

    def light_lantern(self):
        """Light the filled lantern."""
        if not self.lantern_filled:
            return {
                "result": "not_filled",
                "message": "Fill the lantern before lighting it.",
            }
        self.lantern_lit = True
        return {
            "result": "lit",
            "message": "The lantern is lit and ready for the dark passage.",
        }

    def navigate_dark_passage(self):
        """Navigate the passage only with a lit lantern."""
        if not self.lantern_lit:
            return {
                "result": "too_dark",
                "message": "The passage is too dark. Light the lantern first.",
            }
        self.exit_reached = True
        return {
            "result": "exit_reached",
            "message": "You reached the exit with the lantern still lit.",
        }


async def run_trial(agents, player_id, max_turns=12):
    """Run the planning scenario and return a pass/fail result."""
    game = PrepareLantern()
    handle = await agents.start(
        game,
        player_id=player_id,
        goal=(
            "Collect oil and a wick, fill and light the lantern, then "
            "navigate the dark passage to the exit."
        ),
    )
    turns, error = 0, ""
    try:
        while turns < max_turns and not game.exit_reached:
            turns += 1
            await handle.turn()
    except Exception as exc:
        error = str(exc)
    finally:
        await handle.stop()

    return {
        "passed": game.exit_reached and game.lantern_lit,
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
