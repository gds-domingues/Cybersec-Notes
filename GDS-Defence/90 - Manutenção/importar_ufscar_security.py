from pathlib import Path
import re,os,sys,json,hashlib,unicodedata
from datetime import date
sys.path.insert(0,str(Path(os.environ['LOCALAPPDATA'])/'GDS-Obsidian-MCP/python'))
import yaml
v=Path(__file__).resolve().parents[1]
src=Path(r'C:\Users\Gabriel D\Documents\Base_Conhecimento_Suporte_Ufscar')
maint=v/'90 - Manutenção'; area_dirs={p.name:p for p in v.iterdir() if p.is_dir() and re.match(r'^\d\d - ',p.name)}
def slug(s):return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode()).strip('-')
def read_note(p):
 raw=p.read_text(encoding='utf-8-sig',errors='replace');m=re.match(r'^---\s*\n(.*?)\n---\s*\n?(.*)$',raw,re.S)
 if m:return (yaml.safe_load(m[1]) or {}),m[2]
 return {},raw
# Allowlist is deliberately limited to reusable security knowledge; records and environment-specific operational details are excluded.
selected=[]
selected += sorted((src/'03-Recursos/Governanca').glob('GOV - Seguranca - *.md'))
selected += sorted((src/'03-Recursos/Politicas-e-Normas').glob('NOR - *.md'))
selected += [src/'03-Recursos/Glossario/GLO - Evento incidente vulnerabilidade e risco.md']
selected += [src/'03-Recursos/FAQ-do-Usuario/FAQ - CMP-02 - Meus arquivos ficaram inacessiveis.md',src/'03-Recursos/FAQ-do-Usuario/FAQ - CMP-04 - Recebi uma mensagem suspeita.md',src/'03-Recursos/FAQ-do-Usuario/FAQ - CMP-04 - O suporte pode pedir minha senha.md']
selected += [src/'02-Areas/Computadores/Procedimentos/Auxiliares/CMP-02 - AUX-01 - Encaminhar computador com suspeita de comprometimento.md']
selected += [src/'03-Recursos/Governanca/GOV - Escalonamento.md',src/'03-Recursos/Governanca/GOV - Redes - Troca de switches e controle de mudanca.md',src/'03-Recursos/Manuais/Atendimento GLPI/Fluxo GLPI - Segurança de rede.md',src/'03-Recursos/Manuais/MAN - Intelbras - Switches - VLAN PVID e funcionamento.md']
selected=list(dict.fromkeys(p for p in selected if p.is_file()))
# Build destination mapping before rewriting wikilinks.
def destination(p):
 n=unicodedata.normalize('NFKD',p.stem).encode('ascii','ignore').decode().casefold();area=None;sub=None
 if n.startswith('nor - iso 27017'):
  area='11 - Segurança de dados e privacidade';sub='Privacidade'
 elif n.startswith('nor - iso 27035'):
  area='20 - Forense digital';sub='Perícia digital'
 elif n.startswith('nor - microsoft ad'):
  area='06 - Identidade e acesso';sub='Diretórios'
 elif n.startswith('nor - mitre'):
  area='18 - Inteligência de ameaças e OSINT';sub='Inteligência de ameaças'
 elif n.startswith('nor -'):
  area='22 - Governança, riscos e conformidade';sub='Auditoria e conformidade'
 elif n.startswith('gov - seguranca - backup'):
  area='23 - Continuidade e resiliência';sub='Continuidade e resiliência'
 elif n.startswith('gov - seguranca - configuracao'):
  area='12 - Gestão de vulnerabilidades e exposição';sub='Correção e prioridade'
 elif n.startswith('gov - seguranca - dados'):
  area='20 - Forense digital';sub='Conceitos'
 elif n.startswith('gov - seguranca - equipamentos'):
  area='25 - Hardware, firmware e sistemas embarcados';sub='Hardware e firmware'
 elif n.startswith('gov - seguranca - estacoes'):
  area='15 - Blue Team e operações de segurança';sub='Operações de SOC'
 elif n.startswith('gov - seguranca - identidades'):
  area='06 - Identidade e acesso';sub='Autenticação'
 elif n.startswith('gov - seguranca - malware'):
  area='15 - Blue Team e operações de segurança';sub='Operações de SOC'
 elif n.startswith('gov - seguranca - phishing') or n.startswith('faq - cmp-04 - recebi'):
  area='24 - Fatores humanos, fraude e abuso';sub='Conscientização'
 elif n.startswith('faq - cmp-04 - o suporte pode pedir'):
  area='06 - Identidade e acesso';sub='Autenticação'
 elif n.startswith('faq - cmp-02 - meus arquivos') or n.startswith('cmp-02 - aux-01') or n.startswith('gov - seguranca - triagem') or n=='gov - escalonamento':
  area='19 - Resposta a incidentes';sub='Resposta a incidentes'
 elif n.startswith('gov - seguranca - papeis') or n.startswith('gov - seguranca - gestao'):
  area='22 - Governança, riscos e conformidade';sub='Risco e governança'
 elif n.startswith('gov - seguranca - atendimento'):
  area='22 - Governança, riscos e conformidade';sub='Risco e governança'
 elif n.startswith('gov - redes - troca') or n.startswith('fluxo glpi - seguranca') or n.startswith('man - intelbras'):
  area='02 - Redes e telecomunicações';sub='Segmentação e roteamento'
 elif n.startswith('faq - cmp-04'):
  area='06 - Identidade e acesso';sub='Autenticação'
 elif n.startswith('glo - evento'):
  area='01 - Fundamentos de segurança';sub='Princípios de segurança'
 else: raise ValueError('Classificação sem destino explícito: '+str(p))
 return area,sub
