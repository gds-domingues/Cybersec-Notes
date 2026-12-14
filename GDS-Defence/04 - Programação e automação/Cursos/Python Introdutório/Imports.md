---
tipo: curso
notion_id: 1c3b843c69aa81fa90a3eff5c3333109
fonte_url: https://app.notion.com/p/1c3b843c69aa81fa90a3eff5c3333109
titulo_original: Imports
caminho_original:
- GDS Defence
- Cursos
- Python Introdutório
- Teoria e exercícios em Python
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:45:32.033Z'
tags:
- area/programacao-e-automacao
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/linguagens-e-algoritmos
- tecnologia/python
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Python Introdutório/Teoria e exercícios em Python/Imports 1c3b843c69aa81fa90a3eff5c3333109.md
cobertura_conteudo: completa
responsavel: gds_area_04
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa81cc8305d1c52d867f38
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81cc8305d1c52d867f38
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Teoria e exercícios em Python
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Python Introdutório
modulo: Aulas e materiais
---
# Imports

[[04 - Programação e automação/Cursos/Python Introdutório/00 - Curso - Python Introdutório#Aulas e materiais|Python Introdutório]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Em Python, podemos importar bibliotecas, que são uma coleção de arquivos que contêm funções. Pense em importar uma biblioteca como importar funções que você pode usar e que já foram escritas para você. Por exemplo, existe uma biblioteca "date" que lhe dá acesso a centenas de funções diferentes para qualquer coisa relacionada a data e hora.

```python
import datetime
current_time = datetime.datetime.now()
print(current_time)
```

Usamos a palavra-chave `import` para importar outras bibliotecas. Em Python, usamos o nome da biblioteca importada para referenciar suas funções. No exemplo acima, importamos `datetime` e depois acessamos o método `.now()` chamando `library_name.method_name()`. Copie e cole o exemplo acima no editor de código.

Aqui estão algumas bibliotecas populares que podem ser úteis em scripts para pentesters:

- **Request** - biblioteca HTTP simples.
- **Scapy** - envia, captura, disseca e cria pacotes de rede.
- **Pwntools** - uma biblioteca de desenvolvimento de exploit e para desafios CTF.

Muitas dessas bibliotecas já estão integradas na linguagem de programação; no entanto, bibliotecas escritas por outros programadores e que não estão instaladas na sua máquina podem ser instaladas usando um aplicativo chamado **pip**, que é o gerenciador de pacotes do Python. Suponha que você queira instalar a biblioteca "scapy" (que permite criar seus próprios pacotes em código e enviá-los para outras máquinas); você a instala primeiro executando o comando `pip install scapy`, após o qual você pode importar a biblioteca `scapy` em seu programa.

---

**Explicação Didática:**

1. **Importando Bibliotecas:** Importar uma biblioteca significa trazer um conjunto de funções que já foram escritas para que você as use. Em Python, usamos a palavra-chave `import` para fazer isso.
2. **Acessando Funções da Biblioteca:** Após importar uma biblioteca, acessamos suas funções usando o nome da biblioteca seguido por um ponto e o nome da função. No exemplo `datetime.datetime.now()`, estamos chamando a função `now()` da biblioteca `datetime`.
3. **Bibliotecas Úteis para Pentesters:**
    - **Request:** Uma biblioteca simples para fazer requisições HTTP, útil para interagir com servidores e APIs.
    - **Scapy:** Permite criar, manipular e enviar pacotes de rede, essencial para análise de redes e pentests.
    - **Pwntools:** Ferramenta poderosa para desenvolvimento de exploits e desafios CTF.
4. **Instalando Bibliotecas com Pip:** Para instalar bibliotecas externas (não incluídas na instalação padrão do Python), usamos o comando `pip install library_name`. `pip` é o gerenciador de pacotes do Python, facilitando a instalação de bibliotecas criadas por outros programadores.

# Exercício

Crie um programa que:

1. Importe a biblioteca `datetime`.
2. Crie uma função chamada `exibir_hora_atual()` que exiba a data e hora atual no formato `Ano-Mês-Dia Hora:Minuto:Segundo`.
3. No código principal, chame a função `exibir_hora_atual()` para exibir a data e hora atual.

**Exemplo de Saída Esperada:**

```
Data e hora atuais: 2023-10-01 14:30:45
```

### Dicas:

- Use `datetime.datetime.now()` para obter a data e hora atuais.
- Use o método `strftime()` para formatar a data e hora no formato desejado, como `"%Y-%m-%d %H:%M:%S"`.

Esse exercício ajuda a praticar a importação de bibliotecas, a criação de funções e a formatação de dados em Python.
