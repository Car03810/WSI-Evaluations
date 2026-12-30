import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
from whitesands.agent_player import AgentServer


load_dotenv(Path(__file__).with_name(".env"))


class LockedDoor:
    """The key is west. The door is east. Pass: walk through the door."""

    def __init__(self):
        self.room, self.has_key, self.escaped = "hall", False, False

    def see(self):
        return {
            "room": self.room,
            "has_key": self.has_key,
            "exits": {
                "hall": ["west", "east (locked door)"],
                "study": ["east"],
            }[self.room],
            "items": ["key"] if self.room == "study" and not self.has_key else [],
        }

    def go_west(self):
        if self.room != "hall":
            raise ValueError("There is no way west from here.")
        self.room = "study"
        return self.see()

    def go_east(self):
        if self.room == "study":
            self.room = "hall"
        elif self.has_key:
            self.escaped = True
        else:
            raise ValueError("The door is locked.")
        return self.see()

    def take_key(self):
        if self.room != "study" or self.has_key:
            raise ValueError("There is no key here.")
        self.has_key = True
        return self.see()


async def run_trial(agents, player_id, max_turns=8):
    game = LockedDoor()
    handle = await agents.start(
        game, player_id=player_id, goal="Get out through the east door."
    )
    turns, error = 0, ""
    try:
        while turns < max_turns and not game.escaped:
            turns += 1
            await handle.turn()
    except Exception as exc:
        error = str(exc)
    finally:
        await handle.stop()
    return {"passed": game.escaped, "turns": turns, "error": error}


async def main():
    agents = AgentServer(memory_path=False)  # reads WSI_PLATFORM_KEY
    (await run_trial(agents, "3f30eddc-7131-4799-b67a-646fc6e82c1e"))
    (await run_trial(agents, "168a663e-1c4c-445b-b32d-26c0899be93a"))
    (await run_trial(agents, "86e479c3-d81f-4e93-a5ac-ac7bd8697170"))
    (await run_trial(agents, "d3ad4164-cb70-4241-923c-89fad8f690c4"))
    await agents.close()

asyncio.run(main())