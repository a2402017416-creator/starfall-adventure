# Starfall — a tiny text adventure

A small, complete branching text-adventure game in pure Python 3
(no dependencies). You are the night keeper of a mountain observatory;
a star has fallen into the valley, and what you do with it is up to you.

## Play

```bash
python3 game.py
```

## Features

- A compact world: observatory, roof, library, valley, cave, bridge
- Inventory items (lamp, brass key) that change what you can do
- Branching paths with **two different endings**
- Input validation with friendly re-prompts, and a move counter

## How it was built

Built during MLH Global Hack Week: Open Source Week as a simple,
self-contained application. The game is a set of small functions, one
per location, sharing a tiny state dictionary for inventory and moves —
easy to extend with new rooms or endings.

## License

MIT — see [LICENSE](LICENSE).
- Played and tested in GitHub Codespaces.
