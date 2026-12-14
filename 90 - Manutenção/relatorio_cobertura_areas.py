"""Gera inventário de cobertura e estados das pendências por área."""
from pathlib import Path
from collections import defaultdict, Counter
import re

VAULT=Path(__file__).resolve().parents[1]
EXCLUDED={".obsidian",".codex","GDS Defence","Extraídos"}
def field(meta,key):
    m=re.search(r"^"+re.escape(key)+r":\s*(.*?)\s*$",meta,re.M|re.I)
    return m.group(1).strip().strip("\"'") if m else ""
files=[]
for p in VAULT.rglob("*.md"):
    parts=p.relative_to(VAULT).parts
    if any(x.startswith(".") or x in EXCLUDED for x in parts): continue
    if parts and parts[0]=="99 - Anexos": continue
    files.append(p)
stats=defaultdict(Counter); missing=[]; generic=[]
for p in files:
    text=p.read_text(encoding="utf-8",errors="replace")
    m=re.match(r"^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)",text)
    meta=m.group(1) if m else ""
    area=p.relative_to(VAULT).parts[0] if len(p.relative_to(VAULT).parts)>1 else "(raiz)"
    cov=field(meta,"cobertura_conteudo") or "(sem cobertura)"
    state=field(meta,"estado_pendencia") or "(sem estado)"
    owner=field(meta,"responsavel")
    stats[area]["notas"]+=1; stats[area][cov]+=1; stats[area][state]+=1
    if cov=="parcial" and not field(meta,"pendencias"): missing.append(p.relative_to(VAULT).as_posix())
    if field(meta,"responsavel")=="" : stats[area]["sem responsável"]+=1
    pend=field(meta,"pendencias").casefold()
    if any(x in pend for x in ["nota curta","placeholder","45 palavras","conteúdo contém placeholder"]): generic.append(p.relative_to(VAULT).as_posix())
lines=["---","tipo: relatório","cobertura_conteudo: completa","responsavel: gds_orquestrador","estado_pendencia: sem_pendencias_identificadas","pendencias: []","tags:","  - tipo/relatorio","  - area/manutencao","  - tema/cobertura","---","# Cobertura por área","","Contagens por frontmatter das notas Markdown curadas. Dumps brutos e extrações em 99 - Anexos foram excluídos. Mapas, índices e agentes permanecem no denominador; instruções classificadas como não aplicáveis aparecem em coluna própria.","","[[HOME]] · [[Relatório de cobertura do vault]] · [[Triagem de cobertura - áreas 11, 14 e 16]]","","| Área | Notas | Completa | Parcial | A revisar | Não aplicável | Estado ausente | Sem responsável |","|---|---:|---:|---:|---:|---:|---:|---:|"]
for area,c in sorted(stats.items()):
    lines.append("| "+area+" | "+str(c["notas"])+" | "+str(c["completa"])+" | "+str(c["parcial"])+" | "+str(c["a_revisar"])+" | "+str(c["nao_aplicavel"])+" | "+str(c["(sem estado)"])+" | "+str(c["sem responsável"])+" |")
lines+=["","## Pendências de metadados","",f"- Notas parciais sem campo pendencias: {len(missing)}",f"- Notas com justificativas automáticas antigas: {len(generic)}",""]
lines += ["## Parciais sem pendência registrada"] + (["- "+x for x in missing[:100]] or ["- Nenhuma."])
lines += ["","## Justificativas automáticas antigas"] + (["- "+x for x in generic[:100]] or ["- Nenhuma."])
out=VAULT/"90 - Manutenção"/"Cobertura por área.md"
out.write_text("\n".join(lines)+"\n",encoding="utf-8")
print("Relatório gravado:",out)
print("Áreas:",len(stats),"notas:",len(files),"parciais sem pendência:",len(missing),"justificativas antigas:",len(generic))
