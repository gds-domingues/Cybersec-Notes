"""Audita wikilinks, embeds e links Markdown usando resolução do Obsidian."""
from pathlib import Path
from urllib.parse import unquote
import json, re, os

VAULT = Path(__file__).resolve().parents[1]
EXCLUDED = {".obsidian", ".codex"}
WIKI = re.compile(r"!?\[\[([^\]]+)\]\]")
MDLINK = re.compile(r"!?\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")
SHELL_TEST = re.compile(r'''^\s*(?:!\s*)?(?::space:|(?:[\"']?\$\{?[A-Za-z_][\w]*(?:[^}]*)\}?['\"]?\s*(?:==|!=|-eq|-ne))|(?:-(?:f|d|e|z|n)\b))''', re.I)
EXTENSIONS = {".md", ".base", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".pdf", ".zip", ".docx", ".pptx", ".xlsx", ".csv", ".txt", ".json", ".yaml", ".yml", ".drawio", ".excalidraw"}

def mask_code(text):
    out=[]; fence=None; tick=chr(96)
    fence_re=re.compile(r"^\s*("+re.escape(tick)+r"{3,}|~{3,})")
    for line in text.splitlines():
        m=fence_re.match(line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence): fence=None
            out.append("")
        elif m:
            fence=m.group(1); out.append("")
        else:
            inline=re.compile(r"("+re.escape(tick)+r"+).*?\1")
            out.append(inline.sub("", line))
    return "\n".join(out)

def resolve(src, raw):
    target=unquote(raw.strip().strip("<>")).replace("\\", "/")
    if not target or target.startswith("#"): return [src]
    if target.lower().startswith(("http://","https://","mailto:","obsidian://","notion://","data:","ftp://")): return [src]
    target=target.split("#",1)[0].split("?",1)[0]
    if not target: return [src]
    p=Path(target); attempts=[]
    if p.is_absolute(): attempts.append(VAULT / str(p).lstrip("/\\"))
    else: attempts.extend([src.parent / p, VAULT / p])
    expanded=[]
    for item in attempts:
        expanded.append(item)
        if item.is_dir(): continue
        if item.suffix.casefold() not in {".md", ".base"}:
            expanded.append(item.with_name(item.name+".md"))
    existing=[]
    for item in expanded:
        try:
            absolute = Path(os.path.abspath(item))
            probe = str(absolute)
            # Long Notion export paths can exceed the legacy Windows path limit.
            if os.name == "nt" and not probe.startswith("\\\\?\\"):
                probe = "\\\\?\\" + probe
            if (os.path.isfile(probe) or os.path.isdir(probe)) and absolute.is_relative_to(VAULT.resolve()):
                existing.append(absolute)
        except OSError: pass
    if existing: return list(dict.fromkeys(existing))
    if "/" not in target:
        stem=p.name.casefold()
        return [f.resolve() for f in by_stem.get(stem, [])]
    return []

all_files=[p for p in VAULT.rglob("*") if p.is_file() and not any(part in EXCLUDED or part.startswith(".") for part in p.relative_to(VAULT).parts)]
files=[p for p in all_files if p.suffix.casefold()==".md" and not p.is_relative_to(VAULT/"99 - Anexos"/"GDS Defence") and not p.is_relative_to(VAULT/"99 - Anexos"/"Extraídos")]
by_stem={}
for p in all_files: by_stem.setdefault(p.stem.casefold(),[]).append(p)
broken=[];missing_assets=[];external_attachments=[];ambiguous=[];checked=0;embeds=0
for src in files:
    try: body=mask_code(src.read_text(encoding="utf-8",errors="replace"))
    except OSError: continue
    links=[(m.group(1), bool(m.group(0).startswith("!"))) for m in WIKI.finditer(body)]
    links += [((m.group(1) or m.group(2) or ""), bool(m.group(0).startswith("!"))) for m in MDLINK.finditer(body)]
    for raw,is_embed in links:
        target=raw.split("|",1)[0].strip()
        # Bash [[ ... ]] conditionals are lexically identical to Obsidian wikilinks.
        if not is_embed and SHELL_TEST.match(target): continue
        checked+=1; embeds+=int(is_embed)
        found=resolve(src,target)
        if not found:
            item=(src.relative_to(VAULT).as_posix(),target)
            lower=target.lower().replace("\\\\","/")
            if "../attachments/" in lower or lower.startswith("attachments/"): external_attachments.append(item)
            elif Path(target.split("#",1)[0]).suffix.casefold() not in {"", ".md", ".base"}: missing_assets.append(item)
            else: broken.append(item)
        elif len(found)>1: ambiguous.append((src.relative_to(VAULT).as_posix(),target,[x.relative_to(VAULT).as_posix() for x in found]))

report=VAULT/"90 - Manutenção"/"Auditoria de links Obsidian.md"
tick=chr(96)
lines=["---","tipo: relatório","cobertura_conteudo: a_revisar","responsavel: gds_area_90","revisao_tecnica: pendente","estado_pendencia: em_revisao","pendencias: Validar candidatos com parser e contexto de origem antes de corrigir links.","tags:","  - tipo/relatorio","  - area/manutencao","  - tema/links-obsidian","---","# Auditoria de links Obsidian","","Verificação de wikilinks, embeds e links Markdown, com trechos de código removidos. Resolve notas, pastas, arquivos .base e anexos locais. Links externos e âncoras são tratados separadamente. Destinos não resolvidos são candidatos para revisão manual, não erros confirmados.","",f"- Arquivos Markdown analisados: {len(files)}",f"- Links e embeds verificados: {checked}",f"- Embeds: {embeds}",f"- Candidatos a link interno sem destino (não confirmados): {len(broken)}",f"- Anexos não resolvidos localmente: {len(missing_assets)}",f"- Referências à pasta attachments externa: {len(external_attachments)}",f"- Nomes ambíguos: {len(ambiguous)}",""]
lines += ["## Candidatos a link interno sem destino — revisar manualmente"] + ([f"- {src} → {target}" for src,target in broken[:150]] or ["- Nenhum."])
lines += ["","## Anexos não resolvidos localmente"] + ([f"- {src} → {target}" for src,target in missing_assets[:100]] or ["- Nenhum."])
lines += ["","## Referências à antiga pasta attachments"] + ([f"- {src} → {target}" for src,target in external_attachments[:100]] or ["- Nenhum."])
lines += ["","## Alvos ambíguos"] + ([f"- {src} → {target}; opções: "+", ".join(x for x in opts) for src,target,opts in ambiguous] or ["- Nenhum."])
report.write_text("\n".join(lines)+"\n",encoding="utf-8")
print(json.dumps({"markdown_files":len(files),"links_checked":checked,"embeds":embeds,"missing_notes":len(broken),"missing_assets":len(missing_assets),"external_attachment_refs":len(external_attachments),"ambiguous":len(ambiguous),"report":str(report)},ensure_ascii=False))
