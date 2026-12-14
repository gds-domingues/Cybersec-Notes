---
tipo: projeto
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/projeto
- github/codigo
- origem/github
- github/repositorio
- tema/aprendizado-de-maquina
- tema/seguranca-web
- tecnologia/python
- origem/gds-defence
responsavel: gds_area_27
cobertura_conteudo: completa
estado_pendencia: sem_pendencias_identificadas
pendencias: []
estado_importacao: referencia
revisao_tecnica: nao_aplicavel
notion_id: 432b843c69aa81f880aef9c24e2c0b57
fonte_url: https://app.notion.com/p/432b843c69aa81f880aef9c24e2c0b57
titulo_original: Detecção de Vulnerabilidades em Código com Machine Learning
reconstruido_em: '2026-12-13'
github_id: '885543292'
github_repositorio: MachineLearning-CodeAnalysis
github_conta: gds-domingues
github_url: https://github.com/gds-domingues/MachineLearning-CodeAnalysis
github_fork: false
github_visibilidade: publico
github_branch: main
github_commit: f3639f4c9eb70dc6327794cae7870d33a4e2ad9f
github_data_commit: '2024-11-12'
github_consulta: '2026-12-13'
github_licenca: MIT
github_linguagem: Python
github_vinculo: link_no_notion
github_tema: Aprendizado de máquina
github_recuperado: true
aliases:
- MachineLearning-CodeAnalysis
codigo_github_projeto: MachineLearning-CodeAnalysis
codigo_github_arquivos:
- src/jsonextract.py
codigo_github_estado: integral
codigo_github_revisao: f3639f4c9eb70dc6327794cae7870d33a4e2ad9f
codigo_github_data: '2026-12-13'
github_codigo: parcial
github_verificado_em: '2026-12-13'
---
# Detecção de Vulnerabilidades em Código com Machine Learning

<!-- github-gds -->
## Projeto no GitHub

Estudo sobre classificação de amostras de código por aprendizado de máquina. A estrutura separa dados, modelos e fontes. A leitura proposta aborda qualidade de avaliação e revisão humana.

[gds-domingues/MachineLearning-CodeAnalysis](https://github.com/gds-domingues/MachineLearning-CodeAnalysis) · [Documentação da revisão](https://github.com/gds-domingues/MachineLearning-CodeAnalysis/blob/f3639f4c9eb70dc6327794cae7870d33a4e2ad9f/README.md) · [Revisão f3639f4c](https://github.com/gds-domingues/MachineLearning-CodeAnalysis/commit/f3639f4c9eb70dc6327794cae7870d33a4e2ad9f)

Ramo **main** · Commit de **12/11/2024** · Linguagem principal **Python** · Licença **MIT**.

Ficha reconstituída em 13/12/2026 pelo [vínculo original do Notion](https://app.notion.com/p/432b843c69aa81f880aef9c24e2c0b57). O resumo descreve o repositório na revisão indicada.

### Prática sugerida

Faça uma ficha de avaliação do conjunto de dados. Indique quais divisões poderiam misturar exemplos aparentados entre treino e avaliação.

**Entrega** · Uma lista de verificações com procedência, separação dos conjuntos, distribuição de classes e custo de um erro de classificação.

### Conexões para estudar

- **Leitura** · [[27 - Segurança de IA e aprendizado de máquina/Modelos de linguagem/CodeEnhancer  Aprimoramento de código Python gerado por LLM por meio da integração de SAST e ajuste fino|CodeEnhancer e revisão de código]]
- **Complemento** · [[27 - Segurança de IA e aprendizado de máquina/Cursos/Inteligência Artificial para Cibersegurança/Problemas Comuns ao Aplicar IA em Cibersegurança|Problemas Comuns ao Aplicar IA em Cibersegurança]]
- **Projetos relacionados** · [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Machine Learning to detect Malicious URLs|ML-URL]] · [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Machine Learning based Password Strength Classification|Password-Strength]]

[[00 - Início e mapas/Projetos|Índice de projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base do GitHub]] · [[27 - Segurança de IA e aprendizado de máquina/Mapa - Segurança de IA e aprendizado de máquina|Mapa da área]] · [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Mapa mental - Aprendizado de máquina|Mapa da pasta]]
**Código no acervo** · Importado o utilitário de organização de exemplos. As amostras vulneráveis e a automação de descoberta de vulnerabilidades ficaram fora da cópia. [[90 - Manutenção/Sincronização GitHub e Obsidian|Ver registro da integração]].

<!-- fim-github-gds -->

<!-- gds-git:fontes -->
## Código do GitHub

### jsonextract.py

[`src/jsonextract.py`](https://github.com/gds-domingues/MachineLearning-CodeAnalysis/blob/f3639f4c9eb70dc6327794cae7870d33a4e2ad9f/src/jsonextract.py) · `f7a7acb4cb3c`

```python
import os
import json

# Diretório onde está o repositório clonado
BASE_DIR = 'algorithms-python'
OUTPUT_FILE = 'data/safe_code_examples.json'

def extract_functions(file_path):
    functions = []
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    
    function_code = ""
    recording = False

    for line in lines:
        if line.strip().startswith("def "):  # Início de uma função
            if recording:
                functions.append(function_code.strip())
                function_code = ""
            recording = True
        if recording:
            function_code += line

    if function_code:  # Adiciona a última função capturada
        functions.append(function_code.strip())

    return functions

def collect_safe_codes():
    safe_code_examples = []

    # Percorre todos os arquivos no diretório do repositório clonado
    for root, _, files in os.walk(BASE_DIR):
        for file in files:
            if file.endswith('.py'):  # Apenas arquivos Python
                file_path = os.path.join(root, file)
                functions = extract_functions(file_path)
                for func in functions:
                    safe_code_examples.append({
                        "description": "Function from The Algorithms repository",
                        "code": func,
                        "label": "seguro"
                    })
    
    # Salvar como JSON
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(safe_code_examples, f, indent=4)

    print(f"Arquivo de códigos seguros salvo em: {OUTPUT_FILE}")

if __name__ == "__main__":
    collect_safe_codes()
```

^gh-ab6502123a3d25

### Material anterior da nota
<!-- fim-gds-git:fontes -->
