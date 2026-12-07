"""Conta os caracteres de uma legenda e confere o intervalo pedido.

Uso:
    python3 [pasta da skill]/sistemas/instalador-de-crencas/scripts/contar_caracteres.py entregaveis/instalador-de-crencas/rascunho-legenda.txt
    python3 [pasta da skill]/sistemas/instalador-de-crencas/scripts/contar_caracteres.py entregaveis/instalador-de-crencas/rascunho-legenda.txt 2000 2200

Sem os dois números, o intervalo é o da legenda de bastidor: 2000 a 2200.

Conta todos os caracteres, com espaços e quebras de linha, do jeito que o Instagram conta.
"""
import sys
from pathlib import Path


def main():
    if len(sys.argv) not in (2, 4):
        print(__doc__)
        sys.exit(1)
    texto = Path(sys.argv[1]).read_text(encoding="utf-8").strip()
    minimo, maximo = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) == 4 else (2000, 2200)
    n = len(texto)
    if n < minimo:
        print(f"{n} caracteres. Faltam {minimo - n} pra chegar em {minimo}.")
    elif n > maximo:
        print(f"{n} caracteres. Sobram {n - maximo} acima de {maximo}.")
    else:
        print(f"{n} caracteres. Dentro do intervalo de {minimo} a {maximo}.")


if __name__ == "__main__":
    main()
