"""Aplica cobertura e responsável por área às notas Markdown do vault."""
from pathlib import Path
import re
import sys

VAULT = Path(__file__).resolve().parents[1]
EXCLUDED = {".codex", ".obsidian", "99 - Anexos"}
PLACEHOLDER = re.compile(r"\b(?:TODO|TBD|lorem ipsum)\b|\[TODO\]|\bINSERT[_ -]?(?:TEXT|CONTENT|HERE)\b", re.I)


def parse_frontmatter(text):
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)", text)
    return match, match.group(1) if match else "", text[match.end():] if match else text


def value(meta, key):
    match = re.search(rf"^{re.escape(key)}:\s*(.*?)\s*$", meta, re.M)
    return match.group(1).strip('"\'') if match else ""


def classify(meta, body, path):
    current = value(meta, "cobertura_conteudo")
    if current in {"completa", "parcial", "a_revisar", "nao_aplicavel"}:
        return current, ""
    if value(meta, "status_origem") == "rascunho" or value(meta, "estado_importacao") == "parcial":
        return "parcial", "Origem marcada como rascunho ou importação incompleta."
    if PLACEHOLDER.search(body):
        return "a_revisar", "Marcador de preenchimento detectado; confirmar o trecho e a finalidade da nota."
    if value(meta, "tipo") in {"mapa", "mapa-mental", "índice", "indice"}:
        return "completa", ""
    return "a_revisar", "Cobertura requer avaliação pelo tipo e objetivo da nota; tamanho isolado não decide."


def add_property(meta, key, val):
    if re.search(rf"^{re.escape(key)}:", meta, re.M):
        return meta
    return (meta.rstrip() + "\n" if meta.strip() else "") + f"{key}: {val}\n"


def write_note(path):
    text = path.read_text(encoding="utf-8")
    match, meta, body = parse_frontmatter(text)
    area = path.relative_to(VAULT).parts[0]
    code = area[:2] if area[:2].isdigit() else "00" if area.startswith("00 -") else "90" if area.startswith("90 -") else "99"
    coverage, reason = classify(meta, body, path)
    updated = meta
    updated = add_property(updated, "cobertura_conteudo", coverage)
    updated = add_property(updated, "responsavel", f"gds_area_{code}")
    if coverage in {"parcial", "a_revisar"}:
        updated = add_property(updated, "revisao_tecnica", "pendente")
        updated = add_property(updated, "estado_pendencia", "em_revisao" if coverage == "a_revisar" else "aberta")
        pending = value(updated, "pendencias")
        if not pending or pending.casefold() in {"null", "[]", "sem pendências identificadas"}:
            reason = reason or ("Descrever a lacuna específica de cobertura após a revisão." if coverage == "parcial" else "Definir tipo, objetivo e fonte antes de classificar a cobertura.")
            updated = add_property(updated, "pendencias", f'"{reason}"')
    elif coverage == "completa":
        pending = value(updated, "pendencias")
        state = value(updated, "estado_pendencia")
        needs_review = value(updated, "revisao_tecnica") == "pendente"
        if not state:
            state = "em_revisao" if needs_review or (pending and pending.casefold() not in {"null", "[]"}) else "sem_pendencias_identificadas"
            updated = add_property(updated, "estado_pendencia", state)
        if state == "sem_pendencias_identificadas" and not pending:
            updated = add_property(updated, "pendencias", "[]")
    if match:
        result = "---\n" + updated.rstrip() + "\n---\n" + body
    else:
        result = "---\n" + updated.rstrip() + "\n---\n\n" + body
    if result != text:
        path.write_text(result, encoding="utf-8")
    return coverage, reason


files = [
    path for path in VAULT.rglob("*.md")
    if not any(part in EXCLUDED or part.startswith(".") for part in path.relative_to(VAULT).parts)
]
counts = {"completa": 0, "parcial": 0, "a_revisar": 0, "nao_aplicavel": 0}
partials = []
for path in files:
    coverage, reason = write_note(path)
    counts[coverage] += 1
    if coverage == "parcial":
        partials.append((path.relative_to(VAULT).as_posix(), reason))
print(f"Notas processadas: {len(files)}")
print(f"Cobertura: {counts}")
print(f"Parciais: {len(partials)}")
for path, reason in partials:
    print(f"- {path} — {reason}")
