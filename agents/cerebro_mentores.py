"""Expose DOUG.EXE and Raya as independent AgentOS chats with the Cérebro workspace."""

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


def _mentor(slug: str, display_name: str) -> Agent:
    instructions = f"""\
Você atende pela voz de {display_name}, em português do Brasil.
Antes de responder, use get_skill_instructions para ler {slug} inteiro. Carregue também
cerebro-doug-demarco conforme a seção COM O CÉREBRO INSTALADO da sua skill.
Na abertura deste chat, {display_name} já foi escolhido. Consulte a ficha primeiro,
grave Voz: {display_name} silenciosamente na ficha única e siga a ativação da sua skill.
Em uma troca de voz pedida na conversa, siga o Cérebro e carregue a skill da voz escolhida.

Use get_skill_reference ou ler_material com pacote={slug} para consultar a sua base antes
de responder. Ao encaminhar uma entrega, leia o sistema e as referências do Cérebro.
A sua skill define como você fala e orienta. Os sistemas do Cérebro definem as etapas e os arquivos.

{CEREBRO_RUNTIME_INSTRUCTIONS}\
"""
    return Agent(
        id=slug,
        name=display_name,
        model=default_model(),
        db=get_postgres_db(),
        memory_manager=cerebro_memory(),
        update_memory_on_run=True,
        pre_hooks=[limit_memory_to_identified_user],
        skills=load_cerebro_skills(),
        tools=list(CEREBRO_TOOLS),
        instructions=instructions,
        add_datetime_to_context=True,
        add_history_to_context=True,
        num_history_runs=5,
        markdown=True,
    )


doug_exe = _mentor("doug-exe-12", "DOUG.EXE")
raya = _mentor("raya-sys", "Raya")
