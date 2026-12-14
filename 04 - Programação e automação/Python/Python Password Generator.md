---
tipo: projeto
notion_id: 1c3b843c69aa810aa8e0e9bd08185a16
fonte_url: https://app.notion.com/p/1c3b843c69aa810aa8e0e9bd08185a16
titulo_original: Python Password Generator
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
tags_originais:
- Python tool
ultima_edicao_origem: '2025-03-27T17:38:26.282Z'
tags:
- area/programacao-e-automacao
- tipo/projeto
- github/revisado
- github/codigo
- origem/github
- github/repositorio
- tema/autenticacao
- github/em-colecao
- origem/gds-defence
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_04
estado_pendencia: sem_pendencias_identificadas
pendencias: []
github_id: '844327717'
github_repositorio: Password_Generator
github_conta: gds-domingues
github_url: https://github.com/gds-domingues/Password_Generator
github_fork: false
github_visibilidade: publico
github_branch: main
github_commit: 3e422f4cd27ada1e1814f95010ca3ab5817254e0
github_data_commit: '2024-08-19'
github_consulta: '2026-12-13'
github_licenca: MIT
github_linguagem: Python
github_vinculo: codigo_equivalente
github_tema: Identidade
github_recuperado: false
github_colecoes:
- Cybersec-Tools
- Cybersec-Notes
aliases:
- Password_Generator
codigo_github_projeto: Password_Generator
codigo_github_arquivos:
- password_generator.py
codigo_github_estado: existente
codigo_github_revisao: 3e422f4cd27ada1e1814f95010ca3ab5817254e0
codigo_github_data: '2026-12-13'
github_codigo: existente
github_verificado_em: '2026-12-13'
github_associacao_revisada: true
---
# Python Password Generator

<!-- github-gds -->
## Projeto no GitHub

O gerador em Python serve de exemplo para discutir os requisitos de criação de credenciais e o tratamento de saídas sensíveis ao longo do ciclo de vida da conta.

[gds-domingues/Password_Generator](https://github.com/gds-domingues/Password_Generator) · [Documentação da revisão](https://github.com/gds-domingues/Password_Generator/blob/3e422f4cd27ada1e1814f95010ca3ab5817254e0/README.md) · [Revisão 3e422f4c](https://github.com/gds-domingues/Password_Generator/commit/3e422f4cd27ada1e1814f95010ca3ab5817254e0)

Ramo **main** · Commit de **19/08/2024** · Linguagem principal **Python** · Licença **MIT**.

**Revisão da associação em 13/12/2026** · A árvore sintática do bloco existente coincide com a versão do repositório sem considerar comentários e documentação. O bloco foi reaproveitado. [[90 - Manutenção/Sincronização GitHub e Obsidian|Ver critérios da comparação]].

Também aparece em [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança|Cybersec-Tools]] em `Password-Generator` e [[00 - Início e mapas/Projetos/Notas da Faculdade de Segurança da Informação|Cybersec-Notes]] em `Projetos/Password-Generator`. A comparação entre coleções considera os identificadores dos arquivos de código na data da consulta.

### Prática sugerida

Defina critérios de aceitação para um gerador fictício. Discuta como separar os resultados de testes dos dados usados em contas reais.

**Entrega** · Uma lista de critérios para geração, armazenamento, exibição acidental e recuperação. Evite registrar valores reais.

### Conexões para estudar

- **Leitura** · [[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/07 - Senhas|Senhas]]
- **Complemento** · [[04 - Programação e automação/Cursos/Python Introdutório/00 - Curso - Python Introdutório|Python Introdutório]]
- **Projetos relacionados** · [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Machine Learning based Password Strength Classification|Password-Strength]] · [[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]]

[[00 - Início e mapas/Projetos|Índice de projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base do GitHub]] · [[04 - Programação e automação/Mapa - Programação e automação|Mapa da área]] · [[04 - Programação e automação/Python/Mapa mental - Python|Mapa da pasta]]
<!-- fim-github-gds -->

<!-- gds-git:fontes -->
## Código do GitHub

### password_generator.py

[`password_generator.py`](https://github.com/gds-domingues/Password_Generator/blob/3e422f4cd27ada1e1814f95010ca3ab5817254e0/password_generator.py) · `ec6200380272`

[[#^gh-9d909aae714521|Ver o bloco já presente nesta nota]]
<!-- fim-gds-git:fontes -->


### This repository contains a simple Python script to generate random passwords. The script allows you to create strong passwords with a mix of uppercase and lowercase letters, digits, and special characters.

## How It Works

The script defines a function called <code>generate_password</code> that takes an optional parameter <code>length</code>, which determines the length of the generated password. The function uses Python's <code>random</code> module to randomly select characters from a set that includes:

- Uppercase letters (A-Z)
- Lowercase letters (a-z)
- Digits (0-9)
- Special characters (!, @, #, etc.)

By default, the password length is set to 12 characters, but you can specify a different length when calling the function.

## Example Usage

Here's how you can use the script to generate a 16-character password:

```py
import random
import string

def generate_password(length=12):
    # Define the character set: letters, digits, and punctuation
    characters = string.ascii_letters + string.digits + string.punctuation

    # Generate a random password using the character set
    password = ''.join(random.choice(characters) for i in range(length))

    return password

# Example usage:
password = generate_password(16)  # Generate a 16-character password
print(f"Generated Password: {password}")
```

^gh-9d909aae714521

## Propriedades no Notion

- **Tags** — ["Python tool"]

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa810aa8e0e9bd08185a16)
