---
tipo: curso
notion_id: 1c3b843c69aa817ca8b1ee7d1c791878
fonte_url: https://app.notion.com/p/1c3b843c69aa817ca8b1ee7d1c791878
titulo_original: Protocols and Servers
caminho_original:
- GDS Defence
- Cursos
- Reconn
- Nova base de dados
tags_originais:
- Protocols
ultima_edicao_origem: '2025-03-27T17:39:22.968Z'
tags:
- area/inteligencia-de-ameacas-e-osint
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/protocolos-de-rede
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Reconn/Untitled/Protocols and Servers 1c3b843c69aa817ca8b1ee7d1c791878.md
cobertura_conteudo: completa
responsavel: gds_area_18
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Reconn
modulo: Aulas e materiais
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Protocols and Servers

[[18 - Inteligência de ameaças e OSINT/Cursos/Reconn/00 - Curso - Reconn#Aulas e materiais|Reconn]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Protocols

Muitos outros protocolos padrões são de interesse para atacantes. Por exemplo, o **Server Message Block (SMB)** oferece acesso compartilhado a arquivos e impressoras entre redes, sendo um alvo interessante. No entanto, o objetivo desta sala é fornecer um bom conhecimento de alguns **protocolos comuns** e como eles funcionam por baixo dos panos. Uma única sala ou até mesmo um módulo completo não consegue cobrir todos os protocolos de rede.

É importante lembrar os **números de portas padrão** dos protocolos comuns. Para conveniência, os serviços que abordamos estão listados na tabela abaixo, organizados em ordem alfabética.

### Protocolos e suas portas

| **Protocolo** | **Porta TCP** | **Aplicação(s)** | **Segurança de Dados** |
| --- | --- | --- | --- |
| **FTP** | 21 | Transferência de Arquivos | Texto claro (Cleartext) |
| **FTPS** | 990 | Transferência de Arquivos | Criptografado (Encrypted) |
| **HTTP** | 80 | Web mundial (WWW) | Texto claro (Cleartext) |
| **HTTPS** | 443 | Web mundial (WWW) | Criptografado (Encrypted) |
| **IMAP** | 143 | Email (MDA) | Texto claro (Cleartext) |
| **IMAPS** | 993 | Email (MDA) | Criptografado (Encrypted) |
| **POP3** | 110 | Email (MDA) | Texto claro (Cleartext) |
| **POP3S** | 995 | Email (MDA) | Criptografado (Encrypted) |
| **SFTP** | 22 | Transferência de Arquivos | Criptografado (Encrypted) |
| **SSH** | 22 | Acesso Remoto e Transferência de Arquivos | Criptografado (Encrypted) |
| **SMTP** | 25 | Email (MTA) | Texto claro (Cleartext) |
| **SMTPS** | 465 | Email (MTA) | Criptografado (Encrypted) |
| **Telnet** | 23 | Acesso Remoto | Texto claro (Cleartext) |

Uma ferramenta muito eficiente para realizar ataques de senha é o **Hydra**, que pode ser executada no terminal. A seguir, um resumo de suas principais opções:

### Opções do Hydra

| **Opção** | **Explicação** |
| --- | --- |
| **-l username** | Fornece o nome de login |
| **-P WordList.txt** | Especifica a lista de senhas a ser usada |
| **server service** | Define o endereço e serviço a ser atacado |
| **-s PORT** | Usa em caso de porta de serviço não padrão |
| **-V ou -vV** | Mostra as combinações de login e senha testadas |
| **-d** | Exibe saída de depuração se o verbose não ajudar |
