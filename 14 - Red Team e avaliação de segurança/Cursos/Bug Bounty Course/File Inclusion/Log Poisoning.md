---
tipo: curso
notion_id: 1c3b843c69aa813d85dac075688f6460
fonte_url: https://app.notion.com/p/1c3b843c69aa813d85dac075688f6460
titulo_original: Log Poisoning
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- File Inclusion
- File Inclusion Notes
tags_originais:
- Remote Code Execution
ultima_edicao_origem: '2025-03-27T17:41:10.476Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Inclusion/File Inclusion Notes/Log Poisoning 1c3b843c69aa813d85dac075688f6460.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: File Inclusion
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Log Poisoning

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Inclusion|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Remote Code Execution
Página: 8

**Execução de Código PHP via Inclusão de Arquivos**

Vimos nas seções anteriores que, se incluirmos qualquer arquivo que contenha código PHP, ele será executado, desde que a função vulnerável tenha privilégios de execução. Os ataques que discutiremos nesta seção baseiam-se no mesmo conceito: escrever código PHP em um campo que controlamos e que é registrado em um arquivo de log (ou seja, envenenar/contaminar o arquivo de log) e, em seguida, incluir esse arquivo de log para executar o código PHP. Para que este ataque funcione, a aplicação web PHP deve ter privilégios de leitura sobre os arquivos de log, que variam de um servidor para outro.

Como foi o caso na seção anterior, qualquer uma das seguintes funções com privilégios de execução deve ser vulnerável a esses ataques:

| Função | Ler Conteúdo | Executar Código | URL Remoto |
| --- | --- | --- | --- |
| PHP `include()` / `include_once()` | ✅ | ✅ | ✅ |
| PHP `require()` / `require_once()` | ✅ | ✅ | ❌ |
| NodeJS `res.render()` | ✅ | ✅ | ❌ |
| Java `import` | ✅ | ✅ | ✅ |
| .NET `include` | ✅ | ✅ | ✅ |

---

**PHP Session Poisoning**

A maioria das aplicações web PHP utiliza cookies PHPSESSID, que podem conter dados específicos do usuário no back-end, para que a aplicação web possa rastrear os detalhes do usuário através dos seus cookies. Esses detalhes são armazenados em arquivos de sessão no back-end, e salvos em `/var/lib/php/sessions/` no Linux e em `C:\Windows\Temp\` no Windows. O nome do arquivo que contém os dados do nosso usuário corresponde ao nome do nosso cookie PHPSESSID com o prefixo `sess_`. Por exemplo, se o cookie PHPSESSID estiver definido como `el4ukv0kqbvoirg7nkp4dncpk3`, então sua localização no disco seria `/var/lib/php/sessions/sess_el4ukv0kqbvoirg7nkp4dncpk3`.

O primeiro passo em um ataque de PHP Session Poisoning é examinar nosso arquivo de sessão PHPSESSID e ver se ele contém dados que podemos controlar e envenenar. Então, vamos primeiro verificar se temos um cookie PHPSESSID definido para nossa sessão:

![[99 - Anexos/GDS Defence/attachments/5679a236-7c2b-450c-9f3e-808c0d784f7e/Untitled.png]]

Como podemos ver, o valor do nosso cookie PHPSESSID é `nhhv8i0o6ua4g88bkdl9u1fdsd`, então ele deve estar armazenado em `/var/lib/php/sessions/sess_nhhv8i0o6ua4g88bkdl9u1fdsd`. Vamos tentar incluir esse arquivo de sessão através da vulnerabilidade LFI e visualizar seu conteúdo:

![[99 - Anexos/GDS Defence/attachments/6d5b3e81-0ded-41f8-93f1-1a14c570cae5/Untitled.png]]

Nota: Como você pode facilmente adivinhar, o valor do cookie diferirá de uma sessão para outra, então você precisará usar o valor do cookie encontrado em sua própria sessão para realizar o mesmo ataque.

Podemos ver que o arquivo de sessão contém dois valores: `page`, que mostra a página de linguagem selecionada, e `preference`, que mostra a linguagem selecionada. O valor de `preference` não está sob nosso controle, pois não o especificamos em nenhum lugar e deve ser especificado automaticamente. No entanto, o valor de `page` está sob nosso controle, pois podemos controlá-lo através do parâmetro `?language=`.

Vamos tentar definir o valor de `page` para um valor personalizado (por exemplo, parâmetro `language`) e ver se ele muda no arquivo de sessão. Podemos fazer isso simplesmente visitando a página com `?language=session_poisoning` especificado, como segue:

```bash
bashCopy code
http://<SERVER_IP>:<PORT>/index.php?language=session_poisoning

```

Agora, vamos incluir o arquivo de sessão mais uma vez para ver o conteúdo:

![[99 - Anexos/GDS Defence/attachments/f554b16a-8d13-4593-8280-2b0a100139e2/Untitled.png]]

Desta vez, o arquivo de sessão contém `session_poisoning` em vez de `es.php`, o que confirma nossa capacidade de controlar o valor de `page` no arquivo de sessão. Nosso próximo passo é realizar o envenenamento escrevendo código PHP no arquivo de sessão. Podemos escrever um web shell PHP básico alterando o parâmetro `?language=` para um web shell codificado em URL, como segue:

```bash
bashCopy code
http://<SERVER_IP>:<PORT>/index.php?language=%3C%3Fphp%20system%28%24_GET%5B%22cmd%22%5D%29%3B%3F%3E

