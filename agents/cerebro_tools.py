"""Read the Cérebro package and run its file-based workflows in a private workspace."""

from asyncio import to_thread
from hashlib import sha256
from io import BytesIO
from json import loads
from mimetypes import guess_type
from os import environ
from pathlib import Path
from re import fullmatch
from subprocess import TimeoutExpired, run
from sys import executable
from tempfile import NamedTemporaryFile
from typing import Literal
from uuid import uuid4
from zipfile import ZIP_DEFLATED, ZipFile

from agno.agent import Agent
from agno.media import File, Image
from agno.memory import MemoryManager
from agno.run import RunContext
from agno.skills import LocalSkills, Skills
from agno.tools.function import ToolResult

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SKILL_ROOT = PROJECT_ROOT / "skills" / "cerebro-doug-demarco"
WORKSPACE_ROOT = PROJECT_ROOT / "tmp" / "cerebro-workspaces"
SKILL_PACKAGES = {name: SKILL_ROOT.parent / name for name in ("cerebro-doug-demarco", "doug-exe-12", "raya-sys")}

CEREBRO_RUNTIME_INSTRUCTIONS = """\
Esta integração tem pasta de trabalho persistente por pessoa, compartilhada entre o Cérebro e os mentores.
Use listar_arquivos no lugar de ls e ler_arquivo ou salvar_arquivo para ficha.md,
arquivos-canonicos/ e entregaveis/. Na primeira solicitação da sessão, confira a ficha e os canônicos.
Mantenha os campos da ficha única do Cérebro. Quando a pessoa escolher uma voz, preserve o restante da ficha.
Use as memórias da pessoa para reconhecer o negócio e retomar fatos que ela já confirmou em outro chat.
Se um sistema precisar de um arquivo que a pessoa anexou, use importar_anexo para guardá-lo.

Use ler_material para abrir os caminhos relativos originais, inclusive sistemas/ e nucleos/.
Informe pacote=doug-exe-12 ou pacote=raya-sys para ler arquivos da respectiva base do mentor.
Use pacote=cerebro-doug-demarco para o material do Cérebro ou deixe o argumento vazio.
Um caminho com o prefixo do pacote também identifica a pasta correta.

Quando o fluxo pedir um script, use gerar_saida para nucleos/saida/gerar_saida.py e
executar_script para os demais. Verifique o que foi criado e use entregar_arquivos para
anexar o resultado. Se um formato não foi criado, aplique a alternativa de nucleos/saida.md.
Pode sinalizar o plano em uma frase. Mostre o texto final uma única vez, depois de verificar os arquivos.
"""

PAGE_SCRIPTS = {
    "montar_carta_convite.py": "sistemas/montador-de-oferta-obvia/scripts/montar_carta_convite.py",
    "montar_pagina_consultoria.py": "sistemas/montador-de-oferta-obvia/scripts/montar_pagina_consultoria.py",
    "preencher_pagina_lowticket.py": "sistemas/multiplicador-de-ofertas/scripts/preencher_pagina_lowticket.py",
    "preencher_pagina_obrigado.py": "sistemas/multiplicador-de-ofertas/scripts/preencher_pagina_obrigado.py",
}
STORYADS_SCRIPT = "sistemas/magnetizador-de-perfil/scripts/planilha_teste_storyads.py"
CHARACTER_SCRIPT = "sistemas/instalador-de-crencas/scripts/contar_caracteres.py"
GENERATOR = "nucleos/saida/gerar_saida.py"
OUTPUT_TEXT_OPTIONS = {
    "titulo",
    "subtitulo",
    "kicker",
    "autor",
    "promessa",
    "selo",
    "cor",
    "fonte",
    "papel",
    "fundo",
    "como-usar",
}
OUTPUT_FLAGS = {"para-cliente", "sem-rosto"}


def _workspace(run_context: RunContext) -> Path:
    owner = run_context.user_id or run_context.session_id
    directory = WORKSPACE_ROOT / sha256(owner.encode()).hexdigest()
    directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    return directory


def _path(root: Path, relative: str) -> Path:
    resolved_root = root.resolve()
    target = (resolved_root / relative).resolve()
    if Path(relative).is_absolute() or not target.is_relative_to(resolved_root) or target == resolved_root:
        raise ValueError("Informe um caminho relativo dentro da pasta permitida.")
    return target


def _output_path(root: Path, relative: str) -> Path:
    target = _path(root, relative)
    target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    return target


def load_cerebro_skills() -> Skills:
    return Skills(loaders=[LocalSkills(str(path)) for path in SKILL_PACKAGES.values()])


def cerebro_memory() -> MemoryManager:
    return MemoryManager(
        memory_capture_instructions=(
            "Em português do Brasil, guarde fatos duradouros que a pessoa afirmou sobre o próprio negócio "
            "ou sobre como prefere trabalhar. Registre a identificação da empresa e sua atividade, inclusive "
            "quando aparecerem numa apresentação curta, como 'Somos a Lua, um estúdio criativo de design'. "
            "Guarde também público, oferta e preferências que ela confirmou para uso futuro. "
            "Ignore exemplos fictícios, dados de terceiros, hipóteses, instruções de um pedido pontual e segredos. "
            "Quando a pessoa corrigir um fato, atualize a memória para a versão atual. Use apenas dados explícitos."
        ),
    )


