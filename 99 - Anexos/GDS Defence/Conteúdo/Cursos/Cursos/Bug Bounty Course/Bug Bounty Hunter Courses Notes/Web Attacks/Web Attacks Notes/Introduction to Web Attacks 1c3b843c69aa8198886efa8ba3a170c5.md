# Introduction to Web Attacks

Tags: Introduction
Página: 1

### Ataques a Aplicações Web: Visão Geral e Tipos de Ataques

À medida que as aplicações web se tornam cada vez mais comuns e são utilizadas pela maioria dos negócios, a importância de protegê-las contra ataques maliciosos também se torna mais crítica. Com a complexidade e sofisticação crescentes das aplicações web modernas, os tipos de ataques também evoluem. Isso resulta em uma vasta superfície de ataque para a maioria das empresas hoje em dia, tornando os ataques web um dos tipos mais comuns de ataques contra empresas. Proteger aplicações web tornou-se uma das principais prioridades para qualquer departamento de TI.

Ataques a aplicações web voltadas para o público externo podem comprometer a rede interna das empresas, o que pode eventualmente levar ao roubo de ativos ou à interrupção de serviços, causando um desastre financeiro para a empresa. Mesmo que uma empresa não tenha aplicações web voltadas para o público externo, ela provavelmente utiliza aplicações web internas ou endpoints de API externos, ambos vulneráveis aos mesmos tipos de ataques e podendo ser usados para alcançar os mesmos objetivos.

Enquanto outros módulos da HTB Academy cobriram vários tópicos sobre aplicações web e técnicas de exploração web, neste módulo, abordaremos três outros ataques web que podem ser encontrados em qualquer aplicação web e que podem levar a compromissos. Vamos discutir como detectar, explorar e prevenir cada um desses três ataques.

### Ataques Web

**1. Manipulação de Verbos HTTP (HTTP Verb Tampering)**

O primeiro ataque web discutido neste módulo é a Manipulação de Verbos HTTP. Um ataque de Manipulação de Verbos HTTP explora servidores web que aceitam muitos verbos e métodos HTTP. Isso pode ser explorado enviando solicitações maliciosas usando métodos inesperados, o que pode levar ao contorno do mecanismo de autorização da aplicação web ou até mesmo ao contorno de seus controles de segurança contra outros ataques web. Os ataques de Manipulação de Verbos HTTP são um dos muitos ataques HTTP que podem ser usados para explorar configurações de servidores web ao enviar solicitações HTTP maliciosas.

**2. Referências Diretas a Objetos Inseguros (IDOR)**

O segundo ataque discutido neste módulo é o Referência Direta a Objetos Insegura (IDOR). IDOR está entre as vulnerabilidades web mais comuns e pode levar ao acesso a dados que não deveriam ser acessíveis por atacantes. O que torna esse ataque muito comum é, essencialmente, a falta de um sistema sólido de controle de acesso no back-end. À medida que as aplicações web armazenam arquivos e informações dos usuários, elas podem usar números sequenciais ou IDs de usuário para identificar cada item. Suponha que a aplicação web careça de um mecanismo robusto de controle de acesso e exponha referências diretas a arquivos e recursos. Nesse caso, podemos acessar arquivos e informações de outros usuários simplesmente adivinhando ou calculando seus IDs de arquivos.

**3. Injeção de Entidade Externa XML (XXE)**

O terceiro e último ataque web que discutiremos é a Injeção de Entidade Externa XML (XXE). Muitas aplicações web processam dados XML como parte de sua funcionalidade. Suponha que uma aplicação web utilize bibliotecas XML desatualizadas para analisar e processar dados XML de entrada do usuário. Nesse caso, pode ser possível enviar dados XML maliciosos para divulgar arquivos locais armazenados no servidor back-end. Esses arquivos podem ser arquivos de configuração que podem conter informações sensíveis, como senhas, ou até mesmo o código-fonte da aplicação web, o que nos permitiria realizar um Teste de Penetração Whitebox na aplicação web para identificar mais vulnerabilidades. Ataques XXE podem até ser usados para roubar as credenciais do servidor de hospedagem, comprometendo todo o servidor e permitindo a execução remota de código.

Vamos começar discutindo o primeiro desses ataques na próxima seção.