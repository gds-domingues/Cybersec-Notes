"""Campos das Bases de prática e exportação local para revisão editorial."""

import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import re
import sys

if "LOCALAPPDATA" in os.environ:
    sys.path.insert(0, str(Path(os.environ["LOCALAPPDATA"]) / "GDS-Obsidian-MCP/python"))
import yaml

VAULT = Path(__file__).resolve().parents[1]
TIPO = 'tipo == "trabalho-academico"'
ROTULOS = {
    "id_pratica": "ID da prática",
    "titulo_pratica": "Proposta de prática",
    "competencias": "Competências",
    "pre_requisitos": "Pré-requisitos",
    "entrega_esperada": "Entrega esperada",
    "criterios_avaliacao": "Critérios de avaliação",
    "origem_pratica": "Contexto da proposta",
    "rascunho_pratica": "Rascunho",
    "areas_relacionadas": "Áreas relacionadas",
    "competencias_importadas": "Marcadores de origem",
    "arquivo_origem": "Fonte / pacote",
    "fonte_anexo": "Fonte / enunciado",
}
# Lista fechada. A área vem da pasta. Nunca transportar o frontmatter inteiro.
CAMPOS = {
    "titulo": "titulo_pratica",
    "competencias": "competencias",
    "requisitos": "pre_requisitos",
    "entrega": "entrega_esperada",
    "criterios": "criterios_avaliacao",
}
LISTAS = {"competencias", "requisitos", "criterios"}


class LeitorUnico(yaml.SafeLoader):
    """Recusa chaves repetidas antes de regravar uma Base ou extrair uma prática."""

    def construct_mapping(self, node, deep=False):
        chaves = set()
        for chave, _ in node.value:
            nome = self.construct_object(chave)
            if not isinstance(nome, str) or nome in chaves:
                raise ValueError(f"Chave inválida ou duplicada na linha {chave.start_mark.line + 1}")
            chaves.add(nome)
        return super().construct_mapping(node, deep=deep)


def ler_yaml(texto):
    return yaml.load(texto, Loader=LeitorUnico)


def integrar_pratica(base):
    """Preserva o escopo local e as outras vistas, mesmo após novo processamento."""
    vistas = base["views"]
    por_nome = {vista["name"]: vista for vista in vistas}
    if len(por_nome) != len(vistas):
        raise ValueError("A Base possui nomes de visualização repetidos.")
    propriedades = base.setdefault("properties", {})
    for campo, rotulo in ROTULOS.items():
        propriedades.setdefault(campo, {"displayName": rotulo})

    def incluir(nome, filtro, ordem, atualizar=False):
        vista = por_nome.get(nome)
        if vista is None:
            vista = {"type": "table", "name": nome}
            vistas.append(vista)
        elif not atualizar:
            return
        vista.update(filters=filtro, order=ordem)

    # Preserva as três filas de manutenção também nas Bases criadas do zero.
    comum = por_nome.get("Notas por tipo", {}).get("order", ["file.name", "responsavel"])
    incluir("Recuperar material", 'estado_importacao == "parcial"', comum)
    incluir("Validar conteúdo técnico", 'revisao_tecnica == "pendente"', comum)
    incluir("Decidir classificação", 'cobertura_conteudo == "a_revisar"', comum)

    fontes = ["arquivo_origem", "fonte_anexo"]
    trabalho = ["file.name", "titulo_pratica"]
    dados = ["competencias", "pre_requisitos", "entrega_esperada", "criterios_avaliacao"]
    pendente = ["rascunho_pratica == true", 'estado_documento == "rascunho"',
                'status_documento == "rascunho"', 'file.hasTag("estado/rascunho")']
    pendente += [f"{campo}.isEmpty()" for campo in
                 ("id_pratica", "titulo_pratica", "competencias", "origem_pratica")]
    requisitos = ["pre_requisitos.isEmpty()"]
    avaliacao = ["entrega_esperada.isEmpty()", "criterios_avaliacao.isEmpty()"]
    incluir("O que posso praticar?",
            {"and": [TIPO, {"not": [{"or": pendente + requisitos + avaliacao}]}]},
            trabalho + dados + ["areas_relacionadas", "origem_pratica", "id_pratica"]
            + fontes + ["cobertura_conteudo", "responsavel"], True)
    incluir("Práticas a completar", {"and": [TIPO, {"or": pendente}]},
            trabalho + ["id_pratica", "competencias", "origem_pratica", "rascunho_pratica",
                        "competencias_importadas", "responsavel"] + fontes, True)
    incluir("Pré-requisitos a detalhar", {"and": [TIPO, *requisitos]},
            trabalho + ["pre_requisitos", "competencias", "responsavel"] + fontes, True)
    incluir("Entrega e avaliação a validar", {"and": [TIPO, {"or": avaliacao}]},
            trabalho + ["entrega_esperada", "criterios_avaliacao", "origem_pratica",
                        "revisao_tecnica", "responsavel"] + fontes, True)
    return base


