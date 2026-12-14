from pathlib import Path
from collections import defaultdict,Counter
import re,json,hashlib,os,sys,unicodedata
import pymupdf as fitz
sys.path.insert(0,str(Path(os.environ['LOCALAPPDATA'])/'GDS-Obsidian-MCP/python'))
import yaml
v=Path(__file__).resolve().parents[1]; ann=v/'99 - Anexos'; extracted=ann/'Extraídos'; maint=v/'90 - Manutenção'
manifest=json.loads((maint/'inventario_trabalhos_zip.json').read_text(encoding='utf8'))
records={Path(r['zip']).stem:r for r in manifest['records']}
areas={p.name:p for p in v.iterdir() if p.is_dir() and re.match(r'^\d\d - ',p.name)}
def slug(s):return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',str(s).lower()).encode('ascii','ignore').decode()).strip('-')
def fm(meta):return '---\n'+yaml.safe_dump(meta,allow_unicode=True,sort_keys=False)+'---\n'
def parse_meta(p):
 m=re.match(r'^---\n(.*?)\n---\n(.*)$',p.read_text(encoding='utf8'),re.S)
 return (yaml.safe_load(m[1]) or {},m[2]) if m else ({},p.read_text(encoding='utf8'))
pdfs=sorted(p for p in ann.rglob('*.pdf') if p.is_file())
conhecidos=set()
for pasta in areas.values():
 if pasta==ann:continue
 for p in pasta.rglob('*.md'):
  if 'Trabalhos acadêmicos' not in p.parts:continue
  h=parse_meta(p)[0].get('sha256_pdf')
  if h:conhecidos.add(h)
pdfs=[p for p in pdfs if hashlib.sha256(p.read_bytes()).hexdigest() not in conhecidos]
if not pdfs:
 print("Todos os PDFs já estão representados por conteúdo no acervo.")
 raise SystemExit(0)
items=[]; errors=[]
for src in pdfs:
 rel=src.relative_to(v).as_posix(); digest=hashlib.sha256(src.read_bytes()).hexdigest()
 try:
  with fitz.open(src) as doc:
   pages=[]
   for i,page in enumerate(doc):
    txt=page.get_text('text',sort=True).replace('\x00','').strip()
    pages.append(txt)
   pdfmeta=doc.metadata or {}; toc=doc.get_toc(); pagecount=len(doc)
 except Exception as exc:
  errors.append({'path':rel,'error':str(exc)}); continue
 title=(pdfmeta.get('title') or '').strip() or src.stem
 text_sample='\n'.join(pages[:5])[:12000]
 zipstem=None; record=None; parent_note=None; parent_map=None
 try:
  inner=src.relative_to(extracted)
  if inner.parts: zipstem=inner.parts[0]; record=records.get(zipstem)
 except ValueError:pass
 if record:
  parent_note=v/record['note']; parent_map=v/record['map']
  work_meta,_=parse_meta(parent_note)
  area=record['area']
 else:
  work_meta={};area='02 - Redes e telecomunicações' if re.search(r'wireshark|rede|network|packet|ataque',title+' '+src.name+' '+text_sample,re.I) else '20 - Forense digital'
 # Ajuste por assunto do próprio PDF mesmo se o arquivo está dentro de outro pacote.
 if re.search(r'wireshark|analise tecnica.{0,50}rede|reconstrucao de ataques',title+' '+src.name+' '+text_sample[:3000],re.I):area='02 - Redes e telecomunicações'
 area_path=areas[area]
 outdir=(parent_note.parent/(work_meta.get('etapa','Anexos')+' - Materiais') if parent_note else area_path/'Trabalhos acadêmicos'/'A classificar');outdir.mkdir(parents=True,exist_ok=True)
 source_key=hashlib.sha256(src.relative_to(ann).as_posix().encode('utf8')).hexdigest()[:10]
 out=outdir/('PDF - '+slug(title)[:55]+' - '+source_key+'.md')
 related=list(dict.fromkeys([area]+([record['area']] if record and record['area']!=area else [])))
 tags=['tipo/pdf-convertido','tipo/trabalho-academico','origem/anexo','estado/material-importado','area/'+slug(area[5:]),'pasta/trabalhos-academicos','pasta/pdfs']
 if 'tags' in work_meta:tags += [t for t in work_meta['tags'] if isinstance(t,str) and (t.startswith('tema/') or t.startswith('tecnologia/'))]
 corpus=title+' '+src.name+' '+text_sample[:8000]
 keyword_tags=[('tecnologia/wireshark',r'wireshark|pcap|packet'),('tema/seguranca-de-redes',r'wi-?fi|tcp/ip|network|rede|tráfego'),('tema/forense',r'forense|forensic|evidência|evidencia|autopsy|volatility'),('tema/dfir',r'dfir|incidente|resposta a incidente'),('tema/privacidade',r'lgpd|privacidade|dados pessoais'),('tema/seguranca-web',r'owasp|web|http|api|vulnerabilidade'),('tema/gestao-de-vulnerabilidades',r'cve-|vulnerabilidade|vulnerabilidades'),('tema/malware',r'malware|ransomware|trojan')]
 for tag,rx in keyword_tags:
  if re.search(rx,corpus,re.I):tags.append(tag)
 meta={'tipo':'pdf-convertido','titulo_original':title,'arquivo_origem':rel,'sha256_pdf':digest,'paginas':pagecount,'texto_extraido_caracteres':sum(map(len,pages)),'areas_relacionadas':['area/'+slug(x[5:]) for x in related],'tags':list(dict.fromkeys(tags)),'ocr':'não necessário para texto digital' if sum(map(len,pages))>0 else 'não executado'}
 if zipstem:meta['zip_origem']='99 - Anexos/'+zipstem+'.zip'
 if parent_note:meta['trabalho_relacionado']=parent_note.relative_to(v).with_suffix('').as_posix()
 if sum(map(len,pages))<200:meta['revisao_visual_recomendada']=True
 items.append({'src':src,'rel':rel,'hash':digest,'title':title,'pages':pages,'pagecount':pagecount,'toc':toc,'note':out,'area':area,'record':record,'parent_note':parent_note,'parent_map':parent_map,'meta':meta,'total_chars':sum(map(len,pages))})
