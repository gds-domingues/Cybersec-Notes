---
tipo: curso
notion_id: 1c3b843c69aa81e1bd8cdb72d0aa1fe7
fonte_url: https://app.notion.com/p/1c3b843c69aa81e1bd8cdb72d0aa1fe7
titulo_original: Software Integrity Failures
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Uma Semana de CyberSec
- Dias
- Básico de Pentest Web
- OWASP Top 10
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:42:53.901Z'
tags:
- area/fundamentos-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/principios-de-seguranca
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Uma Semana de CyberSec/Dias/Básico de Pentest Web/OWASP Top 10/Software Integrity Failures 1c3b843c69aa81e1bd8cdb72d0aa1fe7.md
cobertura_conteudo: completa
responsavel: gds_area_01
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Uma Semana de CyberSec
modulo: Aulas e materiais
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Software Integrity Failures

[[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec#Aulas e materiais|Uma Semana de CyberSec]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Assunto: Software and Data Integrity Failures
Aula: 17
Status: Done
Tipo: Teórico

# Falhas de Integridade de Software

Suponha que você tenha um site que utiliza bibliotecas de terceiros armazenadas em servidores externos, fora do seu controle. Embora isso possa parecer um pouco estranho, na verdade, é uma prática comum. Como exemplo, podemos citar o **jQuery**, uma biblioteca de JavaScript bastante usada. Se você quiser, pode incluir o jQuery no seu site diretamente dos servidores deles, sem precisar baixar a biblioteca, incluindo a seguinte linha no código HTML do seu site:

```html
<script src="https://code.jquery.com/jquery-3.6.1.min.js"></script>
```

Quando um usuário acessa o seu site, o navegador lê o código HTML e baixa o jQuery a partir da fonte externa especificada.

![[99 - Anexos/GDS Defence/attachments/174bc6c5-3fa4-4574-a5ed-f2a46da7432d/image.png]]

O problema surge quando um atacante consegue hackear o repositório oficial do jQuery e altera o conteúdo do arquivo [**https://code.jquery.com/jquery-3.6.1.min.js**](https://code.jquery.com/jquery-3.6.1.min.js) para injetar código malicioso. Como resultado, qualquer pessoa que visitar o seu site vai baixar e executar esse código malicioso em seu navegador sem saber. Isso configura uma **falha de integridade de software**, já que o seu site não realiza nenhuma verificação para garantir que a biblioteca de terceiros não foi modificada.

Navegadores modernos permitem que você especifique um **hash** junto ao URL da biblioteca, de forma que o código da biblioteca só seja executado se o hash do arquivo baixado corresponder ao valor esperado. Esse mecanismo de segurança é chamado de **Subresource Integrity (SRI)**, e você pode ler mais sobre ele em outras fontes.

A forma correta de incluir a biblioteca no código HTML seria utilizar o SRI e incluir um hash de integridade, para que, caso um atacante consiga modificar a biblioteca, qualquer cliente que acessar o seu site não execute a versão modificada. Veja como isso deve aparecer no HTML:

```html
<script src="https://code.jquery.com/jquery-3.6.1.min.js" integrity="sha256-o88AwQnZB+VDvE9tvIXrMQaPlFFSUTR+nldQm1LuPXQ=" crossorigin="anonymous"></script>
```

Você pode acessar [**https://www.srihash.org/**](https://www.srihash.org/) para gerar hashes para qualquer biblioteca, caso seja necessário.

### Resumo

Essa prática de utilizar bibliotecas de terceiros sem verificação de integridade pode expor seu site a riscos. A implementação do SRI é uma maneira de garantir que o código que os usuários estão executando seja legítimo e não tenha sido alterado por um atacante.

## Responda as perguntas abaixo

### Qual a hash SHA-256 do **`https://code.jquery.com/jquery-1.12.4.min.js`**?

Apenas acessamos o site indicado “srihash” e colar o link na caixa do site e temos a hash que procuramos:

![[99 - Anexos/GDS Defence/attachments/1d4bdc56-e325-41d1-8ae5-e3a6300cefaa/image.png]]
