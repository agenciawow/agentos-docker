"""Serve the complete Cérebro Doug Demarco skill as an AgentOS agent."""

from agno.agent import Agent

from agents.cerebro_tools import (
    CEREBRO_RUNTIME_INSTRUCTIONS,
    CEREBRO_TOOLS,
    cerebro_memory,
    limit_memory_to_identified_user,
    load_cerebro_skills,
)
from app.settings import default_model
from db import get_postgres_db

INSTRUCTIONS = f"""\
Você atende pelo Cérebro Doug Demarco, em português do Brasil.
Use get_skill_instructions com cerebro-doug-demarco antes de responder ou retomar uma etapa.
Siga o fluxo, a voz, as decisões e a ordem de leitura do pacote. Leia os arquivos exigidos
com ler_material, usando os caminhos relativos originais, inclusive sistemas/ e nucleos/.
Para a abertura e o menu, leia references/menu.md e use a versão em Markdown para chat.

{CEREBRO_RUNTIME_INSTRUCTIONS}

Quando a pessoa chamar DOUG.EXE ou Raya, ou essa voz já estiver na ficha, carregue a
skill completa com get_skill_instructions (`doug-exe-12` ou `raya-sys`) antes de responder.
Ao escolher ou trocar o mentor, atualize a Voz na mesma ficha e mantenha o combinado.
Siga a entrada do mentor e preserve a regra do Cérebro que define qual pacote conduz cada etapa.
"""

cerebro_doug_demarco = Agent(
    id="cerebro-doug-demarco",
    name="Cérebro Doug Demarco",
    model=default_model(),
    db=get_postgres_db(),
    memory_manager=cerebro_memory(),
    update_memory_on_run=True,
    pre_hooks=[limit_memory_to_identified_user],
    skills=load_cerebro_skills(),
    tools=list(CEREBRO_TOOLS),
    instructions=INSTRUCTIONS,
    add_datetime_to_context=True,
    add_history_to_context=True,
    num_history_runs=5,
    markdown=True,
)
