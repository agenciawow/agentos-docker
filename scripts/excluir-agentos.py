#!/usr/bin/env python3
"""Remove the Docker services and local data for an AgentOS organization."""

import argparse
import json
import subprocess
import sys

from agentos_organizacoes import (
    PROFILES,
    ROOT,
    compose_command,
    compose_environment,
    docker_command,
    organization_slug,
    profile_port,
    profiles_lock,
)


def project_containers(docker: list[str], project: str) -> list[str]:
    return subprocess.check_output(
        [*docker, "ps", "--all", "--quiet", "--filter", f"label=com.docker.compose.project={project}"],
        text=True,
    ).split()


def existing_project_volumes(docker: list[str], expected: set[str]) -> set[str]:
    volumes = subprocess.check_output([*docker, "volume", "ls", "--format", "{{.Name}}"], text=True)
    return expected.intersection(volumes.splitlines())


def verify_project(docker: list[str], compose: list[str], env: dict[str, str], project: str) -> set[str]:
    config = json.loads(subprocess.check_output([*compose, "config", "--format", "json"], cwd=ROOT, env=env, text=True))
    expected_volumes = {f"{project}_pgdata", f"{project}_workspace"}
    volumes = {item.get("name") for item in config.get("volumes", {}).values() if not item.get("external")}
    services = {item.get("container_name") for item in config.get("services", {}).values()}
    if config.get("name") != project or volumes != expected_volumes or services != {f"{project}-api", f"{project}-db"}:
        raise RuntimeError("A configuração do Docker não corresponde ao AgentOS selecionado.")

    containers = project_containers(docker, project)
    if containers:
        owner_label = '{{index .Config.Labels "com.docker.compose.project.working_dir"}}'
        owners = subprocess.check_output([*docker, "inspect", "--format", owner_label, *containers], text=True)
        if set(owners.splitlines()) != {str(ROOT)}:
            raise RuntimeError("Os contêineres do projeto pertencem a outro diretório.")

    present_volumes = existing_project_volumes(docker, expected_volumes)
    if present_volumes:
        project_label = '{{index .Labels "com.docker.compose.project"}}'
        owners = subprocess.check_output(
            [*docker, "volume", "inspect", "--format", project_label, *sorted(present_volumes)], text=True
        )
        if set(owners.splitlines()) != {project}:
            raise RuntimeError("Os volumes encontrados pertencem a outro projeto.")
    return expected_volumes


def remove_organization(name: str) -> bool:
    slug = organization_slug(name)
    project = f"agentos-{slug}"
    profile = PROFILES / f"{slug}.env"

    with profiles_lock():
        if not profile.is_file():
            raise RuntimeError(f"Nenhum AgentOS local cadastrado com o nome {name}.")
        port = profile_port(profile)
        docker = docker_command()
        compose = compose_command(docker, slug, profile)
        env = compose_environment()
        volumes = verify_project(docker, compose, env, project)

        print(f"Organização {name} · AgentOS local em http://localhost:{port}")
        print("A exclusão apaga as conversas, memórias, fichas e arquivos deste AgentOS.")
        confirmation = f"EXCLUIR {name}"
        if input(f"Digite {confirmation!r} para confirmar. ").strip() != confirmation:
            return False

        subprocess.run([*compose, "down", "--volumes"], cwd=ROOT, env=env, check=True)
        if project_containers(docker, project) or existing_project_volumes(docker, volumes):
            raise RuntimeError(
                "Ainda há contêineres ou volumes da organização. Rode o comando novamente para concluir."
            )
        profile.unlink()
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Exclui o AgentOS local e os dados da organização selecionada.")
    parser.add_argument("nome", nargs="?", help="Nome da organização como aparece no painel do Agno")
    args = parser.parse_args()
    try:
        name = (args.nome if args.nome is not None else input("Qual organização você quer excluir? ")).strip()
        if not name:
            parser.error("informe o nome da organização.")
        if not remove_organization(name):
            print("Exclusão cancelada.")
            return 0
    except (EOFError, KeyboardInterrupt) as error:
        print("Operação interrompida.", file=sys.stderr)
        return 130 if isinstance(error, KeyboardInterrupt) else 1
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"Falha ao excluir o AgentOS. {error}", file=sys.stderr)
        return 1

    print(f"\nO AgentOS local de {name} foi excluído.")
    print(f"Para excluir também a organização, selecione {name} nas configurações do painel do Agno.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
