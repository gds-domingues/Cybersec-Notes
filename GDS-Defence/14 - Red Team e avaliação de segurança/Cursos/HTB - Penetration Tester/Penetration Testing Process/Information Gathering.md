---
tipo: curso
notion_id: 1c3b843c69aa8198b7b6e40b7ef5e040
fonte_url: https://app.notion.com/p/1c3b843c69aa8198b7b6e40b7ef5e040
titulo_original: Information Gathering
caminho_original:
- GDS Defence
- Cursos
- Penetration Tester Course (HTB)
- Nova base de dados
- Penetration Testing Process
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:48:04.935Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Penetration Tester Course (HTB)/Untitled/Penetration Testing Process/Tópicos/Information Gathering 1c3b843c69aa8198b7b6e40b7ef5e040.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Penetration Tester Course (HTB)
modulo: Penetration Testing Process
---
# Information Gathering

[[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/00 - Curso - Penetration Tester Course (HTB)#Penetration Testing Process|Penetration Tester Course (HTB)]]

Categoria: Assessment Specific Stages
Perguntas: Não

Assim que a fase de pré-engajamento é concluída e todas as partes assinam os termos contratuais, inicia-se a fase de coleta de informações. A coleta de informações é uma parte essencial de qualquer avaliação de segurança. Nesta fase, reunimos todas as informações disponíveis sobre a empresa, seus funcionários e infraestrutura, bem como sua organização. Essa fase é uma das mais frequentes e vitais ao longo do processo de teste de penetração e será revisitada continuamente.

![[99 - Anexos/GDS Defence/attachments/4081186a-0be2-49f2-800c-72aa586e01da/image.png]]

Todas as etapas que realizamos para explorar vulnerabilidades são baseadas nas informações que enumeramos sobre nossos alvos. Essa fase pode ser considerada o alicerce de qualquer teste de penetração, pois podemos obter as informações necessárias de várias maneiras. No entanto, podemos dividi-las nas seguintes categorias:

- Inteligência de Código Aberto (*Open-Source Intelligence*)
- Enumeração de Infraestrutura
- Enumeração de Serviços
- Enumeração de Hosts

Essas quatro categorias devem e precisam ser realizadas em cada teste de penetração, pois as informações são o componente principal que nos leva ao sucesso no teste e à identificação de vulnerabilidades de segurança. Podemos obter essas informações em qualquer lugar, seja em mídias sociais, anúncios de emprego, *hosts* e servidores específicos, ou até mesmo dos próprios funcionários. As informações são continuamente espalhadas e compartilhadas em todos os lugares.

Afinal, nós, humanos, nos comunicamos trocando informações, e os componentes e serviços de rede se comunicam de maneira semelhante. Qualquer troca de informações sempre possui um propósito específico. Para redes de computadores, o objetivo é sempre acionar um processo específico, seja armazenar dados em um banco de dados, realizar um registro, gerar valores específicos ou encaminhar informações.

### Inteligência de Código Aberto (*Open-Source Intelligence - OSINT*)

Vamos supor que nosso cliente deseja que verifiquemos as informações que podem ser encontradas sobre sua empresa na internet. Para isso, utilizamos a **Inteligência de Código Aberto** (*Open Source Intelligence* ou OSINT). OSINT é um processo de busca por informações publicamente disponíveis sobre uma empresa ou indivíduos que permite a identificação de eventos (como reuniões públicas e privadas), dependências externas e internas e conexões. O OSINT utiliza informações públicas de fontes abertas para obter os resultados desejados. Muitas vezes, encontramos informações de segurança sensíveis e relevantes sobre empresas e seus funcionários, que podem não estar cientes de que essas informações estão acessíveis.

É possível encontrar informações altamente sensíveis, como senhas, *hashes*, chaves, tokens e muito mais, que podem nos dar acesso à rede em poucos minutos. Repositórios em sites como o Github ou outras plataformas de desenvolvimento são frequentemente mal configurados, permitindo que visualizadores externos acessem essas informações. Se esse tipo de informação sensível for encontrado no início do teste, a seção de Tratamento de Incidentes e Relatórios (RoE) deve descrever o procedimento para relatar essas vulnerabilidades críticas de segurança. Senhas ou chaves SSH publicadas representam um risco significativo se não forem removidas ou alteradas.

### Chaves SSH Privadas e Públicas

![[99 - Anexos/GDS Defence/attachments/f799d133-460c-4f0a-8dfd-5732ab8fc164/image.png]]

Desenvolvedores frequentemente compartilham trechos inteiros de código no StackOverflow para que outros possam ver como funciona seu código e ajudá-los a resolver problemas. Esse tipo de informação pode ser encontrado e usado contra a empresa. Nossa tarefa é encontrar esses pontos de segurança e fechá-los. Podemos aprender muito mais com o módulo OSINT: Corporate Recon, que demonstra várias técnicas para encontrar esse tipo de informação.

### Enumeração de Infraestrutura

Durante a enumeração de infraestrutura, tentamos obter uma visão geral da posição da empresa na internet e na intranet. Para isso, usamos OSINT e os primeiros escaneamentos ativos. Utilizamos serviços como DNS para criar um mapa dos servidores e *hosts* do cliente e para entender como a infraestrutura está estruturada. Isso inclui servidores de nomes, servidores de e-mail, servidores web, instâncias em nuvem e outros. Criamos uma lista precisa de *hosts* e seus endereços IP e verificamos se estão incluídos e listados no escopo.

Nessa fase, também tentamos determinar as medidas de segurança da empresa. Quanto mais precisa for essa informação, mais fácil será disfarçar nossos ataques (*Evasive Testing*). Identificar firewalls, como *web application firewalls* (WAFs), também nos ajuda a entender quais técnicas podem acionar um alarme e quais métodos podem ser usados para evitá-los.

Aqui, não importa se estamos tentando obter uma visão geral da infraestrutura de fora (externamente) ou examinando a infraestrutura internamente. A enumeração a partir de dentro da rede nos dá uma boa visão dos *hosts* e servidores que podemos usar como alvos para ataques de *Password Spraying*, onde usamos uma senha para tentar autenticar com vários nomes de usuários na esperança de obter acesso.

### Enumeração de Serviços

Na enumeração de serviços, identificamos os serviços que nos permitem interagir com o *host* ou servidor pela rede (ou localmente, de uma perspectiva interna). Portanto, é crucial descobrir o serviço, qual versão ele utiliza, quais informações ele nos fornece e como pode ser usado. Uma vez que entendemos o propósito desse serviço, podemos tirar conclusões lógicas e considerar várias opções.

Muitos serviços possuem um histórico de versões que permite identificar se a versão instalada no *host* ou servidor está atualizada ou não. Isso nos ajuda a encontrar vulnerabilidades de segurança que permanecem em versões mais antigas. Muitos administradores evitam alterar aplicativos que já funcionam, pois isso poderia prejudicar a infraestrutura, preferindo aceitar o risco de manter vulnerabilidades abertas ao invés de fechá-las.

### Enumeração de Hosts

Depois que temos uma lista detalhada da infraestrutura do cliente, examinamos cada *host* listado no documento de escopo. Tentamos identificar qual sistema operacional está em execução no *host* ou servidor, quais serviços ele usa, quais são as versões dos serviços e muito mais. Além dos escaneamentos ativos, também podemos usar métodos OSINT para descobrir como esse *host* ou servidor pode estar configurado.

Podemos encontrar diversos serviços, como um servidor FTP usado pela empresa para troca de dados entre funcionários e que permite acesso anônimo. Mesmo hoje, existem muitos *hosts* e servidores que não são mais suportados pelos fabricantes, mas vulnerabilidades ainda podem ser encontradas neles, colocando toda a infraestrutura do cliente em risco.

Não importa se examinamos cada *host* externamente ou internamente. No entanto, da perspectiva interna, encontramos serviços que geralmente não são acessíveis de fora, e muitos administradores podem considerar esses serviços "seguros" por não estarem expostos à internet. Essa suposição muitas vezes resulta em falhas de configuração que podem ser exploradas.

Durante a enumeração de *hosts*, tentamos determinar o papel desse *host* ou servidor e com quais componentes de rede ele se comunica. Também identificamos quais serviços ele usa e em quais portas eles estão localizados.

### Saque (*Pillaging*)

Um passo essencial na pós-exploração é o **saque** (*Pillaging*). Após atingirmos a fase de pós-exploração, realizamos o saque para coletar informações sensíveis no *host* já explorado, como nomes de funcionários, dados de clientes e muito mais. Essa coleta de informações ocorre após a exploração e o ganho de acesso ao *host*.

A informação obtida nos *hosts* explorados pode ser dividida em várias categorias e varia de acordo com a função do *host* e sua posição na rede corporativa. A segurança adotada pelos administradores também desempenha um papel importante. No entanto, essas informações podem mostrar o impacto potencial de um ataque e serem usadas para escalar privilégios ou mover-se lateralmente na rede.

**Nota:** A HTB Academy não possui um módulo focado exclusivamente em saque. Isso ocorre intencionalmente para enfatizar que o saque não é uma etapa ou subcategoria isolada, mas sim uma parte integral da coleta de informações e da escalada de privilégios realizada localmente nos sistemas-alvo.

O saque é explicado em outros módulos, onde consideramos os passos correspondentes valiosos e necessários. Abaixo está uma lista de módulos onde o saque é abordado:

- **Network Enumeration with Nmap**
- **Getting Started**
- **Password Attacks**
- **Active Directory Enumeration & Attacks**
- **Linux Privilege Escalation**
- **Windows Privilege Escalation**
- **Attacking Common Services**
- **Attacking Common Applications**
- **Attacking Enterprise Networks**

Durante o **Penetration Tester Job Role Path**, interagiremos com mais de 150 alvos e realizaremos nove testes de penetração simulados, o que nos proporcionará amplas oportunidades para trabalhar e praticar esse tema. Além disso, módulos específicos para sistemas operacionais devem ser considerados sob a perspectiva do saque, pois muito do que é demonstrado pode ser usado para coleta de informações ou escalada de privilégios nos sistemas-alvo.
