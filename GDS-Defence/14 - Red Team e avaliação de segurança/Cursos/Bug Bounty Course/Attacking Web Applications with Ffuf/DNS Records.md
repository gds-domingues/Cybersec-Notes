---
tipo: curso
notion_id: 1c3b843c69aa8130973ed90f9432664b
fonte_url: https://app.notion.com/p/1c3b843c69aa8130973ed90f9432664b
titulo_original: DNS Records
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
- Domain Fuzzing
ultima_edicao_origem: '2025-03-27T17:41:19.108Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- tecnologia/dns
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/DNS Records 1c3b843c69aa8130973ed90f9432664b.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Bug Bounty Course
modulo: Attacking Web Applications with Ffuf
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# DNS Records

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Domain Fuzzing
Página: 6

### Configurando e Acessando o Subdomínio academy.htb

Depois de acessarmos a página em /blog, recebemos uma mensagem informando que o painel de administração foi movido para academy.htb. Se tentarmos visitar o site diretamente no navegador, recebemos um erro de conexão, indicando que o navegador não consegue resolver o endereço.

![[99 - Anexos/GDS Defence/attachments/b0388ee4-9db1-4fcb-be0c-16af05940113/Untitled.png]]

Isso ocorre porque os exercícios no HTB não são sites públicos acessíveis por qualquer pessoa, mas sim sites locais dentro do HTB. Os navegadores entendem como acessar IPs diretamente, mas para URLs como academy.htb, eles tentam resolver o nome no arquivo /etc/hosts local ou no sistema DNS público. Como academy.htb não está listado em nenhum dos lugares, a conexão falha.

Para resolver esse problema, podemos adicionar uma entrada no arquivo /etc/hosts com o seguinte comando:

### Registros DNS

```bash
Gabriel D@htb[/htb]$ sudo sh -c 'echo "SERVER_IP  academy.htb" >> /etc/hosts'
```

Agora podemos visitar o site academy.htb no navegador, lembrando de incluir a PORTA na URL:

```arduino
http://academy.htb:PORT
```

![[99 - Anexos/GDS Defence/attachments/b51718d8-06f4-4d2c-956f-c7f4a8fcca8c/Untitled.png]]

No entanto, mesmo ao acessar academy.htb, o conteúdo do site é o mesmo que acessar o IP diretamente, indicando que academy.htb é o mesmo domínio que testamos até agora. Podemos verificar isso visitando /blog/index.php e verificando se podemos acessar a página.

Durante nossos testes neste IP, não encontramos informações sobre admin ou painéis, mesmo após um scan recursivo completo em nosso alvo. Portanto, neste caso, começaremos a procurar subdomínios sob '*.academy.htb' para ver se encontramos algo, que é o que tentaremos na próxima seção.

Espero que isso esclareça como configurar e acessar o subdomínio academy.htb após adicionar uma entrada ao arquivo /etc/hosts.
