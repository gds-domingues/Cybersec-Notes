---
tipo: referência
notion_id: 1c3b843c69aa817f8302eb005500ef3e
fonte_url: https://app.notion.com/p/1c3b843c69aa817f8302eb005500ef3e
titulo_original: Capítulo 17
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Fundamentos de Scripting em Python para Hackers
ultima_edicao_origem: '2025-03-27T17:47:12.852Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- tecnologia/python
- estudo/capitulo
- tema/sistemas-operacionais
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Linux Basics for Hackers/Capítulo 17 1c3b843c69aa817f8302eb005500ef3e.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa81d0b151f6d599c1e362
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81d0b151f6d599c1e362
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 17
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 34
---
# 17 - Fundamentos de Scripting em Python para Hackers

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/17 - Exercícios e respostas do capítulo 17|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/16 - Automatizando Tarefas com Agendamento de Jobs|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/18 - Conclusão|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Fundamentos de Scripting em Python para Hackers
Capítulo: 17

### Capítulo 17: Fundamentos de Scripting em Python para Hackers

Habilidades básicas de scripting são essenciais para se tornar um hacker avançado. Sem essas habilidades, um hacker iniciante que simplesmente utiliza ferramentas criadas por terceiros permanecerá limitado ao status de "script kiddie". O conhecimento de uma linguagem de scripting permite ao hacker criar suas próprias ferramentas, adaptá-las a novas situações e evitar a detecção por sistemas de antivírus e detecção de intrusão (IDS).

Neste capítulo, vamos explorar a linguagem de programação Python, a preferida dos hackers. Ferramentas populares como **sqlmap**, **scapy**, **Social-Engineer Toolkit (SET)** e muitas outras foram escritas em Python devido à sua flexibilidade e vasto conjunto de bibliotecas.

### Instalando Módulos em Python

Quando você instala Python, ele vem com um conjunto de bibliotecas padrão que fornecem uma ampla gama de funcionalidades. No entanto, pode ser necessário instalar módulos de terceiros para aumentar as capacidades do Python. O Python usa um gerenciador de pacotes chamado **pip** (Pip Installs Packages) para instalar e gerenciar esses pacotes.

Para instalar o pip no Python 3 no Kali Linux, use o seguinte comando:

```arduino
kali > apt-get install python3-pip
```

Agora, você pode instalar módulos a partir do repositório de pacotes do Python com o seguinte comando:

```php
9kali > pip3 install <nome_do_pacote>
```

Veja a **Figura 17-1** mostrando a instalação de um pacote Python.

**Figura 17-1**: Instalando pacotes Python com pip.

### Iniciando com Python

Agora que você configurou o ambiente de trabalho, podemos criar scripts simples em Python. Python usa um formato de indentação específico para agrupar blocos de código, diferentemente de outras linguagens onde a formatação é mais flexível. Isso significa que a indentação correta é crucial para o funcionamento do código.

Aqui está um exemplo básico de script em Python:

```python
#!/usr/bin/python3

name="Hackers-Arise"
print ("Saudações de " + name + " para todos os hackers do mundo!")
```

Este script imprime uma saudação no terminal, como mostrado na **Figura 17-2**.

**Figura 17-2**: Executando um script Python básico.

Salve esse arquivo como `saudacoes.py`, torne-o executável com o comando `chmod`, e execute-o:

```bash
kali > chmod +x saudacoes.py
kali > ./saudacoes.py
```

### Trabalhando com Variáveis

Uma variável é uma das estruturas mais básicas em qualquer linguagem de programação. Ela armazena dados que podem ser usados e manipulados ao longo do programa. Em Python, uma variável pode armazenar diferentes tipos de dados, como números inteiros, strings, listas e dicionários.

Aqui está um exemplo de script que utiliza diferentes tipos de variáveis:

```python
#!/usr/bin/python3

texto = "Hackers-Arise"
inteiro = 12
decimal = 3.1415
lista = [1, 2, 3, 4, 5]
dicionario = {'chave': 'valor'}

print (texto)
print (inteiro)
print (decimal)
```

Esse script ilustra o uso de strings, números inteiros, números decimais e listas, conforme visto na **Figura 17-3**.

**Figura 17-3**: Script Python utilizando variáveis e tipos de dados.

### Comentários em Python

Comentários são usados em scripts para adicionar explicações ou notas, sem interferir na execução do código. Em Python, os comentários são indicados pelo símbolo `#` para comentários de linha única, ou três aspas `"""` para comentários de múltiplas linhas.

Exemplo:

```python
#!/usr/bin/python3
"""
Este é um comentário de múltiplas linhas.
Ele será ignorado pelo interpretador Python.
"""
print("Hackers-Arise é o melhor lugar para aprender hacking!")
```

### Funções

Funções são blocos de código que executam tarefas específicas. Python possui diversas funções embutidas, como `print()` e `len()`, mas você também pode criar suas próprias funções para executar tarefas personalizadas.

Aqui está um exemplo de função personalizada:

```python
#!/usr/bin/python3

def saudacao(nome):
    print ("Saudações, " + nome)

saudacao("Hackers-Arise")
```

Esse script define uma função `saudacao()` que exibe uma mensagem no terminal, como mostrado na **Figura 17-4**.

**Figura 17-4**: Exemplo de função personalizada em Python.
