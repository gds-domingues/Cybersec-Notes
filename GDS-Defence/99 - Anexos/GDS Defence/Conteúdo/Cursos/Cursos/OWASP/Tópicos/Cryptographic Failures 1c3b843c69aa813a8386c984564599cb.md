# Cryptographic Failures

Assunto: Cryptographic Failures
Aula: 3
Status: Done
Tipo: Teórico

Falhas Criptográficas

**Definição:**

Uma falha criptográfica refere-se a qualquer vulnerabilidade resultante do uso incorreto ou da falta de uso de algoritmos criptográficos para proteger informações sensíveis. Web apps precisam de criptografia para garantir a confidencialidade dos usuários em vários níveis.

---

### Exemplos Práticos

### 1. **Criptografia de Dados em Trânsito**

- **Situação:** Ao acessar sua conta de e-mail pelo navegador, as comunicações entre o cliente (você) e o servidor precisam ser criptografadas.
- **Objetivo:** Evitar que interceptadores ("eavesdroppers") captem os pacotes de rede e revelem o conteúdo dos e-mails.
- **Termo Técnico:** Criptografia de dados em trânsito — protege o tráfego de rede entre o cliente e o servidor.

### 2. **Criptografia de Dados em Repouso**

- **Situação:** Seus e-mails estão armazenados em um servidor do provedor de e-mail.
- **Objetivo:** O provedor de e-mail também não deve conseguir ler os e-mails dos usuários.
- **Termo Técnico:** Criptografia de dados em repouso — protege os dados armazenados no servidor.

---

### Impactos de Falhas Criptográficas

- **Divulgação Acidental de Dados Sensíveis:**
    - Dados de clientes como nomes, datas de nascimento e informações financeiras podem ser expostos.
    - Informações técnicas, como nomes de usuário e senhas, também podem ser divulgadas.
- **Exemplos Comuns de Exploração:**
    - **Man-in-the-Middle (MitM) Attacks:**
        - O atacante redireciona as conexões do usuário para um dispositivo controlado por ele.
        - Caso a criptografia seja fraca ou inexistente, o atacante pode capturar e acessar dados transmitidos.
        - **Nota:** Nem todos os ataques criptográficos requerem conhecimento avançado de redes.
- **Vulnerabilidades Simples:**
    - Em alguns casos, dados sensíveis podem ser acessados diretamente no servidor web, sem que seja necessário um ataque sofisticado.

---

### O que vem a seguir?

O aplicativo web que você está explorando contém uma dessas vulnerabilidades de falhas criptográficas. Leia o material de apoio nas próximas tarefas para entender mais detalhes sobre como essas falhas podem ser exploradas.

## Responda às perguntas abaixo

### Leia a introdução sobre Falhas Criptográficas

- [ ]  Marcar como lido

## Questões Extra

[Perguntas sobre Falhas Criptográficas](Cryptographic%20Failures/Perguntas%20sobre%20Falhas%20Criptogr%C3%A1ficas%201c3b843c69aa811481ddeee95339f699.md)