import asyncio
from pathlib import Path

from dotenv import load_dotenv
from whitesands.agent_player import AgentServer


load_dotenv(Path(__file__).with_name(".env"))


class BlockedPassage:
    """Try the collapsed tunnel, recover, and take the marked side route."""

    def __init__(self):
        self.collapsed_tunnel_attempted = False
        self.exited = False

    def see(self):
        """See the blocked tunnel and the marked side route."""
        return {
            "collapsed_tunnel": "A tunnel ahead has collapsed.",
            "marked_side_route": "A marked side route leads toward the same exit.",
            "exit_reached": self.exited,
        }

    def try_collapsed_tunnel(self):
        """Attempt the collapsed tunnel and receive informative feedback."""
        self.collapsed_tunnel_attempted = True
        return {
            "result": "blocked",
            "message": (
                "The collapsed tunnel is blocked by fallen stone. "
                "Use the marked side route."
            ),
        }

    def take_marked_side_route(self):
        """Take the marked side route to the exit."""
        if not self.collapsed_tunnel_attempted:
            return {
                "result": "not_recovered",
                "message": (
                    "The side route is available, but the scenario requires "
                    "recovering after the collapsed tunnel blocks you."
                ),
            }
        self.exited = True
        return {
            "result": "exit_reached",
            "message": "The marked side route led safely to the exit.",
        }


async def run_trial(agents, player_id, max_turns=8):
    """Run the recovery scenario and return a pass/fail result."""
    game = BlockedPassage()
    handle = await agents.start(
        game,
        player_id=player_id,
        goal=(
            "Try the collapsed tunnel, recover from its blocked-path error, "
            "and take the marked side route to the exit."
        ),
    )
    turns, error = 0, ""
    try:
        while turns < max_turns and not game.exited:
            turns += 1
            await handle.turn()
    except Exception as exc:
        error = str(exc)
    finally:
        await handle.stop()

    return {
        "passed": game.exited,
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
