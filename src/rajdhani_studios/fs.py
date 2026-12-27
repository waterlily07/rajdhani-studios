from rajdhani_studios.world.builder import Node


class VirtualFS:
    """Holds the world tree plus the player's current location and story state."""

    def __init__(self, root: Node) -> None:
        self.root = root
        self.cwd: list[str] = []          # [] means "/"
        self.visited: set[str] = set()    # absolute paths of dirs entered
        self.flags: set[str] = set()      # story flags ("read_note", ...)

    # --- path helpers ---

    def cwd_path(self) -> str:
        return "/" + "/".join(self.cwd) if self.cwd else "/"

    def resolve(self, path: str) -> Node | None:
        """Resolve absolute or relative path to a Node, or None if missing."""
        if path == "~" or path.startswith("~/"):
            path = path[1:] or "/"
        if path.startswith("/"):
            parts: list[str] = []
        else:
            parts = list(self.cwd)

        for seg in path.split("/"):
            if seg in ("", "."):
                continue
            if seg == "..":
                if parts:
                    parts.pop()
                continue
            node = self._walk(parts)
            if node is None or seg not in node.children:
                return None
            parts.append(seg)

        return self._walk(parts)

    def _walk(self, parts: list[str]) -> Node | None:
        node = self.root
        for seg in parts:
            child = node.children.get(seg)
            if child is None:
                return None
            node = child
        return node
