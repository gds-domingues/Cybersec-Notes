from pathlib import Path
import os, re, json, shutil, hashlib, urllib.parse, datetime

VAULT = Path(__file__).resolve().parents[1]
EXPORT = VAULT / '99 - Anexos' / 'GDS Defence'
CONTENT = EXPORT / 'Conteúdo'
ATTACHMENTS = EXPORT / 'attachments'
REPORT = VAULT / '90 - Manutenção' / 'Relatório de convergência GDS Defense.md'
BACKUP = VAULT / '.codex' / 'backups' / ('notas-antes-convergencia-gds-' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S') + '.jsonl')
PLACEHOLDER = 'Consulte a fonte para o contexto do autor. A transcrição desta ficha é parcial.'
ID_RE = re.compile(r'([0-9a-f]{32})\.md$', re.I)

def read(path):
    raw=str(path)
    if os.name == 'nt' and not raw.startswith('\\\\?\\'):
        raw='\\\\?\\'+raw
    with open(raw,encoding='utf-8-sig',errors='replace') as f: return f.read()
def iter_md(path):
    raw=str(path)
    scan=('\\\\?\\'+raw) if os.name == 'nt' and not raw.startswith('\\\\?\\') else raw
    for dp,_,files in os.walk(scan):
        for name in files:
            if name.lower().endswith('.md'):
                full=os.path.join(dp,name)
                if full.startswith('\\\\?\\'): full=full[4:]
                yield Path(full)
def clean(s):
    s = re.sub(r'(?m)^\s*#+.*$', '', s)
    s = re.sub(r'(?m)^\s*(Tags|Descrição|filters|sort):.*$', '', s)
    s = re.sub(r'(?s)<aside>.*?</aside>', '', s)
    s = re.sub(r'\[[^]]*\]\([^)]*\)', '', s)
    s = re.sub(r'https?://\S+', '', s)
    return re.sub(r'\s+', ' ', s).strip()
def file_id(path):
    m = ID_RE.search(path.name)
    return m.group(1).lower() if m else None
def fm_id(text):
    m = re.match(r'(?s)^---\s*\n(.*?)\n---\s*\n', text)
    if not m: return None, None, None
    im = re.search(r'(?m)^notion_id:\s*[\'\"]?([0-9a-f]{32})', m.group(1), re.I)
    return (im.group(1).lower() if im else None), m.group(1), m.end()
def rel(path): return path.relative_to(VAULT).as_posix()
def add_or_replace_meta(front, key, value):
    pattern = re.compile(r'(?m)^' + re.escape(key) + r':.*(?:\n(?:[ \t].*|-[ \t].*)*)?')
    # scalar values used here; tags handled separately
    if re.search(r'(?m)^' + re.escape(key) + r':', front):
        return re.sub(r'(?m)^' + re.escape(key) + r':[^\n]*', f'{key}: {value}', front, count=1)
    return front.rstrip() + f'\n{key}: {value}'
def replace_first_heading(body, title):
    h = re.search(r'(?m)^#\s+.*$', body)
    if h: return body[:h.start()] + '# ' + title + body[h.end():]
    return '# ' + title + '\n\n' + body

def link_rewrite(text, source_path, source_destinations, attachment_names, stats):
    # Scan Markdown links with balanced parentheses in their target.
    out=[]; pos=0; opener=re.compile(r'(!?)\[([^\]]*)\]\(')
    while True:
        m=opener.search(text,pos)
        if not m: out.append(text[pos:]); break
        out.append(text[pos:m.start()]); depth=1; j=m.end(); escaped=False
        while j<len(text) and depth:
            ch=text[j]
            if ch=='\\' and not escaped: escaped=True; j+=1; continue
            if not escaped:
                if ch=='(': depth+=1
                elif ch==')': depth-=1
            escaped=False; j+=1
        if depth:
            out.append(text[m.start():]); break
        raw=text[m.end():j-1].strip()
        title_part=''
        if raw.startswith('<') and '>' in raw: raw=raw[1:raw.index('>')]
        elif re.search(r'\s+[\"\']', raw): raw=re.split(r'\s+[\"\']',raw,1)[0]
        decoded=urllib.parse.unquote(raw).replace('\\','/')
        repl=None
        if re.match(r'^[a-z][a-z0-9+.-]*:',decoded,re.I) or decoded.startswith('#'):
            pass
        elif 'attachments/' in decoded.lower():
            marker=decoded.lower().split('attachments/',1)[-1].lstrip('./')
            # Use UUID + remaining file name, regardless of export's ../ depth.
            bits=marker.split('/')
            if len(bits)>=2:
                key=(bits[0]+'/'+ '/'.join(bits[1:])).casefold()
                actual=attachment_names.get(key)
                if actual:
                    dest='99 - Anexos/GDS Defence/attachments/'+actual
                    if m.group(1): repl='![['+dest+']]'
                    else: repl='[['+dest+'|'+(m.group(2) or Path(actual).name)+']]'
                    stats['attachment_links']+=1
                else: stats['missing_attachments']+=1
        else:
            candidate=os.path.normpath(os.path.join(str(source_path.parent),decoded))
            ckey=candidate.casefold()
            target=source_destinations.get(ckey)
            if target:
                dest=rel(target.with_suffix(''))
                repl=('!' if m.group(1) else '')+'[['+dest+('|' + (m.group(2) or target.stem) if m.group(2) else '')+']]'
                stats['internal_note_links']+=1
            elif decoded.lower().endswith('.csv'):
                # Preserve linked database CSVs in the export archive with a vault-root link.
                csvraw=os.path.normpath(os.path.join(str(source_path.parent),decoded))
                try:
                    csvpath=Path(csvraw)
                    if os.path.isfile('\\\\?\\'+csvraw) and str(csvpath).casefold().startswith(str(VAULT).casefold()+os.sep.casefold()):
                        dest=csvpath.relative_to(VAULT).as_posix()
                        repl='[['+dest+'|'+(m.group(2) or csvpath.name)+']]'; stats['csv_links']+=1
                except (OSError, ValueError): pass
        if repl is None: out.append(text[m.start():j])
        else: out.append(repl)
        pos=j
    return ''.join(out)

# Index export pages by their stable Notion IDs and current vault notes by frontmatter ID.
source_by_id={}
for p in iter_md(CONTENT):
    i=file_id(p)
    if i: source_by_id[i]=p
source_by_title={}
for sp in source_by_id.values():
    h=re.search(r'(?m)^#\s+(.+)$',read(sp))
    if h: source_by_title.setdefault(h.group(1).strip().casefold(),[]).append(sp)
notes_by_id={}
for p in iter_md(VAULT):
    if p.is_relative_to(EXPORT) or any(part.startswith('.') for part in p.relative_to(VAULT).parts): continue
    text=read(p); i,_,_=fm_id(text)
    if i: notes_by_id[i]=p
    for grupo in re.findall(r"(?m)^notion_ids_associados:\s*\n((?:- [^\n]+\n)+)",text):
        for sec in re.findall("[a-f0-9]{32}",grupo): notes_by_id.setdefault(sec,p)

# Exact placeholder targets only; protect all notes with user-authored content.
updates=[]; empty_sources=[]
for i,p in source_by_id.items():
    dest=notes_by_id.get(i)
    if not dest: continue
    old=read(dest)
    if PLACEHOLDER not in old: continue
    src=read(p)
    if len(clean(src))<100:
        empty_sources.append((i,p,dest)); continue
    updates.append((i,p,dest,old,src))

# Some older imported pages have a stale Notion ID; use an exact, unique title as a safe fallback.
updated_destinations={str(x[2]).casefold() for x in updates}
for p in iter_md(VAULT):
    if p.is_relative_to(EXPORT) or any(part.startswith('.') for part in p.relative_to(VAULT).parts): continue
    old=read(p)
    if PLACEHOLDER not in old or str(p).casefold() in updated_destinations: continue
    _,front,end=fm_id(old)
    if front is None: continue
    tm=re.search(r'(?m)^titulo_original:\s*(.+)$',front)
    if not tm: continue
    try: title=json.loads(tm.group(1)) if tm.group(1).startswith('\"') else tm.group(1).strip().strip('\"\'')
    except: title=tm.group(1).strip().strip('\"\'')
    candidates=source_by_title.get(title.casefold(),[])
    if len(candidates)!=1: continue
    srcpath=candidates[0]; srctext=read(srcpath)
    if len(clean(srctext))<35: continue
    updates.append((file_id(srcpath) or 'titulo-'+re.sub(r'[^a-z0-9]+','-',title.casefold()),srcpath,p,old,srctext))

# Create only the six substantive orphan news items. Ignore the database landing page.
new_pages=[]
news_root=VAULT/'18 - Inteligência de ameaças e OSINT'/'Inteligência de ameaças'/'Notícias e campanhas'
gov_root=VAULT/'22 - Governança, riscos e conformidade'/'Risco e governança'/'Notícias e regulação'
for i,p in source_by_id.items():
    if i in notes_by_id: continue
    src=read(p)
    if len(clean(src))<250: continue
    titlem=re.search(r'(?m)^#\s+(.+)$',src)
    title=(titlem.group(1).strip() if titlem else p.stem.rsplit(' ',1)[0]).strip()
    low=(title+' '+clean(src[:1500])).casefold()
    if any(x in low for x in ('anpd','lgpd','lei geral','regulação','medidas de cibersegurança para o brasil')):
        folder=gov_root; area='area/governanca-riscos-e-conformidade'; topic='tema/governanca'
    else:
        folder=news_root; area='area/inteligencia-de-ameacas-e-osint'; topic='tema/inteligencia-de-ameacas'
    stem=re.sub(r'[<>:"/\\|?*\x00-\x1f]',' ',title).strip().rstrip('.')
    stem=re.sub(r'\s+',' ',stem)[:150] or 'Notícia de segurança'
    dest=folder/(stem+'.md')
    if dest.exists(): dest=folder/(stem+' - '+i[-8:]+'.md')
    new_pages.append((i,p,dest,title,src,area,topic))

# Build source-to-vault path map for every page that has an identified destination.
source_destinations={}
for i,p in source_by_id.items():
    dest=notes_by_id.get(i)
    if dest: source_destinations[os.path.normpath(str(p)).casefold()]=dest
for _,p,dest,_,_ in updates:
    source_destinations[os.path.normpath(str(p)).casefold()]=dest
for i,p,dest,*_ in new_pages: source_destinations[os.path.normpath(str(p)).casefold()]=dest
attachment_names={}
for p in ATTACHMENTS.rglob('*'):
    if p.is_file():
        try: attachment_names[(p.parent.name+'/'+p.name).casefold()]=p.relative_to(ATTACHMENTS).as_posix()
        except ValueError: pass

stats={'updated':0,'new_notes':0,'attachment_links':0,'missing_attachments':0,'internal_note_links':0,'csv_links':0}
BACKUP.parent.mkdir(parents=True,exist_ok=True)
with BACKUP.open('w',encoding='utf-8') as bf:
    for i,src,dest,old,srctext in updates:
        bf.write(json.dumps({'path':rel(dest),'content':old},ensure_ascii=False)+'\n')
        fm,_,end=fm_id(old)
        # Add provenance and mark the now complete content; keep all other metadata intact.
        front=old[4:old.index('\n---\n',4)]
        front=add_or_replace_meta(front,'estado_importacao','completa')
        front=add_or_replace_meta(front,'fonte_exportacao',json.dumps('99 - Anexos/GDS Defence/Conteúdo/'+src.relative_to(CONTENT).as_posix(),ensure_ascii=False))
        # Replace the old partial tag without disturbing other tags.
        front=re.sub(r'(?m)^- importacao/parcial\s*$', '- importacao/completa', front)
        body=link_rewrite(srctext,src,source_destinations,attachment_names,stats)
        body=replace_first_heading(body,dest.stem)
        dest.write_text('---\n'+front.strip()+'\n---\n\n'+body.strip()+'\n',encoding='utf-8')
        stats['updated']+=1
    for i,src,dest,title,srctext,area,topic in new_pages:
        body=link_rewrite(srctext,src,source_destinations,attachment_names,stats)
        body=replace_first_heading(body,title)
        tags=['origem/gds-defense','tipo/artigo',area,topic,'importacao/completa']
        front='---\ntipo: artigo\nnotion_id: '+i+'\nfonte_url: https://app.notion.com/p/'+i+'\ntitulo_original: '+json.dumps(title,ensure_ascii=False)+'\nfonte_exportacao: '+json.dumps('99 - Anexos/GDS Defence/Conteúdo/'+src.relative_to(CONTENT).as_posix(),ensure_ascii=False)+'\nestado_importacao: completa\ntags:\n'+''.join('- '+t+'\n' for t in tags)+'---\n\n'
        dest.parent.mkdir(parents=True,exist_ok=True); dest.write_text(front+body.strip()+'\n',encoding='utf-8')
        stats['new_notes']+=1

# Merge source attachments into any matched note where those files are not already linked.
asset_merge={'notes':0,'links':0,'missing':0}
asset_ref=re.compile(r'!?\[[^]]*\]\(([^)]*attachments/[0-9a-f-]+/[^)]+)\)',re.I)
for i,src in source_by_id.items():
    dest=notes_by_id.get(i)
    if not dest: continue
    original=read(dest)
    refs=[]
    for raw in asset_ref.findall(read(src)):
        decoded=urllib.parse.unquote(raw.split('#',1)[0].split('?',1)[0]).replace('\\','/')
        marker=decoded.lower().split('attachments/',1)[-1].lstrip('./')
        bits=marker.split('/')
        if len(bits)<2: continue
        key=(bits[0]+'/'+ '/'.join(bits[1:])).casefold()
        actual=attachment_names.get(key)
        if actual and actual not in refs: refs.append(actual)
        elif not actual: asset_merge['missing']+=1
    missing=[a for a in refs if (Path(a).parent.name+'/'+Path(a).name).casefold() not in original.casefold()]
    if not missing: continue
    items=[]
    for a in missing:
        target='99 - Anexos/GDS Defence/attachments/'+a
        if Path(a).suffix.lower() in ('.png','.jpg','.jpeg','.gif','.svg','.webp'):
            items.append('![[ '+target+' ]]'.replace('![[ ','![[').replace(' ]]',']]'))
        else: items.append('- [['+target+'|'+Path(a).name+']]')
    _,_,end=fm_id(original)
    body=original[end:].rstrip()
    section='\n\n## Anexos da exportação GDS Defense\n\n'+'\n'.join(items)+'\n'
    dest.write_text(original[:end]+body+section,encoding='utf-8')
    asset_merge['notes']+=1;asset_merge['links']+=len(missing)

# Produce an audit-friendly import report.
report=(
'# Convergência da exportação GDS Defense\n\n'
+'Data: '+datetime.datetime.now().strftime('%Y-%m-%d %H:%M')+'\n\n'
+'A pasta `99 - Anexos/GDS Defence` foi usada como fonte local. O conteúdo exportado original foi preservado. '
+'As notas foram identificadas pelo `notion_id`; títulos e destinos existentes foram mantidos.\n\n'
+'## Resultado\n\n'
+f'- Notas Markdown na exportação: {len(source_by_id)} com ID identificável.\n'
+f'- Notas existentes preenchidas com conteúdo exportado: {stats["updated"]}.\n'
+f'- Notas novas de notícias classificadas: {stats["new_notes"]}.\n'
+f'- Notas correspondentes mantidas porque já tinham conteúdo próprio: {sum(1 for i in source_by_id if i in notes_by_id)-stats["updated"]}.\n'
+f'- Páginas vazias sem conteúdo útil correspondente na exportação: {len(empty_sources)}.\n'
+f'- Links de anexos convertidos para links do Obsidian: {stats["attachment_links"]}.\n'
+f'- Links internos para notas convertidos: {stats["internal_note_links"]}.\n'
+f'- Links para CSVs do arquivo preservados como links do vault: {stats["csv_links"]}.\n'
+f'- Referências de anexos sem arquivo correspondente: {stats["missing_attachments"]}.\n\n'
+'## Organização e integridade\n\n'
+'- As notas existentes mantiveram os nomes e as pastas temáticas do vault; o nome do arquivo exportado com ID não substituiu o nome didático já adotado.\n'
+'- Os anexos referenciados permanecem na pasta exportada `99 - Anexos/GDS Defence/attachments` e agora são ligados diretamente às notas pelo Obsidian.\n'
+'- Notas com conteúdo existente não foram substituídas. A versão anterior dos registros preenchidos está preservada em `.codex/backups/'+BACKUP.name+'`.\n'
+'- A página de índice de certificações, por não conter conteúdo didático além de um link para CSV, foi mantida no arquivo original sem criar nota vazia.\n'
+'- Nenhum anexo ou código foi executado.\n'
)
if not REPORT.exists(): REPORT.write_text(report,encoding='utf-8')
print(json.dumps({'source_markdown':len(source_by_id),'matched_existing':sum(1 for i in source_by_id if i in notes_by_id),'updated':stats['updated'],'new_notes':stats['new_notes'],'already_had_content':sum(1 for i in source_by_id if i in notes_by_id)-stats['updated'],'empty_source_matches':len(empty_sources),'attachment_links':stats['attachment_links'],'missing_attachments':stats['missing_attachments'],'internal_note_links':stats['internal_note_links'],'csv_links':stats['csv_links'],'asset_merge_notes':asset_merge['notes'],'asset_merge_links':asset_merge['links'],'asset_merge_missing':asset_merge['missing'],'backup':str(BACKUP),'report':str(REPORT)},ensure_ascii=False))
