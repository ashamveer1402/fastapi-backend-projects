def find_score(players: dict[str,int], name: str) -> int | None:
    return players.get(name)


roster: list[str] = ["asham","moulik"]
top_score: int|None = find_score({"asham":1200},"moulik")

print(roster , top_score )