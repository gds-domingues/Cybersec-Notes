---
tipo: curso
notion_id: 1c3b843c69aa8155b85edea8d5038c0e
fonte_url: https://app.notion.com/p/1c3b843c69aa8155b85edea8d5038c0e
titulo_original: Software and Data Integrity Failures
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.930Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Software and Data Integrity Failures 1c3b843c69aa8155b85edea8d5038c0e.md
cobertura_conteudo: completa
responsavel: gds_area_08
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa8157bd29e84d52e8609c
- 1c3b843c69aa819780c0f8a1271d446f
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa8157bd29e84d52e8609c
- https://app.notion.com/p/1c3b843c69aa819780c0f8a1271d446f
caminhos_notion_associados:
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
---
# Software and Data Integrity Failures

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

Assunto: Software and Data Integrity Failures
Aula: 16
Status: Done
Tipo: Teórico

# Falhas de integridade de dados de software

**O que é Integridade?**

Ao falar de integridade, nos referimos à capacidade de garantir que uma peça de dados permaneça inalterada. Integridade é essencial na cibersegurança, pois nos preocupamos em manter dados importantes livres de modificações indesejadas ou maliciosas. Por exemplo, imagine que você está baixando o instalador mais recente de um aplicativo. Como você pode ter certeza de que, durante o download, ele não foi modificado ou corrompido por algum erro de transmissão?

Para superar esse problema, muitas vezes você verá um *hash* enviado junto com o arquivo, para que você possa provar que o arquivo baixado manteve sua integridade e não foi modificado durante a transferência. Um *hash* ou *digest* é simplesmente um número que resulta da aplicação de um algoritmo específico sobre um conjunto de dados. Ao ler sobre algoritmos de hashing, você frequentemente encontrará o MD5, SHA1, SHA256, entre outros disponíveis.

Vamos usar o WinSCP como exemplo para entender melhor como podemos usar hashes para verificar a integridade de um arquivo. Se você for ao repositório do Sourceforge, verá que, para cada arquivo disponível para download, há alguns hashes publicados:

![[99 - Anexos/GDS Defence/attachments/91e8db85-34cf-4271-a3cf-3f9143d5b106/image.png]]

**Hashes do WinSCP**

Esses hashes foram pré-calculados pelos criadores do WinSCP para que você possa verificar a integridade do arquivo após baixá-lo. Se baixarmos o arquivo *WinSCP-5.21.5-Setup.exe*, podemos recalcular os hashes e compará-los com os publicados no Sourceforge. Para calcular os diferentes hashes no Linux, podemos usar os seguintes comandos:

**AttackBox**

```bash
user@attackbox$ md5sum WinSCP-5.21.5-Setup.exe
20c5329d7fde522338f037a7fe8a84eb  WinSCP-5.21.5-Setup.exe

user@attackbox$ sha1sum WinSCP-5.21.5-Setup.exe
c55a60799cfa24c1aeffcd2ca609776722e84f1b  WinSCP-5.21.5-Setup.exe

user@attackbox$ sha256sum WinSCP-5.21.5-Setup.exe
e141e9a1a0094095d5e26077311418a01dac429e68d3ff07a734385eb0172bea  WinSCP-5.21.5-Setup.exe
```

Como obtivemos os mesmos hashes, podemos concluir com segurança que o arquivo que baixamos é uma cópia exata do que está no site.

**Falhas de Integridade de Software e Dados**

Essa vulnerabilidade surge de código ou infraestrutura que usa software ou dados sem aplicar qualquer tipo de verificação de integridade. Como não há verificação de integridade, um atacante pode modificar o software ou os dados passados para a aplicação, resultando em consequências inesperadas. Existem principalmente dois tipos de vulnerabilidades nessa categoria:

- **Falhas de Integridade de Software**
- **Falhas de Integridade de Dados**

## Responda as perguntas abaixo:

- [ ]  Leia o conteúdo acima

## Perguntas Extra

1. O que significa integridade em termos de cibersegurança?
2. Por que a integridade é importante quando lidamos com dados importantes?
3. Como um hash pode ajudar a verificar a integridade de um arquivo?
4. Quais são alguns dos algoritmos de hashing mais comuns mencionados no texto?
5. Como os hashes publicados no site do WinSCP ajudam a garantir a integridade do arquivo?
6. O que devemos fazer após baixar um arquivo para verificar sua integridade?
7. Como calcular um hash de um arquivo no Linux?
8. O que significa se o hash calculado de um arquivo for diferente do hash publicado?
9. Quais são as duas categorias principais de falhas de integridade?
10. O que são falhas de integridade de software?
11. O que são falhas de integridade de dados?
12. Como um atacante pode explorar a falta de verificação de integridade em uma aplicação?
13. Por que um arquivo pode ser modificado durante o download?
14. Como a falha em verificar a integridade de dados pode afetar o funcionamento de uma aplicação?
15. Quais são as consequências de não implementar verificações de integridade em software e dados?

1. 1. O que significa integridade em termos de cibersegurança?
2. 2. Por que a integridade é importante quando lidamos com dados importantes?
3. 3. Como um hash pode ajudar a verificar a integridade de um arquivo?
4. 4. Quais são alguns dos algoritmos de hashing mais comuns mencionados no texto?
5. 5. Como os hashes publicados no site do WinSCP ajudam a garantir a integridade do arquivo?
6. 6. O que devemos fazer após baixar um arquivo para verificar sua integridade?
7. 7. Como calcular um hash de um arquivo no Linux?
8. 8. O que significa se o hash calculado de um arquivo for diferente do hash publicado?
9. 9. Quais são as duas categorias principais de falhas de integridade?
10. 10. O que são falhas de integridade de software?
11. 11. O que são falhas de integridade de dados?
12. 12. Como um atacante pode explorar a falta de verificação de integridade em uma aplicação?
13. 13. Por que um arquivo pode ser modificado durante o download?
14. 14. Como a falha em verificar a integridade de dados pode afetar o funcionamento de uma aplicação?
15. 15. Quais são as consequências de não implementar verificações de integridade em software e dados?
