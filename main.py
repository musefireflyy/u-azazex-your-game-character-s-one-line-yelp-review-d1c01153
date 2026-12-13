"""One star: a legendary knight reviews the player steering him into the same trap.

The joke is the contrast between dragon-slaying glory and a player who
treats respawning as a strategy, then repeats the mistake more slowly.
"""

import os

LINE = (
    "★☆☆☆☆ I have slain dragons, yet my player walks me into the same "
    "spike trap, respawns, says 'one more try,' and walks in slower, "
    "like the spikes respect confidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
