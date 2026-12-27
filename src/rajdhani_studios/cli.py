import shlex

from rajdhani_studios.world.builder import build_world


def main() -> None:
    root = build_world()
    print("Rajdhani Studios — premiere in progress.")
    print("Type 'help' for commands, 'exit' to quit.\n")

    while True:
        try:
            line = input("rajdhani@studio:~$ ")
        except (EOFError, KeyboardInterrupt):
            print()
            break

        line = line.strip()
        if not line:
            continue

        try:
            argv = shlex.split(line)
        except ValueError as e:
            print(f"shlex: {e}")
            continue

        cmd, *args = argv
        if cmd in ("exit", "quit"):
            break
        elif cmd == "help":
            print("Commands coming soon. World root has:", ", ".join(root.children))
        else:
            print(f"[not implemented] {cmd} {' '.join(args)}".rstrip())

    print("Premiere postponed. Come back soon.")


if __name__ == "__main__":
    main()
