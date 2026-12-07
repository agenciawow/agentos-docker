#!/usr/bin/env python3
"""Start an isolated local AgentOS for an organization created in the Agno UI."""

import argparse
import json
import shutil
import socket
import subprocess
import sys
import time
from http.client import HTTPException
from pathlib import Path
from urllib.request import ProxyHandler, build_opener

from agentos_organizacoes import (
    PROFILES,
    ROOT,
    WOW_PORT,
    compose_command,
    compose_environment,
    docker_command,
    organization_slug,
    profile_port,
    profiles_lock,
)

AGENT_IDS = {"cerebro-doug-demarco", "doug-exe-12", "raya-sys"}
LOCAL_HTTP = build_opener(ProxyHandler({}))


def windows_ports() -> set[int]:
    powershell = shutil.which("powershell.exe")
    if not powershell:
        return set()
    try:
        result = subprocess.run(
            [powershell, "-NoProfile", "-NonInteractive", "-Command", "(Get-NetTCPConnection -State Listen).LocalPort"],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=10,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return set()
    return {int(line) for line in result.stdout.split() if line.isascii() and line.isdecimal()}


def available_port() -> int:
    reserved = {WOW_PORT, *windows_ports(), *(profile_port(path) for path in PROFILES.glob("*.env"))}
    for port in range(WOW_PORT + 1, 65536):
        if port in reserved:
            continue
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
            try:
                listener.bind(("127.0.0.1", port))
            except OSError:
                continue
            return port
    raise RuntimeError("Nenhuma porta local disponível para outro AgentOS.")


def get_profile(slug: str) -> tuple[Path, int]:
    profile = PROFILES / f"{slug}.env"
    if profile.exists():
        return profile, profile_port(profile)

    port = WOW_PORT if slug == "wow" else available_port()
    pending = profile.with_suffix(".new")
    pending.write_text(f"AGENTOS_ORG_SLUG={slug}\nAGENTOS_ORG_PORT={port}\n", encoding="utf-8")
    pending.replace(profile)
    return profile, port


def check_instance(port: int) -> None:
    local = f"http://127.0.0.1:{port}"
    windows_curl = shutil.which("curl.exe")
    deadline = time.monotonic() + 60
    while True:
        try:
            with LOCAL_HTTP.open(f"{local}/health", timeout=2) as response:
                health = json.load(response)
            if health.get("status") != "ok":
                raise ValueError("A API ainda está iniciando.")
            if windows_curl:
                check = subprocess.run(
                    [windows_curl, "--noproxy", "*", "-fsS", "--max-time", "5", f"http://localhost:{port}/health"],
                    capture_output=True,
                    text=True,
                    timeout=7,
                    check=False,
                )
                if check.returncode or json.loads(check.stdout or "null") != health:
                    raise ValueError("O Windows ainda não alcança a mesma API que o WSL.")
            break
        except (OSError, HTTPException, ValueError, subprocess.TimeoutExpired) as error:
            if time.monotonic() >= deadline:
                raise RuntimeError(f"O AgentOS não ficou disponível em localhost:{port}. {error}") from error
            time.sleep(1)

    with LOCAL_HTTP.open(f"{local}/agents", timeout=5) as response:
        agents = {agent["id"] for agent in json.load(response)}
    if missing := AGENT_IDS - agents:
        raise RuntimeError(f"Atualize a imagem do AgentOS. Agentes ausentes: {', '.join(sorted(missing))}.")


def start_organization(name: str) -> int:
    docker = docker_command()
    slug = organization_slug(name)
    with profiles_lock():
        profile, port = get_profile(slug)
        compose = compose_command(docker, slug, profile)
        print(f"Subindo o AgentOS de {name} na porta {port}…", flush=True)
        subprocess.run([*compose, "up", "-d"], cwd=ROOT, env=compose_environment(), check=True)
        check_instance(port)
    return port


def main() -> int:
    parser = argparse.ArgumentParser(description="Cria ou inicia o AgentOS local de uma organização.")
    parser.add_argument("nome", nargs="?", help="Nome da organização como aparece no painel do Agno")
    args = parser.parse_args()
    try:
        name = (args.nome if args.nome is not None else input("Qual é o nome da organização? ")).strip()
        if not name:
            parser.error("informe o nome da organização.")
        port = start_organization(name)
    except (EOFError, OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"Falha ao preparar o AgentOS. {error}", file=sys.stderr)
        return 1

    print(f"\n{name} está pronto. Na organização do painel, abra Connect → Local.")
    print(f"Endpoint URL   http://localhost:{port}")
    print(f"Name           {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
