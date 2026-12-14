"""Atualiza apenas o corpo dos mapas gerados, do Atlas e do Inventário.
Na pasta 90 - Manutenção, use python -B atualizar_mapas.py para a prévia.
Acrescente --aplicar para salvar. Os mapas manuais e as Bases ficam intactos.
"""
import argparse
from collections import Counter, defaultdict
import html
import os
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import quote

sys.path.insert(0, str(Path(os.environ.get("LOCALAPPDATA", ".")) / "GDS-Obsidian-MCP/python"))
import yaml

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--aplicar", action="store_true", help="Gravar os corpos que mudaram")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
vault = os.environ.get("GDS_NOME_VAULT") or root.name
if os.name == "nt" and str(root)[1:3] == ":\\":
    root = Path("\\\\?\\" + str(root))
inicio = root / "00 - Início e mapas"
atlas = inicio / "Atlas de mapas mentais.md"
inventario = root / "90 - Manutenção/Inventário de mapas.md"
centrais = [inicio / (n + ".md") for n in ("Biblioteca", "Cursos", "Faculdade")]
areas = sorted(p for p in root.iterdir() if re.match(r"^(?:[01]\d|2[0-8]|90) - ", p.name)
               and p.is_dir() and not p.is_symlink())
meta, cabecalhos, originais = {}, {}, {}
bases = {}
loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
frente = re.compile(rb"\A(?:\xef\xbb\xbf)?---[ \t]*\r?\n(.*?)^(?:---|\.\.\.)[ \t]*(\r?\n|\Z)", re.M | re.S)
tipos = {"pasta": "Pastas", "colecao-trabalhos": "Coleções de trabalhos",
         "trabalho": "Trabalhos individuais", "conteudo": "Conteúdo temático",
         "disciplina": "Disciplinas", "curso": "Cursos", "livro": "Livros"}
papeis = {"indice-livro": ("Livros", "obra"), "indice-curso": ("Cursos", "curso"),
          "indice-disciplina": ("Disciplinas", "disciplina")}


def relativo(p):
    return p.relative_to(root).as_posix()


def ordena(s):
    return unicodedata.normalize("NFKD", str(s).casefold()).encode("ascii", "ignore")


def area_de(p):
    return root / p.relative_to(root).parts[0]


def gerado(p):
    return meta[p].get("tipo") == "mapa-mental" and meta[p].get("origem_mapa") == "gerado"


def classe(p):
    return str(meta[p].get("tipo_mapa") or "outro")


def ler_estrutura():
    for area in areas:
        for p in sorted(area.rglob("*")):
            if p.is_symlink() or any(x.startswith(".") for x in p.relative_to(root).parts):
                continue
            if p.name == "Catálogo - " + p.parent.name + ".base" and p.is_file():
                bases[p.parent] = p
            if p.suffix.lower() != ".md" or not p.is_file():
                continue
            raw = p.read_bytes()
            m = frente.match(raw)
            data = yaml.load(m[1].decode("utf8"), Loader=loader) if m else {}
            meta[p] = data if isinstance(data, dict) else {}
            if gerado(p) or p in (atlas, inventario):
                if not m:
                    raise SystemExit("Cabeçalho ausente em " + relativo(p))
                cabecalhos[p] = m[0]
                originais[p] = raw
    if atlas not in meta or inventario not in meta:
        raise SystemExit("Atlas ou inventário ausente. Nenhum arquivo foi criado.")


def nome(s):
    return re.sub(r"\s+", " ", re.sub(r"[\[\]\x60|*_<>]", " ", str(s))).strip()


def wiki(p, rotulo):
    destino = relativo(p.with_suffix("") if p.suffix.lower() == ".md" else p)
    return "[[" + destino + "|" + nome(rotulo) + "]]"


def no(p, rotulo):
    rotulo = html.escape(nome(rotulo))
    uri = "obsidian://open?vault=" + quote(vault, safe="") + "&file=" + quote(relativo(p), safe="")
    return "[" + rotulo + "](" + uri + ")"


def plural(n, singular, plural):
    return f"{n} {singular if n == 1 else plural}"


ler_estrutura()
mapas = [p for p in meta if meta[p].get("tipo") == "mapa-mental"]
por_area = defaultdict(list)
por_pasta = {}
disciplinas = {}
for p, dados in meta.items():
    if dados.get("papel_estudo") == "indice-disciplina" and dados.get("disciplina"):
        disciplinas[str(dados["disciplina"])] = p
for p in mapas:
    por_area[area_de(p)].append(p)
    if gerado(p):
        if p.parent in por_pasta:
            raise SystemExit("Mais de um mapa gerado na mesma pasta. Revise " + relativo(p.parent))
        por_pasta[p.parent] = p


def mapa_acima(d):
    return next((por_pasta[a] for a in d.parents if a in por_pasta), None)


# Cada nota tem um único mapa de pasta mais próximo. Uma coleção se abre pelo índice.
filhos, colecoes = defaultdict(list), defaultdict(lambda: defaultdict(list))
materiais, trabalhos = defaultdict(lambda: defaultdict(list)), defaultdict(lambda: defaultdict(list))
for d, p in por_pasta.items():
    pai = mapa_acima(d)
    if pai:
        filhos[pai].append(p)
