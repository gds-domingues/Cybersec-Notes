"""Cria propostas privadas de laboratório a partir dos sete campos do catálogo."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import re
import sys

# Compartilha a validação editorial sem gravar cache de Python no vault.
sys.dont_write_bytecode = True
from catalogo_pratica import CAMPOS, LISTAS, VAULT, validar_texto


def objeto(pares):
    dados = dict(pares)
    if len(dados) != len(pares):
        raise ValueError("Há uma chave JSON repetida. Revise o arquivo de entrada.")
    return dados


def ler(arquivo):
    dados = json.loads(arquivo.read_text("utf-8-sig"), object_pairs_hook=objeto)
    if not isinstance(dados, list):
        raise ValueError(f"{arquivo.name} deve conter uma lista de propostas.")
    registros = {}
    for linha, item in enumerate(dados, 1):
        if not isinstance(item, dict) or set(item) != {"area", "id", *CAMPOS}:
            raise ValueError(f"Campos inesperados em {arquivo.name}, item {linha}.")
        area, codigo = item["area"], item["id"]
        if (not isinstance(area, str) or not re.fullmatch(r"0[1-9]|1[0-9]|2[0-8]", area)
                or not isinstance(codigo, str) or not re.fullmatch(rf"gds-{area}-[a-f0-9]{{10}}", codigo)):
            raise ValueError(f"ID ou área inválida em {arquivo.name}, item {linha}.")
        if codigo in registros:
            raise ValueError(f"ID repetido em {arquivo.name}, item {linha}.")
        for campo in CAMPOS:
            if campo in LISTAS:
                if not isinstance(item[campo], list) or not item[campo]:
                    raise ValueError(f"Lista vazia ou inválida em {codigo}, campo {campo}.")
                item[campo] = [validar_texto(texto, campo) for texto in item[campo]]
            else:
                item[campo] = validar_texto(item[campo], campo)
        registros[codigo] = item
    return registros


def decisao():
    return {
        "question": None, "context": None,
        "options": [{"label": None, "points": pontos, "feedback": None} for pontos in (0, 1, 2)]
    }


def proposta(item, nova):
    # Um invólucro editorial separa o rascunho do esquema de execução do site.
    return {
        "estado": "rascunho_para_revisao_humana",
        "id_pratica": item["id"],
        "area_origem": item["area"],
        "presente_no_catalogo": not nova,
        "objetivos": item["competencias"],
        "pre_requisitos": item["requisitos"],
        "entrega": item["entrega"],
        "rubrica_de_estudo": item["criterios"],
        "orientacoes": [
            "Crie um cenário defensivo fictício e defina o que o participante precisa decidir.",
            "Registre a hora, a fonte e o texto de cada evidência inventada para o cenário.",
            "Associe cada decisão a uma habilidade e a um dos critérios de estudo. Ajuste os três campos de skills.",
            "Na primeira decisão, peça uma observação. Na segunda, peça uma interpretação. Na terceira, peça uma ação justificada.",
            "Escreva uma alternativa incorreta, uma parcial e uma completa. Varie a ordem e explique a pontuação em feedback.",
            "O desfecho twist substitui só a terceira decisão. Explique qual fato mudou e revise as alternativas.",
            "Escreva uma síntese em takeaway e escolha uma prática para revisar cada habilidade."
        ],
        "revisao": {
            "responsavel": None,
            "fonte_permissao_e_privacidade_conferidas": False,
            "cenario_ficticio_e_evidencias_coerentes": False,
            "tres_decisoes_e_variante_revisadas": False,
            "criterios_competencias_e_pontos_validados": False,
            "vinculos_com_praticas_e_arte_conferidos": False,
            "previa_e_relatorio_conferidos": False,
        },
        "praticas_para_revisar_por_decisao": [None, None, None],
        "laboratorio": {
            "id": None, "title": item["titulo"], "area": None, "level": None, "minutes": None,
            "summary": None, "brief": None,
            "skills": (item["competencias"] + [None] * 3)[:3],
            "evidence": [{"time": None, "source": None, "text": None}],
            "steps": [decisao() for _ in range(3)], "twist": decisao(), "takeaway": None,
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Gera rascunhos locais para revisão humana.")
    parser.add_argument("--revisao", type=Path, required=True, help="JSON de catalogo_pratica.py")
    parser.add_argument("--catalogo", type=Path, required=True, help="Arquivo app/catalogo.json do portal")
    parser.add_argument("--id", help="Seleciona uma única prática, inclusive se ela já existir no catálogo")
    args = parser.parse_args()
    try:
        revisao = ler(args.revisao)
        portal = ler(args.catalogo)
        novos = revisao.keys() - portal.keys()
        alterados = [k for k in revisao.keys() & portal.keys() if revisao[k] != portal[k]]
        if args.id is not None and args.id not in revisao:
            raise ValueError("O ID escolhido não consta na revisão local.")
        print(f"Novas práticas: {len(novos)}. Alteradas: {len(alterados)}. "
              f"Ausentes da revisão: {len(portal.keys() - revisao.keys())}.")
        selecao = [args.id] if args.id is not None else sorted(novos)
        if not selecao:
            print("Nenhum rascunho gerado. Para adaptar uma prática existente, selecione --id.")
            return
        if not os.getenv("LOCALAPPDATA"):
            raise ValueError("A pasta LOCALAPPDATA precisa estar disponível.")
        pasta = (Path(os.environ["LOCALAPPDATA"]) / "GDS-Revisao").resolve()
        projeto = args.catalogo.resolve().parent
        if projeto.name.lower() == "app":
            projeto = projeto.parent
        if (pasta.is_relative_to(VAULT) or pasta.is_relative_to(projeto)
                or any((p / "app/catalogo.json").exists() for p in (pasta, *pasta.parents))):
            raise ValueError("A pasta GDS-Revisao deve ficar fora do vault e do projeto.")
        lote = pasta / f"desafios-{datetime.now():%Y%m%d-%H%M%S-%f}"
        lote.mkdir(parents=True, exist_ok=False)
        for codigo in selecao:
            with (lote / f"{codigo}.json").open("x", encoding="utf-8") as saida:
                json.dump(proposta(revisao[codigo], codigo in novos), saida, ensure_ascii=False, indent=2)
                saida.write("\n")
        print(f"Rascunhos para revisão local: {len(selecao)} em {lote}")
    except (ValueError, OSError) as erro:
        parser.error(str(erro))


if __name__ == "__main__":
    main()