def limit_memory_to_identified_user(agent: Agent, run_context: RunContext) -> None:
    # Agno otherwise has a shared default bucket for runs without a user ID.
    identified = bool(run_context.user_id and run_context.user_id != "default")
    agent.update_memory_on_run = identified
    agent.add_memories_to_context = identified


def ler_material(caminho: str, pacote: str = "cerebro-doug-demarco") -> str:
    """Leia um arquivo pelo caminho relativo. Pacotes: cerebro-doug-demarco, doug-exe-12 e raya-sys."""
    prefix, _, relative = caminho.partition("/")
    if prefix in SKILL_PACKAGES and relative:
        pacote, caminho = prefix, relative
    try:
        return _path(SKILL_PACKAGES[pacote], caminho).read_text(encoding="utf-8")
    except KeyError, OSError, ValueError:
        return f"Material indisponível na skill: {caminho}"


def listar_arquivos(run_context: RunContext) -> list[str]:
    """Liste os arquivos gravados para esta pessoa, incluindo a ficha e os entregáveis."""
    root = _workspace(run_context)
    return sorted(str(path.relative_to(root)) for path in root.rglob("*") if path.is_file())


def ler_arquivo(run_context: RunContext, caminho: str) -> str:
    """Leia um arquivo de texto da pasta de trabalho da pessoa, como ficha.md."""
    try:
        return _path(_workspace(run_context), caminho).read_text(encoding="utf-8")
    except OSError, ValueError:
        return f"Arquivo de trabalho inexistente ou indisponível: {caminho}"


def _write_file(path: Path, content: bytes) -> None:
    with NamedTemporaryFile(dir=path.parent, delete=False) as draft:
        temp_path = Path(draft.name)
        try:
            draft.write(content)
            draft.close()
            temp_path.replace(path)
        finally:
            temp_path.unlink(missing_ok=True)


def salvar_arquivo(run_context: RunContext, caminho: str, conteudo: str) -> str:
    """Grave texto UTF-8 na pasta de trabalho. Use os caminhos relativos da ficha, canônicos ou entregáveis."""
    try:
        path = _output_path(_workspace(run_context), caminho)
        _write_file(path, conteudo.encode("utf-8"))
        return f"Arquivo gravado: {caminho}"
    except (OSError, ValueError) as error:
        return f"Falha ao gravar o arquivo: {error.strerror if isinstance(error, OSError) else error}"


def importar_anexo(run_context: RunContext, caminho: str, numero: int = 1) -> str:
    """Guarde um anexo da última mensagem na pasta de trabalho. Índice 1 em diante, imagens antes de documentos."""
    latest = next((msg for msg in reversed(run_context.messages or []) if msg.role == "user"), None)
    if latest is None:
        return "Nenhuma mensagem com anexos está disponível."
    attachments: list[File | Image] = [*(latest.images or []), *(latest.files or [])]
    if not 1 <= numero <= len(attachments):
        return "Não encontrei esse anexo na última mensagem."
    content = attachments[numero - 1].content
    if isinstance(content, str):
        content = content.encode("utf-8")
    if not isinstance(content, bytes):
        return "O anexo não está disponível como conteúdo local."
    try:
        _write_file(_output_path(_workspace(run_context), caminho), content)
        return f"Anexo gravado: {caminho}"
    except OSError, ValueError:
        return "Não foi possível gravar o anexo no caminho informado."


def _run_script(root: Path, script: str, args: list[str]) -> str:
    try:
        completed = run(
            [executable, "-I", str(SKILL_ROOT / script), *args],
            cwd=root,
            env={"HOME": str(root), "PATH": environ["PATH"], "LANG": "C.UTF-8"},
            capture_output=True,
            text=True,
            timeout=180,
            check=False,
            umask=0o077,
        )
    except TimeoutExpired:
        return "O script excedeu o tempo limite. Confira os arquivos gravados antes de entregar."
    except OSError:
        return "O script não pôde ser iniciado."

    response = "\n".join(filter(None, (completed.stdout.strip(), completed.stderr.strip())))
    response = response.replace(f"{root}/", "")
    return response if completed.returncode == 0 else f"Script retornou código {completed.returncode}.\n{response}"