def base_atualizada(caminho, padrao):
    """A Base existente conserva filtros locais, colunas manuais e vistas especiais."""
    base = ler_yaml(caminho.read_text("utf-8-sig")) if caminho.exists() else padrao
    return integrar_pratica(base)


def cabecalho(caminho):
    with caminho.open(encoding="utf-8-sig") as entrada:
        if entrada.readline().strip() != "---":
            return {}
        linhas = []
        for linha in entrada:
            if linha.rstrip() == "---":
                break
            linhas.append(linha)
        else:
            raise ValueError(f"Frontmatter sem fechamento em {caminho.name}")
    texto = "".join(linhas)
    if "trabalho-academico" not in texto:
        return {}
    try:
        dados = ler_yaml(texto)
    except (ValueError, yaml.YAMLError) as erro:
        raise ValueError(f"Revise o YAML de {caminho.name}") from erro
    return dados if isinstance(dados, dict) else {}


def notas(raiz):
    # Ignora anexos, pastas ocultas, links simbólicos e junções.
    for pasta, dirs, arquivos in os.walk(raiz):
        pasta = Path(pasta)
        dirs[:] = [d for d in dirs if not d.startswith(".")
                   and (pasta != raiz or re.match(r"^(0[1-9]|1[0-9]|2[0-8]) - ", d))
                   and (pasta / d).resolve() == pasta / d]
        for nome in arquivos:
            arq = pasta / nome
            if not nome.startswith(".") and arq.suffix.lower() == ".md" and arq.resolve() == arq:
                yield arq


def validar_texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"Texto ausente ou inválido em {campo}")
    if re.search(r"[\x00-\x1f<>@\\]|\[\[|\]\]|://|www\.|[A-Za-z]:/|(?:^|\s)/(?:home|Users|mnt)/"
                 r"|\b(?:senha|password|token|api[_-]?key)\s*[:=]", valor, re.I):
        raise ValueError(f"Revise possíveis dados privados, links ou marcação em {campo}")
    return valor.strip()


def proposta(meta, area):
    codigo = meta.get("id_pratica")
    if not isinstance(codigo, str) or not re.fullmatch(rf"gds-{area}-[a-f0-9]{{10}}", codigo):
        raise ValueError("ID ausente, inválido ou incompatível com a área")
    if not isinstance(meta.get("origem_pratica"), str) or not meta["origem_pratica"].strip():
        raise ValueError("Falta explicar a origem da proposta")
    registro = {"id": codigo, "area": area}
    for destino, campo in CAMPOS.items():
        valor = meta.get(campo)
        if destino in LISTAS:
            if not isinstance(valor, list) or not valor:
                raise ValueError(f"Lista ausente ou vazia em {campo}")
            registro[destino] = [validar_texto(item, campo) for item in valor]
        else:
            registro[destino] = validar_texto(valor, campo)
    return registro


def catalogo(raiz):
    registros = {}
    ignorados = 0
    for arq in sorted(notas(raiz), key=Path.as_posix):
        meta = cabecalho(arq)
        if meta.get("tipo") != "trabalho-academico":
            continue
        if (meta.get("rascunho_pratica", False) is not False
                or "rascunho" in (meta.get("estado_documento"), meta.get("status_documento"))
                or "estado/rascunho" in (meta.get("tags") or [])):
            ignorados += 1
            continue
        area = arq.relative_to(raiz).parts[0][:2]
        try:
            registro = proposta(meta, area)
        except ValueError as erro:
            raise ValueError(f"{arq.name} — {erro}") from erro
        if registro["id"] in registros:
            raise ValueError(f"ID duplicado em {arq.name}")
        registros[registro["id"]] = registro
    if not registros:
        raise ValueError("Não há práticas aptas para revisão.")
    return list(registros.values()), ignorados


def main():
    parser = argparse.ArgumentParser(description="Gera somente um JSON local para revisão manual.")
    parser.add_argument("--destino", required=True, type=Path, help="Pasta de revisão fora do vault e do site")
    destino = parser.parse_args().destino.expanduser().resolve()
    if (destino.is_relative_to(VAULT)
            or any(p.name.casefold() == "gds-defence" or (p / "app/catalogo.json").exists()
                   for p in (destino, *destino.parents))):
        parser.error("Escolha uma pasta de revisão fora do vault e do projeto do site.")
    try:
        registros, ignorados = catalogo(VAULT)
        destino.mkdir(parents=True, exist_ok=True)
        arquivo = destino / f"catalogo-revisao-{datetime.now():%Y%m%d-%H%M%S-%f}.json"
        with arquivo.open("x", encoding="utf-8") as saida:
            json.dump(registros, saida, ensure_ascii=False, indent=2)
            saida.write("\n")
    except (OSError, ValueError, yaml.YAMLError) as erro:
        parser.error(str(erro))
    print(f"{len(registros)} propostas para revisão em {arquivo}. Rascunhos excluídos: {ignorados}.")


if __name__ == "__main__":
    main()
