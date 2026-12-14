---
tipo: curso
notion_id: 1c3b843c69aa8152991cc3107f9b5d5c
fonte_url: https://app.notion.com/p/1c3b843c69aa8152991cc3107f9b5d5c
titulo_original: Blind SSRF
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Server-side Attacks
- Server-side Attack Notes
tags_originais:
- SSRF
ultima_edicao_origem: '2025-03-27T17:43:37.472Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Server-side Attacks/Server-side Attack Notes/Blind SSRF 1c3b843c69aa8152991cc3107f9b5d5c.md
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
modulo: Server-side Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Blind SSRF

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Server-side Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: SSRF
Página: 5

### Identificando SSRF Cega

Em muitas vulnerabilidades SSRF do mundo real, a resposta não é exibida diretamente para nós. Essas instâncias são chamadas de vulnerabilidades SSRF cegas porque não podemos ver a resposta. Portanto, todos os vetores de exploração discutidos nas seções anteriores não estão disponíveis para nós porque todos eles dependem de podermos inspecionar a resposta. Portanto, o impacto das vulnerabilidades SSRF cegas é geralmente significativamente menor devido aos vetores de exploração severamente restritos.

### Identificando SSRF Cega

A aplicação web de exemplo se comporta exatamente como na seção anterior. Podemos confirmar a vulnerabilidade SSRF da mesma maneira que fizemos antes, fornecendo uma URL para um sistema sob nosso controle e configurando um listener `netcat`:

```bash
Gabriel D@htb[/htb]$ nc -lnvp 8000

listening on [any] 8000 ...
connect to [172.17.0.1] from (UNKNOWN) [172.17.0.2] 32928
GET /index.php HTTP/1.1
Host: 172.17.0.1:8000
Accept: */*
```

No entanto, se tentarmos apontar a aplicação web para si mesma, podemos observar que a resposta não contém a resposta HTML da requisição forçada; em vez disso, apenas nos informa que a data está indisponível. Portanto, esta é uma vulnerabilidade SSRF cega:

![[99 - Anexos/GDS Defence/attachments/e2b60be2-819d-4b0d-9b99-e4f81642e37d/Untitled.png]]

### Explorando SSRF Cega

Explorar vulnerabilidades SSRF cegas é geralmente severamente limitado em comparação com vulnerabilidades SSRF não cegas. No entanto, dependendo do comportamento da aplicação web, ainda podemos realizar uma varredura de portas local (restrita) do sistema, desde que a resposta seja diferente para portas abertas e fechadas. Neste caso, a aplicação web responde com "Algo deu errado!" para portas fechadas:

![[99 - Anexos/GDS Defence/attachments/1e3a2eb4-e138-4ba0-a9cf-cb5910042395/Untitled.png]]

No entanto, se uma porta estiver aberta e responder com uma resposta HTTP válida, obtemos uma mensagem de erro diferente:

![[99 - Anexos/GDS Defence/attachments/bdff49eb-5df4-4686-abca-a9739bb54841/Untitled.png]]

Dependendo de como a aplicação web captura erros inesperados, podemos não ser capazes de identificar serviços em execução que não respondem com respostas HTTP válidas. Por exemplo, não conseguimos identificar o serviço MySQL em execução usando essa técnica:

![[99 - Anexos/GDS Defence/attachments/fb708e76-528c-43d8-bf17-e559898a6df1/Untitled.png]]

Além disso, embora não possamos ler arquivos locais como antes, podemos usar a mesma técnica para identificar arquivos existentes no sistema de arquivos. Isso ocorre porque a mensagem de erro é diferente para arquivos existentes e não existentes, assim como difere para portas abertas e fechadas:

![[99 - Anexos/GDS Defence/attachments/27ceb229-9c77-4ad1-b986-9760efd98753/Untitled.png]]

Para arquivos inválidos, a mensagem de erro é diferente:

![[99 - Anexos/GDS Defence/attachments/e4c0571b-9a25-4b30-8a5b-35050230c371/Untitled.png]]