# Duplicates by identical SHA are retained as one note per original PDF, with explicit provenance.
canonical={}
for x in items:
 x['duplicate_of']=canonical.get(x['hash']);canonical.setdefault(x['hash'],x)
for x in items:
 src_link='[['+x['rel']+']]'
 body='# '+x['title']+'\n\n'
 body+='**PDF original:** '+src_link+'  \n**Páginas:** '+str(x['pagecount'])+' · **SHA-256:** `'+x['hash']+'`  \n**Área principal:** [['+x['area']+'/Mapa - '+x['area'][5:]+'|'+x['area'][5:]+']]\n'
 if x['parent_note']:
  body+='**Trabalho relacionado:** [['+x['parent_note'].relative_to(v).with_suffix('').as_posix()+'|'+x['parent_note'].stem+']]  \n'
  body+='**Mapa do trabalho:** [['+x['parent_map'].relative_to(v).with_suffix('').as_posix()+'|Mapa mental do trabalho]]\n'
 if x['duplicate_of']:
  body+='\n> Cópia idêntica em bytes a [['+x['duplicate_of']['note'].relative_to(v).with_suffix('').as_posix()+'|outra nota PDF]]; esta nota mantém o caminho e a classificação deste arquivo de origem.\n'
 if x['total_chars']<200:
  body+='\n> O texto digital extraível é curto. O PDF original está incorporado abaixo para preservar o diagrama ou a imagem. OCR não foi necessário para o texto disponível; faça conferência visual no original quando a leitura dos elementos gráficos for importante.\n\n!'+src_link+'\n'
 body+='\n## Conteúdo convertido\n'
 for i,txt in enumerate(x['pages'],1):
  body+='\n### Página '+str(i)+'\n\n'+(txt if txt else '[Página sem camada de texto. Consulte o PDF original: '+src_link+']')+'\n'
 # Add PDF outline when available; retain page-level text above as source of truth.
 if x['toc']:
  outline='\n## Índice do PDF\n'
  for level,title,page in x['toc']:
   outline+='\n'+'  '*max(0,level-1)+'- '+title+' (p. '+str(page)+')'
  body=body.replace('## Conteúdo convertido',outline+'\n\n## Conteúdo convertido',1)
 x['note'].write_text(fm(x['meta'])+body,encoding='utf8')
# Add PDFs from each ZIP to its work note and individual map; replace sections idempotently.
by_parent=defaultdict(list)
for x in items:
 if x['parent_note']:by_parent[x['parent_note']].append(x)
for parent,group in by_parent.items():
 links='\n'.join('- [['+x['note'].relative_to(v).with_suffix('').as_posix()+'|'+x['title']+']] — '+str(x['pagecount'])+' páginas' for x in group)
 for p in (parent,group[0]['parent_map']):
  if not p.exists():continue
  meta,body=parse_meta(p);block='## PDFs convertidos\n\n'+links+'\n\n'; pat=r'(?ms)^## PDFs convertidos\n.*?(?=^## |\Z)'
  body=re.sub(pat,block,body) if re.search(pat,body) else body.rstrip()+'\n\n'+block
  p.write_text(fm(meta)+body,encoding='utf8')
