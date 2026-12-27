from rajdhani_studios.fs import VirtualFS


def cmd_cat(fs: VirtualFS, args: list[str]) -> None:
    if not args:
        print("cat: missing file operand")
        return

    for target in args:
        node = fs.resolve(target)
        if node is None:
            print(f"cat: {target}: No such file or directory")
            continue
        if node.kind == "dir":
            print(f"cat: {target}: Is a directory")
            continue

        if node.content is not None:
            print(node.content)

        # Narrative hook — fires once per file, then sets the story flag.
        if node.on_read and node.sets_flag not in fs.flags:
            print(node.on_read)
            if node.sets_flag:
                fs.flags.add(node.sets_flag)
