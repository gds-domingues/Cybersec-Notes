---
tipo: curso
notion_id: 1c3b843c69aa81abbae3ea98076aeaa4
fonte_url: https://app.notion.com/p/1c3b843c69aa81abbae3ea98076aeaa4
titulo_original: Session Hijacking
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Session Security
- Session Security Notes
tags_originais:
- Session Attacks
ultima_edicao_origem: '2025-03-27T17:41:19.186Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Session Security/Session Security Notes/Session Hijacking 1c3b843c69aa81abbae3ea98076aeaa4.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Session Security
---
# Session Hijacking

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Session Security|Bug Bounty Course]]

Tags: Session Attacks
Página: 2

### Ataques de Sequestro de Sessão

Em ataques de sequestro de sessão, o atacante aproveita identificadores de sessão inseguros, encontra uma maneira de obtê-los e os usa para autenticar-se no servidor e se passar pela vítima.

### Métodos de Obtenção do Identificador de Sessão

Um atacante pode obter o identificador de sessão de uma vítima usando vários métodos, sendo os mais comuns:

- **Sniffing de Tráfego Passivo:** Captura de dados de sessão através de monitoramento de tráfego de rede.
- **Cross-Site Scripting (XSS):** Uso de scripts maliciosos inseridos em páginas web para acessar cookies e outros dados de sessão.
- **Histórico do Navegador ou Análise de Logs:** Extração de identificadores de sessão de históricos de navegação ou logs do navegador.
- **Acesso de Leitura a um Banco de Dados com Informações de Sessão:** Acesso direto a bancos de dados que contêm informações sobre sessões.

Como mencionado anteriormente, se o nível de segurança de um identificador de sessão for baixo, um atacante também pode ser capaz de forçá-lo por força bruta ou até mesmo prevê-lo.

### Exemplo de Sequestro de Sessão

Siga para o final desta seção e clique em "Clique aqui para criar o sistema alvo!". Use o Pwnbox fornecido ou uma VM local com a chave VPN fornecida para acessar a aplicação alvo e seguir os passos. Não se esqueça de configurar o vhost especificado (`xss.htb.net`) para acessar a aplicação.

Uma maneira rápida de especificar esse (e qualquer outro) vhost no seu sistema de ataque é o seguinte:

```bash
Gabriel D@htb[/htb]$ IP=ENTER SPAWNED TARGET IP HERE
Gabriel D@htb[/htb]$ printf "%s\t%s\n\n" "$IP" "xss.htb.net csrf.htb.net oredirect.htb.net minilab.htb.net" | sudo tee -a /etc/hosts
```

**Parte 1: Identificar o Identificador de Sessão**

1. Navegue para `http://xss.htb.net` e faça login na aplicação usando as credenciais fornecidas:
    - **Email:** heavycat106
    - **Senha:** rocknrol
    
    Esta é uma conta criada para explorar a aplicação!
    
2. Você deve estar logado como "Julie Rogers".
3. Usando as Ferramentas de Desenvolvedor Web (Shift+Ctrl+I no Firefox), observe que a aplicação está usando um cookie chamado `auth-session`, provavelmente como um identificador de sessão. Clique duas vezes no valor deste cookie e copie-o!

![[99 - Anexos/GDS Defence/attachments/620852c8-f15a-421d-8743-ebbbc70dd816/Untitled.png]]

**Parte 2: Simular um Atacante**

1. Agora, suponha que você seja o atacante e de alguma forma obteve o valor do cookie `auth-session` para o usuário "Julie Rogers".
2. Abra uma Nova Janela Privada e navegue novamente para `http://xss.htb.net`. Usando as Ferramentas de Desenvolvedor Web (Shift+Ctrl+I no Firefox), substitua o valor atual do cookie `auth-session` pelo que você copiou na Parte 1. Recarregue a página atual e você notará que está logado como "Julie Rogers" sem usar nenhuma credencial!

![[99 - Anexos/GDS Defence/attachments/e2610819-ae6e-4338-b042-d9994e89ab87/Untitled.png]]

![[99 - Anexos/GDS Defence/attachments/528ee4be-018d-4bba-952e-5f28dc1077d2/Untitled.png]]

Parabéns! Você acabou de praticar seu primeiro ataque de sequestro de sessão!

**Observação:** Você pode encontrar aplicações web que utilizam mais de um cookie para rastreamento de sessões.

Nas seções seguintes, cobriremos como você pode realizar os ataques de sessão mais comuns em detalhes.
