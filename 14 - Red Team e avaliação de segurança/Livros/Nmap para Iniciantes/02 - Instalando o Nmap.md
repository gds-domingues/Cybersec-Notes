---
tipo: referência
notion_id: 1c3b843c69aa811695fccae9172937de
fonte_url: https://app.notion.com/p/1c3b843c69aa811695fccae9172937de
titulo_original: Instalando o Nmap
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Nmap para Iniciantes
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.958Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/redes
- tecnologia/nmap
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Instalando o Nmap 1c3b843c69aa811695fccae9172937de.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 2
ordem_leitura: 4
---
# 02 - Instalando o Nmap

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/02 - Exercícios extras da parte 2|Prática]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/01 - O que é o Nmap|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/03 - Entendendo a Linha de Comando|Próximo →]]

Capítulo: 2
Parte: 1
Tópico: Introdução ao Nmap

### **Pré-requisitos**

O Nmap é compatível com os principais sistemas operacionais, incluindo Linux, macOS e Windows. Certifique-se de ter permissões administrativas, pois alguns escaneamentos requerem acesso privilegiado.

### **Instalação no Linux**

Na maioria das distribuições Linux, o Nmap pode ser instalado diretamente do gerenciador de pacotes:

```bash
# Debian/Ubuntu
sudo apt update && sudo apt install nmap -y

# Fedora/CentOS/RHEL
sudo dnf install nmap
```

### **Instalação no macOS**

O Nmap pode ser instalado via o **Homebrew**:

```bash
brew install nmap
```

### **Instalação no Windows**

1. Acesse o site oficial: [https://nmap.org](https://nmap.org/).
2. Baixe o instalador correspondente ao Windows.
3. Siga o assistente de instalação e adicione o Nmap ao PATH para facilitar o uso no terminal.

### **Verificando a instalação**

Depois de instalar, abra o terminal e execute:

```bash
nmap --version
```

Você verá a versão instalada e informações adicionais.
