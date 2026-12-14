---
tipo: curso
notion_id: 1c3b843c69aa8195899fd40afe9c91ac
fonte_url: https://app.notion.com/p/1c3b843c69aa8195899fd40afe9c91ac
titulo_original: Command Injection
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.929Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Command Injection 1c3b843c69aa8195899fd40afe9c91ac.md
cobertura_conteudo: completa
responsavel: gds_area_08
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa812184c3f244cfab711e
- 1c3b843c69aa8198a134c58a0eef7de7
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa812184c3f244cfab711e
- https://app.notion.com/p/1c3b843c69aa8198a134c58a0eef7de7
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
# Command Injection

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

Assunto: Injection
Aula: 8
Status: Done
Tipo: Prático

**Injeção de Comando**

A injeção de comando ocorre quando o código no lado do servidor (como PHP) em uma aplicação web faz uma chamada para uma função que interage diretamente com o console do servidor. Uma vulnerabilidade de injeção permite que um atacante aproveite essa chamada para executar comandos arbitrários do sistema operacional no servidor. As possibilidades para o atacante a partir daí são infinitas: ele pode listar arquivos, ler seus conteúdos, executar comandos básicos para fazer reconhecimento no servidor ou o que mais desejar, como se estivesse sentado na frente do servidor e digitando comandos diretamente na linha de comando.

Uma vez que o atacante tenha uma base no servidor web, ele pode começar a enumeração usual dos seus sistemas e procurar maneiras de se mover lateralmente.

**Exemplo de Código**

Vamos considerar um cenário: a MooCorp começou a desenvolver uma aplicação web para arte em ASCII de vacas com texto personalizável. Enquanto procurava maneiras de implementar o app, eles encontraram o comando `cowsay` no Linux, que faz exatamente isso! Em vez de programar uma aplicação web completa e a lógica necessária para fazer vacas "falarem" em ASCII, eles decidiram escrever um código simples que chama o comando `cowsay` do console do sistema operacional e envia o conteúdo de volta para o site.

Vamos analisar o código que eles usaram para seu app. Veja se consegue identificar por que a implementação deles é vulnerável à injeção de comando. Discutiremos isso a seguir.

```php
<?php
    if (isset($_GET["mooing"])) {
        $mooing = $_GET["mooing"];
        $cow = 'default';

        if(isset($_GET["cow"]))
            $cow = $_GET["cow"];

        passthru("perl /usr/bin/cowsay -f $cow $mooing");
    }
?>
```

Em termos simples, o trecho acima faz o seguinte:

- Verifica se o parâmetro "mooing" está definido. Se estiver, a variável `$mooing` recebe o que foi passado no campo de entrada.
- Verifica se o parâmetro "cow" está definido. Se estiver, a variável `$cow` recebe o valor passado através do parâmetro.
- O programa então executa a função `passthru("perl /usr/bin/cowsay -f $cow $mooing");`. A função `passthru` simplesmente executa um comando no console do sistema operacional e envia a saída de volta para o navegador do usuário. Você pode ver que nosso comando é formado pela concatenação das variáveis `$cow` e `$mooing` no final. Como podemos manipular essas variáveis, podemos tentar injetar comandos adicionais usando truques simples. Se quiser, você pode ler a documentação sobre `passthru()` no site do PHP para mais informações sobre a função em si.

![[99 - Anexos/GDS Defence/attachments/3c2afe47-bca4-40a1-9869-da33de1d5b11/image.png]]

**Exploração da Injeção de Comando**

Agora que sabemos como a aplicação funciona "por trás das cortinas", podemos tirar proveito de um recurso do bash chamado "comandos inline" para abusar do servidor cowsay e executar qualquer comando arbitrário que quisermos. O bash permite que você execute comandos dentro de outros comandos. Isso é útil por muitas razões, mas no nosso caso, será usado para injetar um comando dentro do servidor cowsay para ser executado.

Para executar comandos inline, você só precisa colocá-los no seguinte formato: `$(seu_comando_aqui)`. Se o console detectar um comando inline, ele o executará primeiro e depois usará o resultado como parâmetro para o comando externo. Veja o seguinte exemplo, que executa `whoami` como um comando inline dentro de um comando `echo`:

![[99 - Anexos/GDS Defence/attachments/318f4963-f6f0-4137-9d93-09714b75055d/image.png]]

**Comandos Inline**

Voltando ao servidor cowsay, aqui está o que aconteceria se enviássemos um comando inline para a aplicação web:

![[99 - Anexos/GDS Defence/attachments/36742873-592a-4ec5-9462-d94c149d47e6/image.png]]

