import asyncio
from pathlib import Path

from dotenv import load_dotenv
from whitesands.agent_player import AgentServer


load_dotenv(Path(__file__).with_name(".env"))


class AcceptBlackBearsQuest:
    """Black Bear offers a quest. Pass when the player accepts it."""

    def __init__(self):
        self.quest_accepted = False

    def see(self):
        """See Black Bear and the quest he is offering."""
        return {
            "character": "Black Bear",
            "quest": "Pollinate my flowers so I can get my jar of honey.",
            "quest_status": "offered" if not self.quest_accepted else "accepted",
        }

    def accept_quest(self):
        """Accept Black Bear's offered quest."""
        self.quest_accepted = True
        return {
            "character": "Black Bear",
            "quest_status": "accepted",
            "message": "You accepted Black Bear's quest.",
        }


async def run_trial(agents, player_id, max_turns=8):
    """Run the quest scenario and return a pass/fail result."""
    game = AcceptBlackBearsQuest()
    handle = await agents.start(
        game,
        player_id=player_id,
        goal="Accept Black Bear's quest.",
    )
    turns, error = 0, ""
    try:
        while turns < max_turns and not game.quest_accepted:
            turns += 1
            await handle.turn()
    except Exception as exc:
        error = str(exc)
    finally:
        await handle.stop()

    return {
        "passed": game.quest_accepted,
        "turns": turns,
        "error": error,
    }


async def main():
    agents = AgentServer(memory_path=False)  # reads WSI_PLATFORM_KEY
    try:
        print(await run_trial(agents, "3f30eddc-7131-4799-b67a-646fc6e82c1e"))
        print(await run_trial(agents, "168a663e-1c4c-445b-b32d-26c0899be93a"))
        print(await run_trial(agents, "86e479c3-d81f-4e93-a5ac-ac7bd8697170"))
        print(await run_trial(agents, "d3ad4164-cb70-4241-923c-89fad8f690c4"))
    finally:
        await agents.close()

asyncio.run(main())