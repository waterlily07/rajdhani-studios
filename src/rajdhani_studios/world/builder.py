from dataclasses import dataclass, field


@dataclass
class Node:
    name: str
    kind: str                                   # "dir" | "file"
    register: str = "object"                    # "object" | "system"
    children: dict[str, "Node"] = field(default_factory=dict)
    inode: int = 0
    owner: str = "rajdhani"
    group: str = "crew"
    mode: int = 0o755
    xattrs: dict[str, str] = field(default_factory=dict)
    acl: dict[str, str] = field(default_factory=dict)
    content: str | None = None
    description: str | None = None
    first_visit: str | None = None
    on_read: str | None = None
    sets_flag: str | None = None
    goal: str | None = None


def build_world() -> Node:
    """Return the root Node of the Rajdhani Studios filesystem.

    Phase 1 only: /hera_pheri and /golmaal.
    Everything else gets added in later phases.
    """
    root = Node(name="/", kind="dir", mode=0o755)

    hera = Node(
        name="hera_pheri",
        kind="dir",
        mode=0o755,
        first_visit=(
            "You step into Hera Pheri — Baburao's cluttered garage-office.\n"
            "Two junk folders sit in the corner. The master reel is bolted to the wall."
        ),
        description="Baburao eyes you from behind a teapot.",
        goal="Read the note. Clear the junk. Don't touch the master reel.",
    )
    hera.children["old_canister"] = Node(
        name="old_canister", kind="dir", mode=0o755,
        description="Smells of stale chai. Clearly junk.",
    )
    hera.children["empty_box"] = Node(
        name="empty_box", kind="dir", mode=0o755,
        description="Empty, but Baburao won't let you touch it.",
    )
    hera.children["master_reel"] = Node(
        name="master_reel", kind="dir", mode=0o700,
        description="Bolted to the wall. Do NOT touch.",
    )
    hera.children["note"] = Node(
        name="note", kind="file", mode=0o644,
        content="Utha le re baba... dono bakwaas folder uda do, master ko haath mat lagana.",
        on_read="Baburao nods approvingly. You now know which folders are decoys.",
        sets_flag="read_note",
    )
    root.children["hera_pheri"] = hera

    golmaal = Node(
        name="golmaal", kind="dir", mode=0o755,
        first_visit="Golmaal — a set full of flashy props that look real but aren't.",
        description="Props everywhere. Most of them are fake.",
    )
    root.children["golmaal"] = golmaal

    return root