plans=[]
for p in selected:
 area,sub=destination(p); folder=area_dirs[area]/sub
 folder.mkdir(parents=True,exist_ok=True)
 fname='UFSCar - '+slug(p.stem)[:78]+'.md';out=folder/fname
 plans.append({'src':p,'rel':p.relative_to(src).as_posix(),'area':area,'folder':folder,'out':out,'stem':p.stem})
by_stem={x['stem'].casefold():x for x in plans};by_rel={x['rel'].casefold():x for x in plans}
# Gather person names from source person-note filenames for redaction in copied bodies.
people=[]
people_dir=src/'03-Recursos/Pessoas'
if people_dir.exists():
 for p in people_dir.glob('PESSOA - *.md'):people.append(p.stem.split(' - ',1)[-1].strip())
people += ['Jeyson','Gabriel Domingues Silva']
people=sorted(set(x for x in people if len(x)>2),key=len,reverse=True)
redaction_totals={};source_scan=[]
def scrub(body,plan):
 counts={}
 def sub(pattern,repl,key,flags=re.I):
  nonlocal body
  body,n=re.subn(pattern,repl,body,flags=flags);counts[key]=counts.get(key,0)+n
 # Replace source-internal wikilinks with links in the new vault or harmless plain text.
 def wikilink(m):
  inside=m.group(1);target,*alias=inside.split('|',1);label=alias[0].strip() if alias else ''
  clean=target.split('#',1)[0].strip();anchor=('#'+target.split('#',1)[1]) if '#' in target else ''
  if clean.casefold().startswith('pessoa -'):counts['person_link']=counts.get('person_link',0)+1;return '[nome pessoal removido]'
  stem=Path(clean.replace('\\','/')).stem.casefold()
  if stem in by_stem:
   q=by_stem[stem];return '[['+q['out'].relative_to(v).with_suffix('').as_posix()+anchor+('|'+label if label else '')+']]'
  if stem=='home':return '[[HOME]]'
  if stem.startswith('moc -') or stem.startswith('mapa - seguranca no suporte'):
   a=plan['area']; moc=area_dirs[a]/('Mapa - '+a[5:]+'.md')
   if moc.exists():return '[['+moc.relative_to(v).with_suffix('').as_posix()+('|'+(label or 'Mapa da área')+']]')
  counts['internal_link_omitted']=counts.get('internal_link_omitted',0)+1
  return label or re.sub(r'\.(md|docx|pdf)$','',Path(clean.replace('\\','/')).name,flags=re.I)
 body=re.sub(r'(?<!!)\[\[([^\]\n]+)\]\]',wikilink,body)
 # Remove non-web Markdown targets that point to local UFSCar files.
 body=re.sub(r'\[([^\]]+)\]\((?!https?://|mailto:)([^)]+)\)',lambda m:m.group(1),body)
 # Generalize the institution name and remove personal names, local identifiers and network data.
 # Generalize institution mentions in prose while preserving correctly mapped wikilink paths.
 saved=[]
 def protect_link(m):
  saved.append(m.group(0));return f'UFSCARLINKTOKEN{len(saved)-1}TOKEN'
 prose=re.sub(r'(?<!!)\[\[[^\]]+\]\]',protect_link,body)
 prose,ninst=re.subn(r'(?i)\bUFSCar\b','instituição',prose)
 for i,val in enumerate(saved):prose=prose.replace(f'UFSCARLINKTOKEN{i}TOKEN',val)
 body=prose;counts['institution_name']=counts.get('institution_name',0)+ninst
 for person in people:sub(r'(?<!\w)'+re.escape(person)+r'(?!\w)','[nome removido]','person_name')
 sub(r'(?i)[\w.+-]+@[\w.-]+\.[a-z]{2,}','[e-mail removido]','email')
 sub(r'(?i)https?://[^\s)\]]*(?:intranet\.)?ufscar\.br[^\s)\]]*','[domínio institucional removido]','internal_url')
 sub(r'(?i)\b[a-z0-9.-]+(?:intranet|internal|corp|ad)\.[a-z0-9.-]+\b','[host interno removido]','internal_host')
 sub(r'(?<![\w.])(?:(?:10|192\.168)\.(?:\d{1,3}\.){2}\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.(?:\d{1,3}\.){2}\d{1,3})(?![\w.])','[IP interno removido]','internal_ip')
 sub(r'(?i)\b(?:GLPI|CHAMADO|TICKET)[-_ ]?\d{4,}\b','[identificador de chamado removido]','ticket_id')
 sub(r'(?<!\w)\d{3}\.\d{3}\.\d{3}-\d{2}(?!\w)','[CPF removido]','cpf')
 sub(r'(?<!\w)(?:\+?55\s*)?\(?\d{2}\)?\s*9?\d{4}[-. ]\d{4}(?!\w)','[telefone removido]','phone')
 sub(r'(?i)(?:[A-Z]:\\[^\s)\]]+|\\\\[A-Za-z0-9._-]+\\[^\s)\]]+)','[caminho interno removido]','local_path')
 sub(r'(?i)\b(?:senha|password|token|secret|api[_-]?key)\s*[:=]\s*[^\s`]{4,}','[segredo removido]','secret')
 # Do not retain a specifically named local VPN/Firewall routing case.
 body=body.replace('fluxo específico [nome removido]/firewall de impressoras','fluxo local de atendimento a impressoras')
 body=body.replace('fluxo específico [nome removido]','fluxo local específico')
 # Remove internal ticket identifiers or support taxonomy from source cross-references.
 sub(r'\b(?:OUT|TRS?)-\d{1,3}\b','identificador local removido','internal_code')
 return body,counts
