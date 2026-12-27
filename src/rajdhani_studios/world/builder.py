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


def _dir(name: str, **kw) -> Node:
    return Node(name=name, kind="dir", **kw)


def _file(name: str, **kw) -> Node:
    kw.setdefault("mode", 0o644)
    return Node(name=name, kind="file", **kw)


def build_world() -> Node:
    """Return the root Node of the Rajdhani Studios filesystem.

    All eight film sets are present; each has narration, a goal, and objects
    you can read. Commands that need more verbs (cp, mv, chmod, grep, ...)
    will land in later phases.
    """
    root = _dir("/", mode=0o755)

    # ---------------------------------------------------------------- Hera Pheri
    hera = _dir(
        "hera_pheri",
        first_visit=(
            "You step into Hera Pheri — Baburao's cluttered garage-office.\n"
            "Two junk folders sit in the corner. The master reel is bolted to the wall."
        ),
        description="Baburao eyes you from behind a teapot.",
        goal="Read the note. Clear the junk. Don't touch the master reel.",
    )
    hera.children["old_canister"] = _dir(
        "old_canister", description="Smells of stale chai. Clearly junk.",
    )
    hera.children["empty_box"] = _dir(
        "empty_box", description="Empty, but Baburao won't let you touch it.",
    )
    hera.children["master_reel"] = _dir(
        "master_reel", mode=0o700, description="Bolted to the wall. Do NOT touch.",
    )
    hera.children["note"] = _file(
        "note",
        content="Utha le re baba... dono bakwaas folder uda do, master ko haath mat lagana.",
        on_read="Baburao nods approvingly. You now know which folders are decoys.",
        sets_flag="read_hera_note",
    )
    root.children["hera_pheri"] = hera

    # ---------------------------------------------------------------- Golmaal
    golmaal = _dir(
        "golmaal",
        first_visit=(
            "Golmaal — a set full of flashy props that look real but aren't.\n"
            "Somewhere here is a prop the crew actually needs."
        ),
        description="Props everywhere. Most of them are fake.",
        goal="Find the one prop that isn't a decoy.",
    )
    golmaal.children["poster"] = _file(
        "poster",
        content="A poster for a film nobody's heard of. Glossy. Suspicious.",
        on_read="Har chamakti cheez sona nahi hota...",
        sets_flag="read_golmaal_poster",
    )
    golmaal.children["lamp"] = _file(
        "lamp",
        content="A prop lamp. Wired to nothing. Looks great on camera.",
    )
    golmaal.children["fake_reel"] = _dir(
        "fake_reel",
        description="A reel canister. Empty. The label says 'MASTER' but it's a prop.",
    )
    golmaal.children["prop_box"] = _dir(
        "prop_box",
        description="A crate of odds and ends. Maybe the real prop is inside.",
    )
    root.children["golmaal"] = golmaal

    # ---------------------------------------------------------------- YJHD
    yjhd = _dir(
        "yjhd",
        first_visit=(
            "Yeh Jawaani Hai Deewani — a Manali trip set.\n"
            "Live trip logs are scrolling somewhere in this room."
        ),
        description="The mountain air is fake, but the logs are real.",
        goal="Watch the live log. Read the first five lines of the trip diary.",
    )
    yjhd.children["trip_log"] = _file(
        "trip_log",
        content=(
            "Day 1: Manali. Everyone is excited.\n"
            "Day 2: The camera battery died.\n"
            "Day 3: Rained out. Shot indoors.\n"
            "Day 4: Rained out again.\n"
            "Day 5: Finally, a shot. Naina cried.\n"
            "Day 6: Wrap. Everyone cried."
        ),
        on_read="This is the log you'll need to tail -f later, once the command exists.",
        sets_flag="read_yjhd_log",
    )
    yjhd.children["diary"] = _file(
        "diary",
        content="A leather diary. First page has a date. The rest is smudged.",
    )
    yjhd.children["lens"] = _file(
        "lens",
        content="A camera lens. Scratched. Worth nothing, worth everything.",
    )
    root.children["yjhd"] = yjhd

    # ---------------------------------------------------------------- 3 Idiots
    three_idiots = _dir(
        "3_idiots",
        first_visit=(
            "3 Idiots — an engineering college set.\n"
            "A sabotaged script sits on the desk. Someone's render outranks yours."
        ),
        description="The saboteur's work is still here.",
        goal="Find the oversized reel and the hidden string. Fix the script later in vim.",
    )
    three_idiots.children["script"] = _file(
        "script",
        content="All izz well... all izz well... but the file is broken on line 3.",
        on_read="You'll edit this in vim later. For now, know it's sabotaged.",
        sets_flag="read_3idiots_script",
    )
    three_idiots.children["oversized_reel"] = _file(
        "oversized_reel",
        content="A reel that shouldn't exist. Way too big for a normal file.",
        on_read="find -size +100M will find this in Phase 2.",
        sets_flag="read_3idiots_reel",
    )
    three_idiots.children["rival_crew"] = _dir(
        "rival_crew",
        description="A rival crew's directory. Their render always ranks above yours.",
    )
    root.children["3_idiots"] = three_idiots

    # ---------------------------------------------------------------- Bodyguard
    bodyguard = _dir(
        "bodyguard",
        first_visit=(
            "Bodyguard — a private security set.\n"
            "A shared folder is set to 777. A private script is too open."
        ),
        description="Someone here doesn't believe in least privilege.",
        goal="Tighten the permissions. Grant only what's needed, nothing more.",
    )
    bodyguard.children["private_script"] = _file(
        "private_script",
        mode=0o777,
        content="A script that should be private. Someone chmod 777'd it by mistake.",
        on_read="Mujhpar ek ehsaan karna... fix these permissions once you can.",
        sets_flag="read_bodyguard_script",
    )
    bodyguard.children["shared_folder"] = _dir(
        "shared_folder",
        mode=0o777,
        description="A shared folder with the sticky bit set. Others' files are safe here.",
    )
    bodyguard.children["umask_note"] = _file(
        "umask_note",
        content="umask 022 means new files get 644, new dirs get 755. Remember that.",
    )
    root.children["bodyguard"] = bodyguard

    # ---------------------------------------------------------------- Om Shanti Om
    om_shanti_om = _dir(
        "om_shanti_om",
        first_visit=(
            "Om Shanti Om — a reincarnation set.\n"
            "A single permission bit blocks a command that otherwise looks identical."
        ),
        description="Everything here is one bit away from working.",
        goal="Inspect the ACLs. Clear the immutable lock. Grant explicit access.",
    )
    om_shanti_om.children["reincarnation_reel"] = _file(
        "reincarnation_reel",
        mode=0o400,
        content="A reel that seems locked by one bit. It's not the whole story — check the ACLs.",
        on_read="Ek chutki sindoor ki keemat... one bit, one lock, one command.",
        sets_flag="read_oso_reel",
    )
    om_shanti_om.children["immutable_lock"] = _file(
        "immutable_lock",
        xattrs={"immutable": "1"},
        content="Even root can't write to this until chattr -i clears the flag.",
        on_read="Picture abhi baaki hai mere dost — Act 3 isn't over.",
        sets_flag="read_oso_lock",
    )
    om_shanti_om.children["acl_note"] = _file(
        "acl_note",
        content="setfacl -m u:username:rwx grants one user explicit access. getfacl shows it.",
    )
    root.children["om_shanti_om"] = om_shanti_om

    # ---------------------------------------------------------------- Don
    don = _dir(
        "don",
        first_visit=(
            "Don — a crime-thriller set.\n"
            "Somewhere in this room is the body-double account. It's not in the ledger."
        ),
        description="The twin is hiding in plain sight.",
        goal="Find don_twin. Use /etc/passwd, not the ledger.",
    )
    don.children["ledger"] = _file(
        "ledger",
        content=(
            "Crew ledger:\n"
            "don\n"
            "don_twin\n"
            "inspector\n"
            "— but a ledger lies. The real list is /etc/passwd."
        ),
        on_read="Don ko pakadna mushkil hi nahi, namumkin hai!",
        sets_flag="read_don_ledger",
    )
    don.children["passwd_link"] = _file(
        "passwd_link",
        content="(will be a symlink to /etc/passwd in Phase 4; for now, a note.)",
        on_read="The real list is in /etc/passwd. That file isn't in this world yet.",
    )
    don.children["twin_room"] = _dir(
        "twin_room",
        description="A locked room. The body-double sleeps here. Nothing else does.",
    )
    root.children["don"] = don

    # ---------------------------------------------------------------- Deewar
    deewar = _dir(
        "deewar",
        first_visit=(
            "Deewar — a 1970s Bombay set.\n"
            "Two accounts stand side by side: one bloated with flags, one clean."
        ),
        description="Every flag is a line in a wall.",
        goal="Compare the bloated account to the clean one. Keep the clean.",
    )
    deewar.children["clean_account"] = _file(
        "clean_account",
        content="useradd -m -s /bin/bash -c \"Full Name\" -g primary -G supp",
        on_read="Mere paas maa hai — and a clean account.",
        sets_flag="read_deewar_clean",
    )
    deewar.children["bloated_account"] = _file(
        "bloated_account",
        content="Too many groups. Too many flags. Too many things nobody needed.",
        on_read="Aaj mere paas gaadi hai, bangla hai, paisa hai... but no discipline.",
        sets_flag="read_deewar_bloated",
    )
    deewar.children["wall"] = _dir(
        "wall",
        description="A wall with names scratched on it. One name per line.",
    )
    root.children["deewar"] = deewar

    # ---------------------------------------------------------------- studio_archive
    studio_archive = _dir(
        "studio_archive",
        first_visit=(
            "Studio Archive — the final cut lives here.\n"
            "Eight reels, one projector path, and an extraction waiting to happen."
        ),
        description="The archive smells of oil and old film.",
        goal="Preview the bundles, compress the reels, extract the final cut.",
    )
    studio_archive.children["reels"] = _dir(
        "reels",
        description="A folder of all eight movie reels. Not yet compressed.",
    )
    studio_archive.children["projector_path"] = _dir(
        "projector_path",
        description="Where the final cut must be extracted. Currently empty.",
    )
    studio_archive.children["archive_note"] = _file(
        "archive_note",
        content="tar -czvf, tar -xzvf -C /target/, tar -cjvf, tar -cJvf, tar -tvf. gzip -k, zip -r, unzip -l.",
    )
    root.children["studio_archive"] = studio_archive

    return root