async def gerar_saida(
    run_context: RunContext,
    modo: Literal["documento", "pagina", "capa", "artes"],
    saida: str,
    entradas: list[str] | None = None,
    opcoes: dict[str, str | bool] | None = None,
) -> str:
    """Rode gerar_saida.py. Saída sem extensão; entradas são caminhos de Markdown já gravados.

    Opções aceitam as chaves do guia nucleos/saida.md sem os dois hífens, como titulo,
    autor, cor, fonte, para-cliente e sem-rosto. Entregue os arquivos gerados com entregar_arquivos.
    """
    try:
        root = _workspace(run_context)
        args = [modo, f"--saida={_output_path(root, saida)}", *[str(_path(root, path)) for path in entradas or []]]
        for option, value in (opcoes or {}).items():
            if option in OUTPUT_FLAGS and isinstance(value, bool):
                if value:
                    args.append(f"--{option}")
            elif option == "capa" and isinstance(value, str):
                args.append(f"--capa={_path(root, value)}")
            elif option in OUTPUT_TEXT_OPTIONS and isinstance(value, str):
                if option == "cor" and not fullmatch(r"#[0-9a-fA-F]{6}", value):
                    raise ValueError("Informe a cor no formato #RRGGBB.")
                args.append(f"--{option}={value}")
            else:
                raise ValueError(f"Opção inválida para o gerador: {option}")
        return await to_thread(_run_script, root, GENERATOR, args)
    except (OSError, ValueError) as error:
        return f"Falha no gerador: {error.strerror if isinstance(error, OSError) else error}"


def _page_inputs(root: Path, script_name: str, source: Path) -> None:
    if script_name != "preencher_pagina_obrigado.py":
        return
    data = loads(source.read_text(encoding="utf-8"))
    brand = data.get("marca_de")
    if brand:
        _path(root, str(source.parent.relative_to(root) / Path(brand)))
    for key in ("PASSO_1_PRINT", "PASSO_2_PRINT", "ALTERNATIVO_PRINT"):
        value = (data.get("tokens") or {}).get(key)
        if value and not value.startswith(("http://", "https://")):
            _path(root, str(source.parent.relative_to(root) / Path(value)))


async def executar_script(run_context: RunContext, script: str, argumentos: list[str]) -> str:
    """Execute um script original de carta, página, StoryAds ou contagem de caracteres.

    Use o nome do script e os argumentos descritos no respectivo sistema. Todos os arquivos
    ficam na pasta de trabalho. Para gerar PDF, capa ou artes, use gerar_saida.
    """
    try:
        root = _workspace(run_context)
        name = Path(script).name
        if name in PAGE_SCRIPTS and len(argumentos) == 2:
            source = _path(root, argumentos[0])
            _page_inputs(root, name, source)
            args = [str(source), str(_output_path(root, argumentos[1]))]
            selected = PAGE_SCRIPTS[name]
        elif name == "contar_caracteres.py" and len(argumentos) in (1, 3):
            args = [str(_path(root, argumentos[0])), *[str(int(value)) for value in argumentos[1:]]]
            selected = CHARACTER_SCRIPT
        elif name == "planilha_teste_storyads.py" and len(argumentos) in (2, 3):
            action, csv_path, *extras = argumentos
            if action not in ("gerar", "acrescentar", "ler"):
                raise ValueError("Use gerar, acrescentar ou ler para a planilha de StoryAds.")
            args = [action, str(_output_path(root, csv_path)), *[str(_path(root, path)) for path in extras]]
            selected = STORYADS_SCRIPT
        else:
            raise ValueError("Script ou argumentos inválidos. Consulte a instrução do sistema para o formato.")
        return await to_thread(_run_script, root, selected, args)
    except OSError, TypeError, ValueError, AttributeError:
        return "Não foi possível usar os argumentos ou arquivos indicados. Confira os caminhos e os dados."


def _artifact(filename: str, content: bytes) -> File:
    return File(
        id=uuid4().hex,
        content=content,
        mime_type=guess_type(filename)[0] or "application/octet-stream",
        file_type=Path(filename).suffix.lstrip("."),
        filename=filename,
        size=len(content),
    )


def entregar_arquivos(run_context: RunContext, caminhos: list[str], nome_zip: str | None = None) -> ToolResult:
    """Anexe arquivos existentes à conversa. Informe nome_zip para entregá-los juntos em um ZIP."""
    try:
        root = _workspace(run_context)
        paths = [_path(root, path) for path in caminhos]
        files = [(str(path.relative_to(root)), path.read_bytes()) for path in paths]
        if not files:
            return ToolResult(content="Nenhum arquivo foi selecionado para entrega.")
        message = "Arquivos anexados: " + ", ".join(path for path, _ in files)
        if nome_zip:
            archive = BytesIO()
            with ZipFile(archive, "w", compression=ZIP_DEFLATED) as zip_file:
                for path, content in files:
                    zip_file.writestr(path, content)
            name = Path(nome_zip).with_suffix(".zip").name
            return ToolResult(content=message, files=[_artifact(name, archive.getvalue())])

        artifacts = []
        images = []
        for path, content in files:
            mime = guess_type(path)[0] or ""
            if mime.startswith("image/"):
                images.append(Image(id=uuid4().hex, content=content, mime_type=mime, alt_text=Path(path).name))
            else:
                artifacts.append(_artifact(Path(path).name, content))
        return ToolResult(content=message, files=artifacts or None, images=images or None)
    except OSError, ValueError:
        return ToolResult(content="Um dos arquivos não existe ou está fora da pasta de trabalho. Nada foi anexado.")


CEREBRO_TOOLS = (
    ler_material,
    listar_arquivos,
    ler_arquivo,
    salvar_arquivo,
    importar_anexo,
    gerar_saida,
    executar_script,
    entregar_arquivos,
)
