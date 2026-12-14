# Overview of SIEM technology

**SIEM (Security Information and Event Management): Processo e Vantagens**

### Vantagens das Ferramentas SIEM

As ferramentas de SIEM coletam e gerenciam dados relevantes para segurança, proporcionando uma visão detalhada sobre as atividades em uma rede. Suas vantagens incluem:

- **Acesso a dados de eventos**: Fornecem acesso a dados de atividades em tempo real e logs históricos de uma ampla variedade de dispositivos e sistemas.
- **Monitoramento, detecção e alertas**: Monitoram continuamente redes e sistemas e aplicam regras para identificar atividades suspeitas, gerando alertas quando uma ameaça é detectada.
- **Armazenamento de logs**: Atuam como sistema de retenção de dados, possibilitando a análise de dados históricos conforme a necessidade organizacional.

### Processo SIEM

O processo de SIEM é composto por três etapas principais:

1. **Coleta e agregação de dados**
2. **Normalização dos dados**
3. **Análise dos dados**

Essas etapas permitem que as organizações coletem, organizem e analisem dados de eventos de segurança de diferentes fontes para identificar e mitigar ameaças.

### Coleta e Agregação de Dados

A primeira etapa envolve a coleta de dados de diversas fontes (como firewalls, servidores e roteadores), que são então agregados em um local centralizado no SIEM, eliminando a necessidade de revisão manual de cada fonte de dados. Durante a coleta, os dados podem passar pelo **parsing**, que organiza os campos de dados e seus valores para fácil interpretação. Por exemplo, o log:

```sql
sql
Copy code
April 3 11:01:21 server sshd[1088]: Failed password for user nuhara from 218.124.14.105 port 5023

```

pode ser interpretado em um formato mais claro:

- **host** = server
- **processo** = sshd
- **usuário de origem** = nuhara
- **IP de origem** = 218.124.14.105
- **porta de origem** = 5023

### Normalização de Dados

Cada fonte de dados tem formatos distintos. A normalização transforma esses dados em um formato único e estruturado, facilitando a busca e análise dentro do SIEM. Esse processo converte dados brutos em um padrão comum, permitindo uma interpretação uniforme.

### Análise de Dados

Após a coleta e normalização, o SIEM utiliza lógica de detecção (como regras e condições) para analisar os dados. Caso alguma atividade corresponda a uma regra, alertas são enviados às equipes de segurança. Parte da análise inclui **correlação**, que compara múltiplos eventos de log para identificar padrões comuns que podem indicar ameaças de segurança.

### Ferramentas SIEM Comuns

Algumas ferramentas populares de SIEM incluem:

- **AlienVault® OSSIM™**
- **Chronicle**
- **Elastic**
- **Exabeam**
- **IBM QRadar®**
- **LogRhythm**
- **Splunk**

### Principais Conclusões

As ferramentas de SIEM ajudam equipes de segurança a analisar grandes volumes de dados e criar insights significativos. Compreender o funcionamento e o processo das ferramentas de SIEM permite que analistas de segurança identifiquem ameaças e contribuam na resposta a incidentes de forma eficaz, melhorando a postura de segurança e protegendo ativos valiosos contra ameaças.