# Create an individual mind map for direct PDFs that have no parent ZIP/work note.
for x in items:
 if x['parent_note']:continue
 mapfile=x['note'].parent/('Mapa mental - '+slug(x['title'])[:75]+'-'+x['hash'][:6]+'.md')
 lines=[f"# {x['title']} · mapa mental",'', '## Documento',f"- [[{x['note'].relative_to(v).with_suffix('').as_posix()}|PDF convertido]]",f"- [[{x['rel']}|PDF original]]",'', '## Área de estudo',f"- [[{x['area']}/Mapa - {x['area'][5:]}|Mapa da área]]",'','## Estrutura do documento']
 if x['toc']:lines += [f"- {title} (p. {page})" for level,title,page in x['toc']]
 else:lines += [f"- Página {i}" for i in range(1,min(x['pagecount'],8)+1)]
 mm={'tipo':'mapa-mental','tags':['tipo/mapa-mental','area/'+slug(x['area'][5:]),'tema/documento-academico']}
 mapfile.write_text(fm(mm)+'\n'.join(lines)+'\n',encoding='utf8');x['map']=mapfile
# Update area MOCs, PDF catalog, HOME and attachment index.
for area in areas.values():
 group=[x for x in items if x['area']==area.name]
 if not group:continue
 moc=next(area.glob('Mapa - *.md'),None)
 if moc:
  meta,body=parse_meta(moc);block='## PDFs convertidos\n\n'+'\n'.join('- [['+x['note'].relative_to(v).with_suffix('').as_posix()+'|'+x['title']+']]' for x in group)+'\n\n';pat=r'(?ms)^## PDFs convertidos\n.*?(?=^## |\Z)'
  body=re.sub(pat,block,body) if re.search(pat,body) else body.rstrip()+'\n\n'+block
  moc.write_text(fm(meta)+body,encoding='utf8')
cat=maint/'Novos PDFs para classificação.md'
cat_body='---\ntipo: indice\ntags: [tipo/indice, tipo/pdf-convertido, tema/documento-academico]\n---\n# Catálogo de PDFs convertidos\n\n**Arquivos PDF:** '+str(len(items))+' · **SHA-256 distintos:** '+str(len(canonical))+' · **Falhas de leitura:** '+str(len(errors))+'\n\nCada PDF tem uma nota Markdown própria com texto separado por página, tags, área, origem e links para o trabalho relacionado. Arquivos com pouco texto digital incluem o original incorporado para consulta visual.\n\n'+'\n'.join('- [['+x['note'].relative_to(v).with_suffix('').as_posix()+'|'+x['title']+']] — [['+x['area']+'/Mapa - '+x['area'][5:]+'|'+x['area'][5:]+']] ('+str(x['pagecount'])+' págs.; '+str(x['total_chars'])+' caracteres)'+(' — cópia exata' if x['duplicate_of'] else '') for x in items)+'\n'
cat.write_text(cat_body,encoding='utf8')
for p in [v/'HOME.md',ann/'Índice de anexos.md',maint/'Catálogo de trabalhos extraídos.md']:
 if not p.exists():continue
 s=p.read_text(encoding='utf8')
 link='[[90 - Manutenção/Catálogo de PDFs convertidos|Catálogo de PDFs convertidos]]'
 if link not in s:
  marker='## Coordenar uma revisão' if p.name=='HOME.md' else ('## Trabalhos acadêmicos locais' if p.name=='Índice de anexos.md' else '## ')
  if p.name=='HOME.md':s=s.replace(marker,'## PDFs convertidos\n\nOs 24 PDFs dos anexos têm notas Markdown classificadas e tagueadas: '+link+'.\n\n'+marker)
  elif p.name=='Índice de anexos.md':s=s.rstrip()+'\n\n## PDFs convertidos\n\n'+link+'.\n'
  else:s=s.replace('# Catálogo de trabalhos extraídos\n','## PDFs convertidos\n\n'+link+'.\n\n# Catálogo de trabalhos extraídos\n')
  p.write_text(s,encoding='utf8')
print(json.dumps({'pdfs_convertidos':len(items),'sha256_unicos':len(canonical),'notas':len(items),'paginas':sum(x['pagecount'] for x in items),'falhas':errors,'areas':dict(Counter(x['area'] for x in items))},ensure_ascii=False))
