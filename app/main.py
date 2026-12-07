"""
AgentOS Entrypoint
==================
"""

from os import getenv
from pathlib import Path

from agno.job_queue import QueueConfig
from agno.memory import MemoryManager
from agno.os import AgentOS, CompanyConfig, OSManager
from agno.run import RunContext
from agno.team import Team

from agents.cerebro_doug_demarco import cerebro_doug_demarco
from agents.cerebro_mentores import doug_exe, raya

# from agents.engineers import create_claude_engineer
# from agents.engineers import create_codex_engineer
from app.company import products
from app.interfaces import attach_interfaces, mcp_auth
from app.registry import registry, shared_knowledge, shared_learning
from app.settings import manager_model
from db import get_postgres_db


def scope_manager_memory(team: Team, run_context: RunContext) -> None:
    # Agno falls back to a shared default memory bucket when no user ID is present.
    team.add_memories_to_context = bool(run_context.user_id and run_context.user_id != "default")


runtime_env = getenv("RUNTIME_ENV", "prd")
agentos_url = getenv("AGENTOS_URL", "http://127.0.0.1:8000")
agentos_root = Path(__file__).resolve().parent.parent
db = get_postgres_db()

agent_os = AgentOS(
    db=db,
    mcp=True,
    tracing=True,
    scheduler=True,
    user_isolation=True,
    user_directory=True,
    scheduler_base_url=agentos_url,
    mcp_auth=mcp_auth(agentos_url),
    authorization=runtime_env != "dev",
    manager=OSManager(
        root=agentos_root,
        model=manager_model(),
        learning=shared_learning,
    ),
    company=CompanyConfig(products=products, model=manager_model()),
    queue=QueueConfig(durable=True, db=db),
    knowledge=[shared_knowledge],
    agents=[
        cerebro_doug_demarco,
        doug_exe,
        raya,
        # create_claude_engineer(),
        # create_codex_engineer(),
    ],
    registry=registry,
    config=str(agentos_root / "app" / "config.yaml"),
)

if getenv("OS_MANAGER_READ_MEMORY") == "true" and (manager := agent_os.manager) is not None:
    manager.memory_manager = MemoryManager(db=db)
    manager.add_memories_to_context = True
    manager.update_memory_on_run = False
    manager.pre_hooks = [*(manager.pre_hooks or []), scope_manager_memory]

attach_interfaces(agent_os)
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="app.main:app", host="127.0.0.1", port=8000, reload=False)