```

Finalmente, podemos incluir o arquivo de sessão e usar `&cmd=id` para executar comandos:

![[99 - Anexos/GDS Defence/attachments/6a532c79-c98d-4984-b2ae-5d5670029a89/Untitled.png]]

Nota: Para executar outro comando, o arquivo de sessão deve ser envenenado com o web shell novamente, pois ele é sobrescrito com `/var/lib/php/sessions/sess_nhhv8i0o6ua4g88bkdl9u1fdsd` após nossa última inclusão. Idealmente, usaríamos o web shell envenenado para escrever um web shell permanente no diretório web ou enviar um shell reverso para interação mais fácil.

---

**Server Log Poisoning**

Tanto o Apache quanto o Nginx mantêm vários arquivos de log, como `access.log` e `error.log`. O arquivo `access.log` contém várias informações sobre todas as solicitações feitas ao servidor, incluindo o cabeçalho User-Agent de cada solicitação. Como podemos controlar o cabeçalho User-Agent em nossas solicitações, podemos usá-lo para envenenar os logs do servidor como fizemos acima.

Uma vez envenenado, precisamos incluir os logs através da vulnerabilidade LFI, e para isso precisamos ter acesso de leitura sobre os logs. Logs do Nginx são legíveis por usuários com privilégios baixos por padrão (por exemplo, www-data), enquanto os logs do Apache são legíveis apenas por usuários com privilégios elevados (por exemplo, grupos root/adm). No entanto, em servidores Apache mais antigos ou mal configurados, esses logs podem ser legíveis por usuários com privilégios baixos.

Por padrão, os logs do Apache estão localizados em `/var/log/apache2/` no Linux e em `C:\xampp\apache\logs\` no Windows, enquanto os logs do Nginx estão localizados em `/var/log/nginx/` no Linux e em `C:\nginx\log\` no Windows. No entanto, os logs podem estar em um local diferente em alguns casos, então podemos usar uma lista de palavras para LFI para fazer fuzzing de suas localizações, como será discutido na próxima seção.

Vamos tentar incluir o log de acesso do Apache a partir de `/var/log/apache2/access.log` e ver o que obtemos:

![[99 - Anexos/GDS Defence/attachments/dbb17b3a-862b-44d5-abbb-f72379259f67/Untitled.png]]

Como podemos ver, podemos ler o log. O log contém o endereço IP remoto, a página solicitada, o código de resposta e o cabeçalho User-Agent. Como mencionado anteriormente, o cabeçalho User-Agent é controlado por nós através dos cabeçalhos HTTP da solicitação, então deveríamos ser capazes de envenenar esse valor.

Dica: Os logs tendem a ser enormes, e carregá-los em uma vulnerabilidade LFI pode levar um tempo para carregar ou até mesmo travar o servidor em cenários piores. Portanto, seja cuidadoso e eficiente com eles em um ambiente de produção e não envie solicitações desnecessárias.

Para fazer isso, usaremos o Burp Suite para interceptar nossa solicitação LFI anterior e modificar o cabeçalho User-Agent para "Apache Log Poisoning":

![[99 - Anexos/GDS Defence/attachments/ff4507b1-e007-4e13-a273-17d50082f7a8/Untitled.png]]

Nota: Como todas as solicitações ao servidor são registradas, podemos envenenar qualquer solicitação à aplicação web, e não necessariamente a LFI como fizemos acima.

Como esperado, nosso valor personalizado de User-Agent é visível no arquivo de log incluído. Agora, podemos envenenar o cabeçalho User-Agent definindo-o para um web shell PHP básico:

![[99 - Anexos/GDS Defence/attachments/50140867-53c4-4094-8013-6ca416e1ffe5/Untitled.png]]

Também podemos envenenar o log enviando uma solicitação através do cURL, como segue:

```bash
bashCopy code
Gabriel D@htb[/htb]$ curl -s "http://<SERVER_IP>:<PORT>/index.php" -A "<?php system($_GET['cmd']); ?>"

```

Como o log agora deve conter código PHP, a vulnerabilidade LFI deve executar esse código, e devemos ser capazes de obter execução remota de código. Podemos especificar um comando a ser executado com `?cmd=id`:

![[99 - Anexos/GDS Defence/attachments/8969fcdc-62c8-4f57-89ce-a9b0ae59a7fa/Untitled.png]]

Vemos que conseguimos executar o comando com sucesso. O mesmo ataque pode ser realizado nos logs do Nginx também.

Dica: O cabeçalho User-Agent também é exibido em arquivos de processos sob o diretório Linux `/proc/`. Assim, podemos tentar incluir os arquivos `/proc/self/environ` ou `/proc/self/fd/N` (onde N é um PID geralmente entre 0-50), e podemos realizar o mesmo ataque nesses arquivos. Isso pode ser útil caso não tenhamos acesso de leitura aos logs do servidor, no entanto, esses arquivos também podem ser legíveis apenas por usuários privilegiados.

Finalmente, existem outras técnicas semelhantes de envenenamento de logs que podemos utilizar em vários logs de sistema, dependendo de quais logs temos acesso de leitura. A seguir estão alguns dos logs de serviço que podemos ser capazes de ler:

- `/var/log/sshd.log`
- `/var/log/mail`
- `/var/log/vsftpd.log`

Devemos primeiro tentar ler esses logs através de LFI e, se tivermos acesso a eles, podemos tentar envenená-los como fizemos acima. Por exemplo, se os serviços ssh ou ftp estiverem expostos para nós e pudermos ler seus logs através de LFI, podemos tentar fazer login neles e definir o nome de usuário para código PHP, e ao incluir seus logs, o código PHP seria executado. O mesmo se aplica aos serviços de e-mail, já que podemos enviar um e-mail contendo código PHP e, ao incluir seu log, o código PHP seria executado. Podemos generalizar essa técnica para qualquer log que registre um parâmetro que controlamos e que possamos ler através da vulnerabilidade LFI.
