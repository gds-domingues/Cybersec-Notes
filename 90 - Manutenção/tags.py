"""Visualize com python -B tags.py. Use --aplicar para atualizar tags e o índice."""
import argparse, os,sys,re,unicodedata
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(os.environ['LOCALAPPDATA'])/'GDS-Obsidian-MCP/python'))
import yaml
def slug(valor):
 return re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFKD',str(valor).lower()).encode('ascii','ignore').decode()).strip('-')
sinonimos={'tema/threat-intelligence':'tema/inteligencia-de-ameacas','tema/criptografia-aplicada':'tema/criptografia','tema/autenticacao-e-federacao':'tema/autenticacao','tema/seguranca':'','tema/trabalho-academico':'','tema/documento-academico':'','tema/curadoria':'','tema/cobertura':'','tema/formacao-e-exercicios':'','tema/siem':'tecnologia/siem','tema/linux':'tecnologia/linux','tema/python':'tecnologia/python','tema/windows':'tecnologia/windows','origem/gds-defense':'origem/gds-defence','tema/pericia-digital':'tema/forense','tema/forense-digital':'tema/forense','tema/governanca':'tema/risco-e-governanca'}
def padronizar(rel,m):
 folder=rel.split('/')[0]
 a=slug(folder[5:])if re.match(r'^\d\d - ',folder)else ('coordenacao' if rel=='AGENTS.md' else 'inicio-e-mapas')
 tags=['area/'+a,'tipo/'+slug(m.get('tipo')or 'documentação')]
 for t in m.get('tags',[])or []:
  if not isinstance(t,str):continue
  t=sinonimos.get(t.strip('# '),t)
  if t and not t.startswith(('tipo/','pasta/','importacao/','area/','estado/','grafo/')):tags.append(t)
 if m.get('papel_estudo'):tags.append('estudo/'+m['papel_estudo'])
 if m.get('visao_grafo'):tags.append('grafo/'+m['visao_grafo'])
 return list(dict.fromkeys(tags))
def mapa(contagem):
 campos=[('grafo','Gráfico'),('estudo','Percursos'),('area','Áreas'),('tema','Assuntos'),('tecnologia','Tecnologias'),('origem','Origens'),('tipo','Tipos de nota'),('github','GitHub'),('higienizacao','Revisão de fontes')]
 out=['# Mapa de tags','[[HOME|Início]] · [[00 - Início e mapas/Acervo de estudo.base|Acervo de estudo]] · [[90 - Manutenção/Ferramenta de tags|Manutenção das tags]]','Use a busca do Obsidian com '+chr(96)+'tag:#estudo/trabalho tag:#tema/forense'+chr(96)+' para combinar filtros. Os números indicam quantas notas ativas usam cada tag. A lista exclui anexos e os dois modelos de criação.',' · '.join('[[#'+s+']]' for t,s in campos if any(a.startswith(t+'/')for a in contagem))]
 for prefix,heading in campos:
  lista=[t for t in contagem if t.startswith(prefix+'/')]
  if not lista:continue
  out+=['## '+heading,'\n'.join('- '+chr(96)+'#'+t+chr(96)+' · '+str(contagem[t]) for t in sorted(lista,key=lambda x:(-contagem[x],x)))]
 return '\n\n'.join(out)+'\n'
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--aplicar',action='store_true');aplicar=parser.parse_args().aplicar
 root=Path(__file__).resolve().parents[1]
 if os.name=='nt':root=Path('\\\\?\\'+str(root))
 c=Counter();diff=0;fila=[]
 for p in root.rglob('*.md'):
  rel=p.relative_to(root).as_posix()
  if rel in ('90 - Manutenção/Modelos de estudo/Sessão de estudo.md','90 - Manutenção/Modelos de estudo/Ficha temática.md'):continue
  if rel.startswith(('.','99 - ')):continue
  s=p.read_text(encoding='utf-8-sig')
  if not s.startswith('---\n'):continue
  h,b=s[4:].split('\n---\n',1);m=yaml.safe_load(h) or {}
  t=padronizar(rel,m);c.update(t)
  if m.get('tags')!=t:
   m['tags']=t
   h=yaml.safe_dump(m,allow_unicode=True,sort_keys=False,width=2000).rstrip()
  fila.append((p,s,h,b))
 for p,s,h,b in fila:
  if p.name=='Mapa de tags.md':b=mapa(c)
  novo='---\n'+h+'\n---\n'+b
  if novo==s:continue
  diff+=1
  if aplicar:p.write_text(novo,encoding='utf8')
 print(len(fila),'notas,',len(c),'tags,',diff,'mudanças' if aplicar else 'mudanças propostas')