**Enviando nosso payload**
Como a aplicação aceita qualquer entrada nossa, podemos injetar um comando inline que será executado e usado como parâmetro para o `cowsay`. Isso fará com que nossa vaca diga o que quer que o comando retorne! Caso você não esteja tão familiarizado com o Linux, aqui estão alguns outros comandos que você pode querer experimentar:

- `whoami`
- `id`
- `ifconfig`/`ip addr`
- `uname -a`
- `ps -ef`

Para completar as perguntas abaixo, navegue até `http://MACHINE_IP:82/` e explore o servidor cowsay.

---

## Responda as perguntas abaixo:

### Qual arquivo de texto estranho está no diretório raiz do site?

Primeiramente abrimos os site com ip da máquina que estamos testando, nesse caso, usaremos o navegador para acessar o ip 10.10.145.49:82

![[99 - Anexos/GDS Defence/attachments/431fb1bd-c8db-4a4d-ac93-bf9e4bd79fd8/image.png]]

Com isso, iremos executar  o command injection na caixa de pesquisa para visualizar os arquivos presentes no site. Como mostrado no material de apoio, usaremos **$(seu_comando_aqui), no caso, usaremos o “ls” para listar os arquivos no site:**

![[99 - Anexos/GDS Defence/attachments/bb38b50c-1c69-4925-8044-72c33aae46d3/image.png]]

Com isso, descobrimos um arquivo estranho chamado drpepper.txt, inserimos no campo de resposta, e completamos a primeira pergunta

### Quantos usuários não-root/não-serviço/não-daemon existem?

Ainda no site, vamos fazer uma nova pesquisa com command inection, entretanto agora precisamos listar os serviços, com isso, o comando “ps” pode ser o ideal para listarmos os serviços rodando na aplicação, vamos tentar listar esses serviços, como apresentado na imagem a seguir:

![[99 - Anexos/GDS Defence/attachments/b5b27dae-62b8-4f4d-bf35-7da17726c0d9/image.png]]

Percebemos que há 0 usuários non-root, non-service, non-daemon existentes

### Como qual usuário este aplicativo está sendo executado?

Novamente precisamos executar um novo command injection com o whoami para descobrir qual usuário está rodando a aplicação como na imagem a seguir:

![[99 - Anexos/GDS Defence/attachments/4c284d11-63d7-42cf-96f3-0c536393faf5/image.png]]

verificamos que o o usuário apache é quem está executando os comandos

### Qual shell está definido para o usuário?

Novamente inserindo o command injection na aplicação com comando $(cat /etc/passwd), como mostrado na imagem a seguir:

![[99 - Anexos/GDS Defence/attachments/a6d68999-1c98-4b00-810b-1c4b361d3f06/image.png]]

Percebemos que a shell está sendo executada em /sbin/nologin/

### Qual versão do Alpine Linux está sendo executada?

   Por fim, para encontrarmos a versão do Linux, executamos um novo command injection com o comando $(cat /etc/os-release) para verificação como na imagem a seguir:

![[99 - Anexos/GDS Defence/attachments/ad962f01-4c90-4b3d-8778-805c1ad755a1/image.png]]

Com isso, temos que a versão é a 3.16.0

Agora temos todas as respostas desse capítulo de command injection:

![[99 - Anexos/GDS Defence/attachments/247120f4-43de-4b13-8a7f-7817c216ac67/image.png]]

## **Perguntas Extra**

1. O que é injeção de comando?
2. Qual função PHP foi usada no exemplo para executar comandos do sistema operacional?
3. Como o atacante pode se beneficiar de uma vulnerabilidade de injeção de comando?
4. Quais são os perigos de permitir que usuários forneçam entrada diretamente para o console do servidor?
5. O que a função `passthru()` faz no contexto de injeção de comandos?
6. Por que a concatenação de variáveis na função `passthru()` é perigosa?
7. O que são "comandos inline" no bash e como eles podem ser usados em injeções de comando?
8. Como a aplicação web da MooCorp pode ser explorada usando comandos inline?
9. Dê um exemplo de comando inline que pode ser usado para explorar a vulnerabilidade no exemplo dado.
10. Como você poderia proteger a aplicação da MooCorp contra injeção de comando?
11. Quais são alguns comandos Linux básicos que um atacante poderia executar em um servidor vulnerável?
12. O que o comando `whoami` retorna e como ele pode ser útil para um invasor?
13. Como o comando `ifconfig` pode ser utilizado em um ataque de injeção de comando?
14. O que significa "pivotar" dentro de um sistema após obter controle inicial?
15. Quais outras funções do PHP, além de `passthru()`, poderiam ser vulneráveis a injeção de comando?
