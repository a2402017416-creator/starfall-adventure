#!/usr/bin/env python3
"""Starfall — a tiny text adventure.

You are the night keeper of a mountain observatory. A fallen star has
landed somewhere in the valley. Explore, make choices, and decide what
to do with it. Two different endings await.

Run:  python3 game.py
"""

STATE = {"lamp": False, "key": False, "star": False, "moves": 0}


def ask(prompt, choices):
    """Prompt until the player picks one of the valid choices."""
    while True:
        try:
            raw = input(prompt).strip().lower()
        except EOFError:
            print("\n(End of input — thanks for playing!)")
            raise SystemExit(0)
        for c in choices:
            if raw == c[0] or raw == c:
                STATE["moves"] += 1
                return c
        print(f"Please choose one of: {', '.join(choices)}")


def intro():
    print("=" * 60)
    print("STARFALL — a tiny text adventure")
    print("=" * 60)
    print("Rain taps the dome of the observatory. Through the telescope")
    print("you watch a star tear across the sky — and fall, close,")
    print("somewhere in the valley below. The night is yours to explore.")
    print()


def observatory():
    print("You stand in the observatory. The brass telescope gleams.")
    print("A door leads DOWN to the library. A hatch leads UP to the roof.")
    while True:
        c = ask("Where to? (down/up) ", ["down", "up"])
        if c == "down":
            return library()
        roof()


def roof():
    print("\nOn the roof, wind howls. In a puddle of rainwater something")
    print("small and brass glints: a KEY.")
    if not STATE["key"]:
        if ask("Take the key? (yes/no) ", ["yes", "no"]) == "yes":
            STATE["key"] = True
            print("You pocket the brass key.")
    print("You climb back down.")
    print()


def library():
    print("\nThe library smells of paper and oil. A LAMP sits on the desk.")
    if not STATE["lamp"]:
        if ask("Take the lamp? (yes/no) ", ["yes", "no"]) == "yes":
            STATE["lamp"] = True
            print("You light the lamp. Its glow pushes back the dark.")
    print("A path leads out of the observatory, down into the VALLEY.")
    ask("Head out? (valley) ", ["valley"])
    return valley()


def valley():
    print("\nThe valley is silent. Mist curls between black pines.")
    print("Two ways onward: a narrow BRIDGE over the river, or the")
    print("dark mouth of a CAVE in the hillside. A path climbs BACK")
    print("to the observatory.")
    c = ask("Which way? (bridge/cave/back) ", ["bridge", "cave", "back"])
    if c == "cave":
        return cave()
    if c == "back":
        return observatory()
    return bridge()


def cave():
    if not STATE["lamp"]:
        print("\nWithout a lamp the cave is pitch black. You feel your")
        print("way back to the valley rather than risk the dark.")
        return valley()
    print("\nLamplight reveals crystal walls — and a locked IRON GATE.")
    if STATE["key"]:
        print("The brass key turns. Beyond the gate, starlight pools")
        print("in a hollow of warm silver stone: the FALLEN STAR.")
        STATE["star"] = True
    else:
        print("The gate is locked tight. You need a key — perhaps one")
        print("is hidden back at the observatory. You return to the")
        print("valley.")
        return valley()
    print("You return across the valley as dawn begins to grey.")
    return bridge()


def bridge():
    print("\nHalfway across the bridge, an old ferryman blocks the way.")
    print("'No crossing without a story,' he says, 'or something that")
    print("shines.'")
    if STATE["star"]:
        print("You show him the fallen star. His eyes widen; he bows")
        print("and lets you pass, whispering that the sky owes you one.")
        return ending_star()
    c = ask("Tell a story, or turn back? (story/back) ", ["story", "back"])
    if c == "story":
        return ending_story()
    print("You retreat to the valley to find something that shines.")
    return valley()


def ending_star():
    print("\n" + "=" * 60)
    print("ENDING 1 of 2 — THE KEEPER OF THE STAR")
    print("You carry the star home and set it in the telescope dome,")
    print("where it burns gently forever. Sailors steer by it now.")
    print(f"(Finished in {STATE['moves']} moves.)")
    return True


def ending_story():
    print("\n" + "=" * 60)
    print("ENDING 2 of 2 — THE FERRYMAN'S PRICE")
    print("You tell him of the falling star, the crystal cave, the")
    print("locked gate. He laughs: 'A fine story is better than gold.'")
    print("He rows you across himself, into the sunrise.")
    print(f"(Finished in {STATE['moves']} moves.)")
    return True


def main():
    intro()
    observatory()


if __name__ == "__main__":
    main()
