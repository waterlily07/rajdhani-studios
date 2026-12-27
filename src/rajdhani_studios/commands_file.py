from rajdhani_studios.fs import VirtualFS
from rajdhani_studios.world.builder import Node


def _parent_and_name(fs: VirtualFS, path: str) -> tuple[Node | None, str]:
    """Split a path into (parent_node, final_segment)."""
    if path.startswith("/"):
        base_parts: list[str] = []
    else:
        base_parts = list(fs.cwd)

    segs = [s for s in path.split("/") if s and s != "."]
    if not segs:
        return None, ""

    final = segs[-1]
    parent_parts = base_parts[:]
    for seg in segs[:-1]:
        if seg == "..":
            if parent_parts:
                parent_parts.pop()
        else:
            parent_parts.append(seg)

    return fs._walk(parent_parts), final


def cmd_mkdir(fs: VirtualFS, args: list[str]) -> None:
    parents = False
    targets: list[str] = []
    for a in args:
        if a.startswith("-") and len(a) > 1:
            if "p" in a[1:]:
                parents = True
        else:
            targets.append(a)

    if not targets:
        print("mkdir: missing operand")
        return

    for target in targets:
        # Start from the right base (root or cwd).
        if target.startswith("/"):
            cur = fs.root
            parts: list[str] = []
        else:
            cur = fs._walk(fs.cwd)
            parts = list(fs.cwd)

        segs = [s for s in target.split("/") if s and s != "."]
        for i, seg in enumerate(segs):
            if seg == "..":
                if parts:
                    parts.pop()
                    cur = fs._walk(parts)
                continue

            is_last = (i == len(segs) - 1)
            if seg in cur.children:
                child = cur.children[seg]
                if child.kind != "dir":
                    print(f"mkdir: cannot create directory '{target}': Not a directory")
                    break
                cur = child
                parts.append(seg)
                if is_last and not parents:
                    print(f"mkdir: cannot create directory '{target}': File exists")
                continue

            if not parents and not is_last:
                print(f"mkdir: cannot create directory '{target}': No such file or directory")
                break

            new_dir = Node(name=seg, kind="dir", mode=0o755)
            cur.children[seg] = new_dir
            cur = new_dir
            parts.append(seg)


def cmd_touch(fs: VirtualFS, args: list[str]) -> None:
    if not args:
        print("touch: missing file operand")
        return

    for target in args:
        parent, name = _parent_and_name(fs, target)
        if parent is None or parent.kind != "dir":
            print(f"touch: cannot touch '{target}': No such file or directory")
            continue
        if name in parent.children:
            continue  # exists — no mtime tracking, so nothing to do
        parent.children[name] = Node(name=name, kind="file", mode=0o644, content="")


def cmd_rm(fs: VirtualFS, args: list[str]) -> None:
    recursive = False
    targets: list[str] = []
    for a in args:
        if a.startswith("-") and len(a) > 1:
            if "r" in a[1:] or "R" in a[1:]:
                recursive = True
        else:
            targets.append(a)

    if not targets:
        print("rm: missing operand")
        return

    for target in targets:
        node = fs.resolve(target)
        if node is None:
            print(f"rm: cannot remove '{target}': No such file or directory")
            continue

        # --- Hera Pheri dialogue hook ---
        if node.name == "master_reel":
            print("Utha le re baba utha le, mujhe amir ko nahi in do garib ko utha le!")
            print("(Baburao slaps your hand away from the bolted master reel.)")
            continue

        if node.kind == "dir" and any(node.children.values()) and not recursive:
            print(f"rm: cannot remove '{target}': Is a directory")
            continue

        parent, name = _parent_and_name(fs, target)
        if parent is None or name not in parent.children:
            print(f"rm: cannot remove '{target}': No such file or directory")
            continue
        del parent.children[name]
