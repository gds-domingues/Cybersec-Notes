---
tipo: curso
notion_id: 1c3b843c69aa81a1a5caefb5b2e4d9cd
fonte_url: https://app.notion.com/p/1c3b843c69aa81a1a5caefb5b2e4d9cd
titulo_original: Navigate Linux and read file content
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Tools of the Trade: Linux and SQL IV'
- Module III
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.847Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tecnologia/linux
- estudo/aula
- tema/sistemas-operacionais
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Tools of the Trade Linux and SQL IV/Module III/Navigate Linux and read file content 1c3b843c69aa81a1a5caefb5b2e4d9cd.md
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 03 - Sistemas e endpoints
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 04 - Linux e SQL · Módulo III
areas_relacionadas:
- area/sistemas-e-endpoints
---
# Navigate Linux and read file content

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo III|Google Cybersecurity Certificate]]  ·  [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]

1. **Introdução**
    - Neste guia, você aprenderá comandos essenciais do Linux para navegar no sistema de arquivos usando o Bash e explorará técnicas para ler o conteúdo de arquivos.

---

1. **Padrão de Hierarquia do Sistema de Arquivos (FHS)**
    - O FHS organiza os dados no Linux, definindo como diretórios, conteúdos e armazenamento são estruturados no sistema operacional.
    - *Ilustração:* A hierarquia flui a partir do diretório raiz, ramificando-se em subdiretórios.
    
    **Conceitos Chave:**
    
    - **Caminho do Arquivo:** Descreve a localização de um arquivo, com níveis separados por barra inclinada (/).
    - **Diretório Raiz:** O diretório de nível mais alto, sempre representado por **`/`**.
    
    **Diretórios Padrão do FHS:**
    
    ![[99 - Anexos/GDS Defence/attachments/f57c78f5-c741-4e48-a9f3-e791bf683aca/Untitled.png]]
    
    - **`/home`**: Cada usuário possui um diretório pessoal.
    - **`/bin`**: Arquivos binários e executáveis.
    - **`/etc`**: Armazena arquivos de configuração do sistema.
    - **`/tmp`**: Armazena arquivos temporários, frequentemente visados por invasores.
    - **`/mnt`**: Armazena mídias como pen drives e discos rígidos.
    
    **Dica Profissional:** Use **`man hier`** para explorar o FHS e seus diretórios padrão.
    

---

1. **Subdiretórios Específicos do Usuário**
    - Sob **`/home`**, usuários individuais como "analista" e "analista2".
    
    **Principais Conceitos:**
    
    - **Caminho com Tilde (~):** Representa o diretório home do usuário, como em **`/home/analista/logs`** também sendo representado como **`~/logs`**.
    
    **Navegação:**
    
    - Utilize caminhos absolutos ou relativos para navegar para subdiretórios específicos.

---

1. **Comandos-Chave para Navegar no Sistema de Arquivos**
    - Os seguintes comandos do Linux são essenciais: **`pwd`**, **`ls`** e **`cd`**.
    
    **`pwd`:**
    
    - Exibe o diretório de trabalho atual.
    
    **`ls`:**
    
    - Mostra os nomes de arquivos e diretórios no diretório de trabalho atual.
        - *Nota:* Pode aceitar argumentos para listar conteúdos de outros diretórios.
    
    **`cd`:**
    
    - Navega entre diretórios.
        - *Dica:* Use **`cd ..`** para subir um nível na estrutura de arquivos.

---

1. **Comandos Comuns para Ler Conteúdo de Arquivos**
    - Os seguintes comandos do Linux são úteis para ler o conteúdo de arquivos: **`cat`**, **`head`**, **`tail`** e **`less`**.
    
    **`cat`:**
    
    - Exibe o conteúdo completo de um arquivo.
    
    **`head`:**
    
    - Mostra as primeiras linhas de um arquivo (padrão: 10 linhas).
        - *Dica:* Use **`head -n`** para especificar o número de linhas.
    
    **`tail`:**
    
    - Exibe as últimas linhas de um arquivo (padrão: 10 linhas).
        - *Dica:* Útil para ler informações mais recentes em arquivos de log.
    
    **`less`:**
    
    - Retorna o conteúdo de um arquivo uma página de cada vez, permitindo navegação fácil.
    
    **Controles do Teclado com `less`:**
    
    - Barra de Espaço: Avança uma página.
    - **`b`**: Retrocede uma página.
    - Seta para Baixo: Avança uma linha.
    - Seta para Cima: Retrocede uma linha.
    - **`q`**: Sai e retorna à janela anterior.

---

1. **Principais Pontos**
    - É crucial para os analistas de segurança dominar a navegação no Linux e no sistema de arquivos do FHS.
    - Comandos-chave incluem **`pwd`**, **`ls`** e **`cd`**.
    - A leitura de conteúdo de arquivos é uma habilidade vital na profissão de segurança, realizada com comandos como **`cat`**, **`head`**, **`tail`** e **`less`**.
