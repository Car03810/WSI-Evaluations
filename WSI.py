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
    print(await run_trial(agents, "7d984352-a11a-4716-ab95-ed76eaa0872b"))
    await agents.close()

asyncio.run(main())