for p, dados in meta.items():
    mapa = mapa_acima(p)
    if not mapa or p in (atlas, inventario) or p in centrais or p.stem == "AGENTS":
        continue
    tipo = dados.get("tipo")
    papel = dados.get("papel_estudo")
    if papel in papeis:
        titulo, campo = papeis[papel]
        colecoes[mapa][titulo].append((p, str(dados.get(campo) or p.stem)))
    elif tipo == "trabalho-academico":
        nome_disciplina = str(dados.get("disciplina") or p.parent.name)
        trabalhos[mapa][nome_disciplina].append(p)
    elif tipo in ("mapa-mental", "agente", "mapa", "pdf-convertido"):
        continue
    elif dados.get("obra") or dados.get("curso"):
        continue
    else:
        pasta = p.relative_to(mapa.parent).parts
        grupo = pasta[0] if len(pasta) > 1 else "Nesta pasta"
        materiais[mapa][grupo].append(p)


def entrada_area(d):
    if d == inicio:
        return inicio / "Mapa geral.md"
    if d.name.startswith("90 - "):
        return inventario
    return next((p for p in meta if p.parent == d and p.name.startswith("Mapa - ")
                 and meta[p].get("tipo") == "mapa"), None)


def corpo_mapa(p):
    d = p.parent
    pai = mapa_acima(d)
    area = area_de(p)
    eixo = entrada_area(area)
    titulo = d.name
    if d != area:
        titulo += " · " + area.name[5:]
    linhas = ["# " + titulo, ""]
    nav = []
    if pai:
        nav.append(wiki(pai, "Voltar a " + pai.parent.name))
    else:
        nav.append(wiki(atlas, "Atlas"))
        if eixo in meta:
            nav.append(wiki(eixo, "Mapa geral" if eixo.parent == inicio else
                            "Inventário" if eixo == inventario else "Guia da área"))
    if d in bases:
        nav.append(wiki(bases[d], "Base da pasta"))
    linhas += [" · ".join(nav), ""]
    arvore = ["# " + nome(titulo)]
    secoes = []

    def ramo(titulo, itens, *, listar=False, limite=6):
        if not itens:
            return
        arvore.append("## " + nome(titulo))
        for alvo, rotulo in itens[:limite]:
            arvore.append("- " + no(alvo, rotulo))
        if len(itens) > limite:
            arvore.append("- Mais " + str(len(itens) - limite) + (" na lista abaixo" if listar else " na Base"))
        if listar:
            secoes.extend(["## " + titulo, ""])
            secoes.extend("- " + wiki(alvo, rotulo) for alvo, rotulo in itens)
            secoes.append("")

    if d == inicio:
        ramo("Coleções", [(c, c.stem) for c in centrais if c in meta], listar=True)
    pastas = sorted(filhos[p], key=lambda x: ordena(x.parent.name))
    if pastas:
        ramo("Subpastas", [(c, c.parent.relative_to(d).as_posix()) for c in pastas], listar=True)
    for grupo, itens in sorted(colecoes[p].items()):
        if grupo == "Disciplinas" and d == inicio and centrais[2] in meta:
            ramo(grupo, [(centrais[2], plural(len(itens), "disciplina", "disciplinas"))])
        else:
            ramo(grupo, sorted(itens, key=lambda it: ordena(it[1])), listar=True)
    if trabalhos[p]:
        destinos = []
        for disc, grupo in sorted(trabalhos[p].items(), key=lambda it: ordena(it[0])):
            grupo.sort(key=lambda nota: (nota.name.upper().startswith("AT"), ordena(nota.name)))
            label = disc + " · " + plural(len(grupo), "trabalho", "trabalhos")
            if disc in disciplinas:
                destinos.append((disciplinas[disc], label))
            else:
                destinos.extend((item, disc + " · " + item.stem) for item in grupo)
        ramo("Prática por disciplina", destinos, listar=True)
    for grupo, itens in sorted(materiais[p].items(), key=lambda it: ordena(it[0])):
        itens = sorted(itens, key=lambda x: ordena(x.name))
        mostrar = len(itens) <= 4 or (grupo != "Nesta pasta" and d not in bases)
        ramo(grupo + " (" + str(len(itens)) + ")", [(x, x.stem) for x in itens],
             listar=mostrar, limite=5)
    if d in bases:
        ramo("Consulta", [(bases[d], "Ver todo o material desta pasta")])
    if len(arvore) == 1:
        ramo("Navegação", [(pai or atlas, "Voltar ao mapa superior" if pai else "Atlas")])
    linhas += ["\x60\x60\x60markmap", *arvore, "\x60\x60\x60", "", *secoes]
    return "\n".join(linhas).rstrip() + "\n"