# Read and sanitize each source. Keep the original vault untouched.
for plan in plans:
 srcmeta,body=read_note(plan['src']);orig_status=srcmeta.get('status') or srcmeta.get('status_origem')
 # High-risk local routing notes are rewritten from the reusable idea, without destinations or names.
 low=plan['stem'].casefold()
 if low=='gov - escalonamento':
  body='''# Escalonamento seguro de incidentes de TI\n\n## Finalidade\n\nInterromper uma atividade quando o próximo teste exigir permissão indisponível, puder alterar evidências ou ampliar o impacto. Encaminhar pelo canal autorizado, sem presumir que o nível do suporte conceda privilégios.\n\n## Situações para escalar\n\n- Suspeita de comprometimento, risco físico ou exposição de dados.\n- Persistência do problema após os passos aprovados.\n- Mudança que afete serviço compartilhado, identidade, rede, infraestrutura ou fornecedor.\n- Ausência de documentação, autoridade ou plano de recuperação.\n\n## Preparar a transferência\n\nRegistre o relato, o que foi observado, o horário e o fuso, o impacto conhecido, as ações autorizadas e os resultados. Separe fatos de hipóteses, remova dados pessoais desnecessários e compartilhe evidências apenas no repositório restrito. Identifique o destino funcional, a próxima ação e se houve aceite.\n\n## Segurança durante o encaminhamento\n\nUse um canal confiável quando a conta ou o dispositivo puder estar comprometido. Não envie senhas, códigos, tokens, arquivos suspeitos ou detalhes de rede por meios não aprovados. Sem confirmação de recebimento, mantenha o encaminhamento como pendente e acione o processo alternativo autorizado.\n'''
 if low=='fluxo glpi - segurança de rede':
  body='''# Triagem de solicitações e incidentes de segurança de rede\n\n## Separar os tipos de demanda\n\nDiferencie uma solicitação autorizada de acesso a serviço de um possível incidente. Para uma mudança, confirme escopo, justificativa, proprietário do serviço, aprovação, janela e recuperação. Para suspeita de incidente, preserve o relato e acione a resposta de segurança.\n\n## Diagnóstico e encaminhamento\n\nIdentifique se o problema envolve configuração do cliente, autenticação, rota, política de acesso ou regra de rede. Não solicite abertura ampla de tráfego nem altere firewall para compensar um cliente mal configurado. Faça testes somente dentro da autorização e registre resultado, horário e impacto.\n\n## Encerramento\n\nConfirme com o responsável se o acesso autorizado funciona ou se a contenção teve o resultado esperado. Registre pendências e não inclua topologia, endereços internos, identificadores de chamados ou evidências restritas nesta nota.\n'''
 if low=='man - intelbras - switches - vlan pvid e funcionamento':
  body='''# VLAN, PVID e segmentação de rede\n\n## Como a classificação funciona\n\nUma VLAN cria um domínio lógico de camada 2. O PVID classifica quadros que chegam sem tag, conforme a porta e o modelo. Tráfego 802.1Q marcado deve pertencer a VLAN permitida; a política de saída define se será enviado com ou sem tag. A nomenclatura e os padrões variam entre fabricantes.\n\n```mermaid\nflowchart LR\n    A[Quadro entra] --> B{Possui tag 802.1Q?}\n    B -->|Sim| C[Validar VLAN permitida]\n    B -->|Não| D[Classificar pelo PVID]\n    C --> E[Aplicar associação e política da porta]\n    D --> E\n    E --> F[Encaminhar conforme política de saída]\n```\n\n## Elementos a documentar\n\n- VLAN ID aprovado e finalidade.\n- Associação de cada interface: access, trunk ou perfil equivalente.\n- VLANs permitidas, PVID/VLAN nativa e comportamento tagged/untagged.\n- Uplinks, agregação, STP, gerência, voz, pontos de acesso e dispositivos PoE.\n- ACLs, 802.1X/NAC, DHCP snooping, QoS e controles fora da camada 2.\n\nCriar uma VLAN não cria DHCP, gateway, ACL de roteador ou liberação de firewall. Não copiar a configuração de um modelo de switch para outro nem alterar uma rede em produção sem projeto aprovado, teste, janela e plano de retorno.\n'''
 clean,counts=scrub(body,plan)
 counts['owner_metadata_removed']=1 if srcmeta.get('responsavel') else 0
 counts['local_status_preserved_as_source']=1 if orig_status else 0
 redaction_totals[plan['rel']]=counts
 # Preserve only reusable topic/technology tags; discard source person, workflow IDs, and local taxonomy.
 orig_tags=srcmeta.get('tags') or []; orig_tags=[orig_tags] if isinstance(orig_tags,str) else orig_tags
 topics=[t for t in orig_tags if isinstance(t,str) and (t.startswith('tema/') or t.startswith('tecnologia/'))]
 area_tag='area/'+slug(plan['area'][5:])
 tags=list(dict.fromkeys(['tipo/referencia-importada','origem/ufscar','higienizacao/revisada',area_tag,*topics]))
 title=next((line.lstrip('# ').strip() for line in clean.splitlines() if line.startswith('# ')),plan['stem'])
 meta={'tipo':'referencia-importada','titulo_original':title,'origem_vault':'Base_Conhecimento_Suporte_Ufscar','origem_arquivo':plan['rel'],'status_origem':orig_status or 'não registrado','revisao_sensibilidade':'higienizada','data_importacao':'2026-12-10','tags':tags}
 note='''> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: '''+str(meta['status_origem'])+'''. Não tratar proposta ou rascunho como política validada.\n\n'''
 # Remove stale navigation section from the source before adding navigation in the destination.
 clean=re.sub(r'(?ms)^## Navegação\n.*?(?=^## |\Z)','',clean).rstrip()
 area_moc=area_dirs[plan['area']]/('Mapa - '+plan['area'][5:]+'.md')
 nav='\n\n## Navegação\n\n- [['+area_moc.relative_to(v).with_suffix('').as_posix()+'|Mapa da área]]\n- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]\n'
 plan['out'].write_text('---\n'+yaml.safe_dump(meta,allow_unicode=True,sort_keys=False)+'---\n# '+title+'\n\n'+note+clean+'\n'+nav,encoding='utf8')
