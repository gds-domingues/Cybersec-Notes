---
tipo: curso
notion_id: 1c3b843c69aa8165be51ec7b1415e140
fonte_url: https://app.notion.com/p/1c3b843c69aa8165be51ec7b1415e140
titulo_original: Web Fuzzing
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Attacking Web Applications with Ffuf
- Ffuf Notes
tags_originais:
- Introduction
ultima_edicao_origem: '2025-03-27T17:41:19.108Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/Web Fuzzing 1c3b843c69aa8165be51ec7b1415e140.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Attacking Web Applications with Ffuf
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Web Fuzzing

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Introduction
Página: 2

### Começando com Fuzzing de Diretórios usando Ffuf

Vamos começar aprendendo o básico de como usar o ffuf para fuzzing de websites em busca de diretórios. Execute o exercício na questão abaixo e visite a URL que nos é fornecida. Você verá o seguinte website:

![[99 - Anexos/GDS Defence/attachments/4e83044a-5aff-486b-9c6e-ea7d9fc16bc7/Untitled.png]]

O website não possui links para qualquer outra página, nem nos dá informações que possam nos levar a mais páginas. Portanto, parece que nossa única opção é 'fuzzar' o website.

### Fuzzing

O termo fuzzing se refere a uma técnica de teste que envia vários tipos de entrada de usuário para uma interface específica para estudar como ela reagiria. Se estivéssemos fuzzando para vulnerabilidades de injeção SQL, enviaríamos caracteres especiais aleatórios para ver como o servidor reage. Se estivéssemos fuzzando para um estouro de buffer, enviaríamos cadeias longas e aumentaríamos seu comprimento para ver se e quando o binário falharia.

Normalmente, utilizamos listas de palavras predefinidas de termos comumente usados para cada tipo de teste de fuzzing web para ver se o servidor web os aceitaria. Isso é feito porque os servidores web geralmente não fornecem um diretório de todos os links e domínios disponíveis (a menos que estejam terrivelmente configurados), então teríamos que verificar vários links e ver quais retornam páginas. Por exemplo, se visitarmos [https://www.hackthebox.eu/doesnotexist](https://www.hackthebox.eu/doesnotexist), receberemos um código HTTP 404 Not Found e veremos a página:

```arduino
https://www.hackthebox.eu/doesnotexist
```

![[99 - Anexos/GDS Defence/attachments/175843ac-1092-427d-a01a-fe9c5100f975/Untitled.png]]

No entanto, se visitarmos uma página que existe, como /login, receberemos a página de login e obteremos um código HTTP 200 OK, e veremos a página:

```arduino
https://www.hackthebox.eu/login
```

![[99 - Anexos/GDS Defence/attachments/f36c3d8f-88cd-47df-989f-838ca3e9d209/Untitled.png]]

Esta é a ideia básica por trás do fuzzing web para páginas e diretórios. No entanto, não podemos fazer isso manualmente, pois levaria muito tempo. É por isso que existem ferramentas que fazem isso automaticamente, de forma eficiente e muito rápida. Tais ferramentas enviam centenas de requisições por segundo, estudam o código de resposta HTTP e determinam se a página existe ou não. Assim, podemos determinar rapidamente quais páginas existem e então examiná-las manualmente para ver seu conteúdo.

### Wordlists

Para determinar quais páginas existem, devemos ter uma wordlist contendo palavras comumente usadas para diretórios e páginas web, muito semelhante a um ataque de dicionário de senha, que discutiremos mais tarde no módulo. Embora isso não revele todas as páginas sob um site específico, já que algumas páginas têm nomes aleatórios ou únicos, geralmente retorna a maioria das páginas, alcançando uma taxa de sucesso de até 90% em alguns sites.

Não precisamos reinventar a roda criando manualmente essas wordlists, pois foram feitos grandes esforços para pesquisar na web e determinar as palavras mais comumente usadas para cada tipo de fuzzing. Algumas das wordlists mais comumente usadas podem ser encontradas no repositório GitHub SecLists, que categoriza wordlists em vários tipos de fuzzing, incluindo senhas comumente usadas, que utilizaremos posteriormente para Brute Forcing de Senhas.

Dentro de nossa PwnBox, podemos encontrar todo o repositório SecLists disponível em /opt/useful/SecLists. A wordlist específica que utilizaremos para fuzzing de diretórios e páginas é outra wordlist comumente usada chamada directory-list-2.3, e está disponível em várias formas e tamanhos. Podemos encontrar aquela que estaremos utilizando em:

```bash
Gabriel D@htb[/htb]$ locate directory-list-2.3-small.txt
/opt/useful/SecLists/Discovery/Web-Content/directory-list-2.3-small.txt
```

Dica: Ao examinar esta wordlist, você notará que ela contém comentários de direitos autorais no início, que podem ser considerados parte da wordlist e poluem os resultados. Podemos usar o seguinte no ffuf para eliminar essas linhas com a flag `-ic`.

Espero que isso lhe dê uma compreensão clara de como o ffuf pode ser utilizado efetivamente para fuzzing de diretórios web.
