"""Tiny ANSI color helpers. No dependencies."""

BLUE = "\033[34m"
GREEN = "\033[32m"
CYAN = "\033[36m"
RED = "\033[31m"
DIM = "\033[2m"
RESET = "\033[0m"


def dir_(s: str) -> str:
    return f"{BLUE}{s}{RESET}"


def file_(s: str) -> str:
    return s


def narr(s: str) -> str:
    return f"{CYAN}{s}{RESET}"


def err(s: str) -> str:
    return f"{RED}{s}{RESET}"


def prompt_(s: str) -> str:
    return f"{GREEN}{s}{RESET}"


def dim(s: str) -> str:
    return f"{DIM}{s}{RESET}"
