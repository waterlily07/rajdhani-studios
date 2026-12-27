# Rajdhani Studios

A Python command-line mystery inspired by MIT Terminus and classic Bollywood
cinema, where every Module 2 and Module 3 Linux command resolves a dramatic
plot twist instead of feeling like a memorized flag.

## Premise

You're a newly hired junior sysadmin at Rajdhani Studios. The master release
reels across eight iconic film sets — Hera Pheri, Yeh Jawaani Hai Deewani,
Bodyguard, Om Shanti Om, Golmaal, 3 Idiots, Don, and Deewar — have been
scrambled minutes before Friday's premiere.

## Status

- [x] Phase 1 — Navigation & file ops (`pwd`, `ls`, `cd`, `cat`, `mkdir`,
      `touch`, `rm`) on all eight sets + `/studio_archive`
- [ ] Phase 2 — Viewing & searching (YJHD, 3 Idiots minus vim)
- [ ] Phase 3 — Permissions, umask, SUID/SGID/sticky, chattr, ACLs (Bodyguard, Om Shanti Om)
- [ ] Phase 4 — Users & groups (Don, Deewar)
- [ ] Phase 5 — vim state machine
- [ ] Phase 6 — Archiving & compression (studio_archive)

All eight film sets are walkable now. Each has narration, a goal hint on
first visit, and at least one readable object. Verbs grow per phase.

## Running

    python -m rajdhani_studios
    # or, after `pip install -e .`:
    rajdhani

Requires Python >= 3.10. No third-party dependencies.

## Development

    python -m venv .venv
    source .venv/bin/activate
    pip install -e .

## Layout

    src/rajdhani_studios/
        cli.py              # REPL loop + command dispatch
        fs.py               # VirtualFS: tree, cwd, visited, flags
        term.py             # tiny ANSI color helpers
        commands_read.py    # cat (grows into head/tail/grep)
        commands_file.py    # mkdir/touch/rm (grows into cp/mv)
        world/
            builder.py      # Node dataclass + build_world()
            __init__.py

## License

MIT
