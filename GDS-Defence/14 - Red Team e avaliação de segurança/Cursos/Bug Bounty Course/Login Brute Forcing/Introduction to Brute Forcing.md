---
tipo: curso
notion_id: 1c3b843c69aa817dab7adefaf29bd5fb
fonte_url: https://app.notion.com/p/1c3b843c69aa817dab7adefaf29bd5fb
titulo_original: Introduction to Brute Forcing
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Login Brute Forcing
- Login Brute Notes
tags_originais:
- Introduction
ultima_edicao_origem: '2025-03-27T17:41:19.109Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Login Brute Forcing/Login Brute Notes/Introduction to Brute Forcing 1c3b843c69aa817dab7adefaf29bd5fb.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Login Brute Forcing
---
# Introduction to Brute Forcing

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Login Brute Forcing|Bug Bounty Course]]

Tags: Introduction
Página: 1

### Ataques de Força Bruta: Conceito e Métodos

Um **ataque de força bruta** é um método de tentativa de adivinhação de senhas ou chaves por meio de sondagens automatizadas. Um exemplo de ataque de força bruta é a quebra de senhas. Normalmente, as senhas não são armazenadas em texto claro nos sistemas, mas como valores hash.

### Arquivos que Podem Conter Senhas Hasheadas

Aqui está uma pequena lista de arquivos que podem conter senhas hasheadas:

| **Windows** | **Linux** |
| --- | --- |
| `unattend.xml` | `shadow` |
| `sysprep.inf` | `shadow.bak` |
| `SAM` | `password` |

Como a senha não pode ser calculada de volta a partir do valor hash, o método de força bruta determina os valores hash pertencentes às senhas selecionadas aleatoriamente até que um valor hash corresponda ao valor hash armazenado. Nesse caso, a senha é encontrada. Este método também é chamado de **força bruta offline**. Este módulo focará em **força bruta online** e lidará explicitamente com os formulários de login de sites.

Na maioria dos sites, sempre há uma área de login para administradores, autores e usuários. Além disso, nomes de usuário são frequentemente reconhecíveis nas páginas da web, e senhas complexas são raramente usadas porque são difíceis de lembrar. Portanto, vale a pena usar o método de força bruta online após uma enumeração adequada, se não conseguimos identificar nenhum ponto de entrada inicial.

### Ferramentas e Métodos para Força Bruta de Login

Existem muitas ferramentas e métodos para utilizar na força bruta de login, tais como:

- **Ncrack**
- **wfuzz**
- **medusa**
- **patator**
- **hydra**
- **e outros**

Neste módulo, focaremos principalmente no **hydra**, pois é uma das ferramentas mais comuns e confiáveis disponíveis.

### Tópicos a Serem Discutidos

1. **Força Bruta em Autenticação HTTP Básica**
2. **Força Bruta para Senhas Padrão**
3. **Força Bruta em Formulários de Login**
4. **Força Bruta em Nomes de Usuário**
5. **Criação de Listas de Nomes de Usuário e Senhas Personalizadas com Base em Nosso Alvo**
6. **Força Bruta em Logins de Serviços, como FTP e SSH**