def resumo():
    gerados = Counter(classe(p) for p in mapas if gerado(p))
    manuais = Counter(classe(p) for p in mapas if meta[p].get("origem_mapa") == "manual")
    outros = Counter(classe(p) for p in mapas if not gerado(p) and meta[p].get("origem_mapa") != "manual")
    linha = ["| Tipo | Gerados | Manuais | Sem classificação de origem | Total |" if outros else
             "| Tipo | Gerados | Manuais | Total |",
             "|---|---:|---:|---:|---:|" if outros else "|---|---:|---:|---:|"]
    def registro(rotulo, g, m, o):
        return "| " + rotulo + f" | {g} | {m} | " + (f"{o} | " if outros else "") + str(g+m+o) + " |"
    for t in sorted(set(gerados)|set(manuais)|set(outros), key=lambda t: ordena(tipos.get(t,t))):
        linha.append(registro(tipos.get(t,t), gerados[t], manuais[t], outros[t]))
    linha.append(registro("**Total**", sum(gerados.values()),sum(manuais.values()),sum(outros.values())))
    return linha


def corpo_atlas():
    linhas = ["# Atlas de mapas mentais", "", " · ".join(
        wiki(x, x.stem) for x in [inicio / "Mapa geral.md", *centrais, inventario] if x in meta), "",
        "Abra a área para ver suas subpastas, coleções e Base local. A contagem ao lado de cada área inclui os mapas detalhados e exclui o próprio mapa de entrada.",
        ""]
    grupos = [(0,4,"Início e fundamentos"), (5,11,"Arquitetura, aplicações e dados"),
              (12,18,"Vulnerabilidades, defesa e inteligência"), (19,24,"Incidentes, governança e pessoas"),
              (25,28,"Sistemas especializados e segurança física"), (90,90,"Manutenção")]
    for a,b,titulo in grupos:
        entradas = []
        for area in areas:
            if not a <= int(area.name[:2]) <= b:
                continue
            principal = por_pasta.get(area)
            lista = por_area[area]
            if not lista:
                continue
            manuais = sum(meta[m].get("origem_mapa") == "manual" for m in lista)
            quantidade = len(lista) - int(bool(principal))
            alvo = principal or entrada_area(area)
            rotulo = wiki(alvo, area.name) if alvo in meta else area.name
            detalhe = plural(quantidade, "mapa detalhado", "mapas detalhados")
            if manuais:
                detalhe += " · " + plural(manuais, "manual", "manuais")
            entradas.append("- " + rotulo + " — " + detalhe)
        if entradas:
            linhas.extend(["## " + titulo, "", *entradas, ""])
    linhas += ["## Cobertura", "", "Mapas mentais das áreas 00 a 28 e da manutenção (90). Os anexos ficam fora desta contagem.", "", *resumo()]
    return "\n".join(linhas) + "\n"


def corpo_inventario():
    linhas = ["# Inventário de mapas mentais", "", wiki(atlas, "Abrir o Atlas"), "",
              "O inventário cobre as áreas 00 a 28 e a manutenção (90). Cada mapa aparece uma vez. A atualização preserva os mapas manuais.", "", *resumo(), ""]
    for area in areas:
        lista = por_area[area]
        if not lista: continue
        linhas.extend(["## " + area.name, ""])
        for origem, rotulo in [("gerado","Gerados"),("manual","Manuais"),("outro","Origem não classificada")]:
            def orig(p):
                o = meta[p].get("origem_mapa")
                return o if o in ("gerado","manual") else "outro"
            grupo = [x for x in lista if orig(x) == origem]
            if not grupo: continue
            linhas.extend(["### " + rotulo + " (" + str(len(grupo)) + ")", ""])
            for p in sorted(grupo, key=lambda x:(x.parent != area, ordena(relativo(x)))):
                caminho = p.parent.relative_to(area).as_posix()
                if gerado(p):
                    label = "Mapa da área" if p.parent == area else caminho
                else:
                    label = (caminho + " · " if p.parent != area else "") + p.stem.removeprefix("Mapa mental - ")
                linhas.append("- " + wiki(p, label) + " — " + classe(p).replace("-", " "))
            linhas.append("")
    return "\n".join(linhas).rstrip() + "\n"


planos = {p: corpo_mapa(p) for p in por_pasta.values()}
planos.update({atlas: corpo_atlas(), inventario: corpo_inventario()})
mudancas = {}
for p, corpo in planos.items():
    cab = cabecalhos[p]
    fim = b"\r\n" if b"\r\n" in cab else b"\n"
    final = cab + (b"" if cab.endswith(b"\n") else fim) + corpo.encode("utf8").replace(b"\n",fim)
    if final != originais[p]:
        mudancas[p] = final
print("Mapas mentais", len(mapas), "| gerados", len(por_pasta), "| manuais",
      sum(meta[p].get("origem_mapa") == "manual" for p in mapas))
print("Arquivos a atualizar", len(mudancas), "(inclui Atlas e inventário quando houver mudanças)")
for p in mudancas:
    print("  " + relativo(p))
if args.aplicar:
    for p in mudancas:
        if p.read_bytes() != originais[p]:
            raise SystemExit("Arquivo alterado durante a leitura. Repita a atualização de " + relativo(p))
    for p, final in mudancas.items():
        with p.open("r+b") as f:
            f.write(final)
            f.truncate()
    print("Arquivos atualizados", len(mudancas))
else:
    print("Prévia concluída. Use --aplicar para gravar.")