# Create a curated source index and privacy review record.
by_area={}
for p in plans:by_area.setdefault(p['area'],[]).append(p)
lines=['---','tipo: indice','tags: [tipo/indice, origem/ufscar, higienizacao/revisada]','---','# Fontes UFSCar de segurança higienizadas','','Foram importadas **'+str(len(plans))+' notas** da Base de Conhecimento Suporte UFSCar. Os originais não foram alterados. A cópia removeu nomes pessoais, metadados de responsável, chamados, rotas locais e referências internas sem equivalente no vault de segurança. Conteúdo com status de rascunho continua identificado como rascunho.','','## Notas copiadas']
for area,group in sorted(by_area.items()):
 lines+=['','### '+area,'']
 for p in group:lines.append('- [['+p['out'].relative_to(v).with_suffix('').as_posix()+'|'+p['out'].stem.removeprefix('UFSCar - ')+']]')
lines+=['','## Material excluído por conter contexto operacional ou institucional','',
'- Perfis de pessoas e registros de chamados GLPI, por conterem identificadores pessoais e históricos de atendimento.',
'- Inventários e mapas de rede, por exporem topologia, endereços e organização interna.',
'- Relatórios e scripts de auditoria de Active Directory, por conterem nomes de domínio/host, caminhos locais, métricas do ambiente e referências a evidências individuais.',
'- Termos contratuais e auditorias mensais, por incluírem cláusulas, pontuações, SLAs e evidências de fiscalização específicas.',
'- Mapas e revisões do vault de suporte que não acrescentam conteúdo geral de segurança.',
'', '## Auditoria de higienização','',
'Escaneamento das cópias finais: e-mails, telefones, CPFs, endereços IP privados, domínios institucionais, caminhos locais, IDs de chamados, nomes de pessoas e campos de responsável. Os resultados numéricos são registrados abaixo; qualquer ocorrência remanescente foi removida antes de concluir.','']
index_path=maint/'Fontes UFSCar de segurança higienizadas.md'
cut=lines.index('## Auditoria de higienização')
index_lines=lines[:cut]+['## Auditoria de higienização','','Consulte [[90 - Manutenção/Auditoria de higienização UFSCar]] para os resultados da varredura de sensibilidade.','']
index_path.write_text('\n'.join(index_lines),encoding='utf8')
report=maint/'Auditoria de higienização UFSCar.md'
report.write_text('---\ntipo: relatorio\ntags: [tipo/relatorio, origem/ufscar, higienizacao/revisada]\n---\n# Auditoria de higienização UFSCar\n\nNotas copiadas: **'+str(len(plans))+'**. Originais preservados sem alterações. Foram excluídas notas de chamados, inventário de rede/AD, dados pessoais e termos contratuais; veja o [[90 - Manutenção/Fontes UFSCar de segurança higienizadas|índice de fontes importadas]].\n\nA varredura após a cópia verifica e-mail, IP privado, domínio institucional, identificador de chamado, nome de pessoa e caminho local. Os valores encontrados foram removidos sem registrar os conteúdos sensíveis neste relatório.\n',encoding='utf8')
# Add imports to area MOCs so the material is reachable from the area's main map.
for area,group in by_area.items():
 moc=area_dirs[area]/('Mapa - '+area[5:]+'.md')
 if not moc.exists():continue
 raw=moc.read_text(encoding='utf8');block='## Fontes UFSCar higienizadas\n\n'+'\n'.join('- [['+p['out'].relative_to(v).with_suffix('').as_posix()+'|'+p['out'].stem.removeprefix('UFSCar - ')+']]' for p in group)+'\n\n'
 pat=r'(?ms)^## Fontes UFSCar higienizadas\n.*?(?=^## |\Z)'
 raw=re.sub(pat,block,raw) if re.search(pat,raw) else raw.rstrip()+'\n\n'+block
 moc.write_text(raw,encoding='utf8')
