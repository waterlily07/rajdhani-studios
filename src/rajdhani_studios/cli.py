import shlex

from rajdhani_studios.fs import VirtualFS
from rajdhani_studios.commands_read import cmd_cat
from rajdhani_studios.commands_file import cmd_mkdir, cmd_touch, cmd_rm
from rajdhani_studios.world.builder import build_world


def _cmd_pwd(fs: VirtualFS, args: list[str]) -> None:
    print(fs.cwd_path())


def _cmd_ls(fs: VirtualFS, args: list[str]) -> None:
    node = fs._walk(fs.cwd)
    if node is None:
        print("ls: cannot access current directory")
        return
    for name in sorted(node.children):
        child = node.children[name]
        suffix = "/" if child.kind == "dir" else ""
        print(f"{name}{suffix}")


def _cmd_cd(fs: VirtualFS, args: list[str]) -> None:
    target = args[0] if args else "/"
    node = fs.resolve(target)
    if node is None:
        print(f"cd: {target}: No such file or directory")
        return
    if node.kind != "dir":
        print(f"cd: {target}: Not a directory")
        return

    if target.startswith("/"):
        fs.cwd = []
    parts = [p for p in target.split("/") if p and p != "."]
    for seg in parts:
        if seg == "..":
            if fs.cwd:
                fs.cwd.pop()
        else:
            fs.cwd.append(seg)

    path = fs.cwd_path()
    if path not in fs.visited and node.first_visit:
        print(node.first_visit)
        fs.visited.add(path)
    elif node.description:
        print(node.description)


def main() -> None:
    fs = VirtualFS(build_world())
    print("Rajdhani Studios — premiere in progress.")
    print("Type 'help' for commands, 'exit' to quit.\n")

    while True:
        try:
            line = input(f"rajdhani@studio:{fs.cwd_path()}$ ")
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
            print("Commands: pwd, ls, cd, cat, mkdir, touch, rm, exit")
        elif cmd == "pwd":
            _cmd_pwd(fs, args)
        elif cmd == "ls":
            _cmd_ls(fs, args)
        elif cmd == "cd":
            _cmd_cd(fs, args)
        elif cmd == "cat":
            cmd_cat(fs, args)
        elif cmd == "mkdir":
            cmd_mkdir(fs, args)
        elif cmd == "touch":
            cmd_touch(fs, args)
        elif cmd == "rm":
            cmd_rm(fs, args)
        else:
            print(f"[not implemented] {cmd}")

    print("Premiere postponed. Come back soon.")


if __name__ == "__main__":
    main()
