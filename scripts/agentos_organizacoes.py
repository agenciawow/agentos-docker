"""Shared configuration for the local AgentOS organization commands."""

import hashlib
import os
import re
import shutil
import subprocess
import unicodedata
from collections.abc import Iterator
from contextlib import contextmanager
from fcntl import LOCK_EX, flock
from getpass import getuser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILES = ROOT / "tmp" / "agentos-organizacoes"
WOW_PORT = 8001


def organization_slug(name: str) -> str:
    identity = unicodedata.normalize("NFC", " ".join(name.split()).casefold())
    if identity == "wow":
        return "wow"
    ascii_name = unicodedata.normalize("NFKD", identity).encode("ascii", "ignore").decode()
    prefix = re.sub(r"[^a-z0-9]+", "-", ascii_name).strip("-")[:38].rstrip("-") or "org"
    suffix = hashlib.sha256(identity.encode()).hexdigest()[:10]
    return f"{prefix}-{suffix}"


def docker_command() -> list[str]:
    check = ["info", "--format", "{{.ServerVersion}}"]
    docker = ["docker"]
    status = subprocess.run(docker + check, capture_output=True, text=True, check=False)
    if status.returncode == 0:
        return docker
    if "permission denied" in status.stderr.lower() and shutil.which("sudo"):
        same_user = ["sudo", "-n", "-u", getuser(), "-g", "docker", "--", "docker"]
        access = subprocess.run(same_user + check, capture_output=True, text=True, check=False)
        if access.returncode == 0:
            return same_user
    raise RuntimeError("O Docker está indisponível neste terminal.\n" + status.stderr.strip())


def profile_port(path: Path) -> int:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("AGENTOS_ORG_PORT="):
            port = int(line.split("=", 1)[1])
            if WOW_PORT <= port <= 65535:
                return port
    raise ValueError(f"A configuração {path.name} precisa de uma porta válida.")


@contextmanager
def profiles_lock() -> Iterator[None]:
    PROFILES.mkdir(parents=True, exist_ok=True)
    with (PROFILES / ".lock").open("a", encoding="utf-8") as lock:
        flock(lock, LOCK_EX)
        yield


def compose_command(docker: list[str], slug: str, profile: Path) -> list[str]:
    return [
        *docker,
        "compose",
        "--project-name",
        f"agentos-{slug}",
        "--env-file",
        ".env",
        "--env-file",
        str(profile),
        "-f",
        "compose.yaml",
        "-f",
        "compose.wow.yaml",
    ]


def compose_environment() -> dict[str, str]:
    env = os.environ.copy()
    env.pop("AGENTOS_ORG_SLUG", None)
    env.pop("AGENTOS_ORG_PORT", None)
    return env