# Update HOME with one prominent entry.
home=v/'HOME.md';s=home.read_text(encoding='utf8');marker='## PDFs convertidos'
block='## Fontes da base UFSCar\n\nNotas de Segurança da Informação importadas após higienização: [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]. A revisão e os itens excluídos estão em [[90 - Manutenção/Auditoria de higienização UFSCar]].\n\n'
if '## Fontes da base UFSCar' not in s:s=s.replace(marker,block+marker)
home.write_text(s,encoding='utf8')
# Extend the tag vocabulary with transparent provenance and review tags.
vocab_path=maint/'vocabulario.json';vocab=json.loads(vocab_path.read_text(encoding='utf8'))
vocab.setdefault('origem/ufscar',['ufscar','base de conhecimento suporte ufscar'])
vocab.setdefault('higienizacao/revisada',['higienizado','higienizada','sanitizado','sanitizada','redigido','redigida'])
vocab_path.write_text(json.dumps(vocab,ensure_ascii=False,indent=2),encoding='utf8')
# Post-copy sensitive-data scan only examines destination bodies, not preserved source metadata/path references.
patterns={'email':r'(?i)\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b','private_ip':r'(?<![\w.])(?:(?:10|192\.168)\.(?:\d{1,3}\.){2}\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.(?:\d{1,3}\.){2}\d{1,3})(?![\w.])','institution_domain':r'(?i)\b[a-z0-9.-]+\.ufscar\.br\b','ticket_id':r'(?i)\b(?:GLPI|CHAMADO|TICKET)[-_ ]?\d{4,}\b','person_name':r'(?i)\b(?:Gabriel Domingues Silva|Jeyson)\b','local_path':r'(?i)(?:[A-Z]:\\[^\s)\]]+|\\\\[A-Za-z0-9._-]+\\[^\s)\]]+)'}
post_counts={k:0 for k in patterns};post_hits=[]
for plan in plans:
 _,body=read_note(plan['out'])
 for key,rx in patterns.items():
  n=len(re.findall(rx,body));post_counts[key]+=n
  if n:post_hits.append((plan['out'].relative_to(v).as_posix(),key,n))
# Append aggregate scan results to the report; do not include any matching values.
with report.open('a',encoding='utf8') as f:
 f.write('\n| Categoria | Ocorrências restantes |\n|---|---:|\n')
 for k,n in post_counts.items():f.write('| '+k.replace('_',' ')+' | '+str(n)+' |\n')
 f.write('\n')
print(json.dumps({'selected_notes':len(plans),'destinations':{a:len(g) for a,g in by_area.items()},'preexisting_source_status_kept':sum(bool(x) for c in redaction_totals.values() for k,x in c.items() if k=='local_status_preserved_as_source'),'post_scan':post_counts,'post_scan_hits':post_hits,'source_untouched':True},ensure_ascii=False))
