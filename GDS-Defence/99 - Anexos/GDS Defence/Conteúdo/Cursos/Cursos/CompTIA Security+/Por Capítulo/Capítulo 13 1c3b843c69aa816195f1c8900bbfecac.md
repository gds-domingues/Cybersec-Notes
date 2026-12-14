# Capítulo 13

Tags: Arquitetura de Segurança
Parte: 3
Status: Done

### 1. Qual é o objetivo principal da alta disponibilidade (HA)?

- **a)** Reduzir os custos operacionais
- **b)** Garantir que os sistemas permaneçam acessíveis e operacionais durante um longo período
- **c)** Eliminar completamente o uso de backup
- **d)** Implementar segurança contra ameaças internas

**Resposta:** **b)**. A alta disponibilidade visa garantir que os sistemas permaneçam acessíveis e operacionais por longos períodos, minimizando o tempo de inatividade.

---

### 2. Qual é o propósito do balanceamento de carga?

- **a)** Reduzir a quantidade de dados armazenados
- **b)** Distribuir o tráfego entre múltiplos servidores
- **c)** Minimizar o uso de energia
- **d)** Remover a necessidade de backup

**Resposta:** **b)**. O balanceamento de carga distribui o tráfego entre servidores para evitar sobrecarga, melhorando a disponibilidade e o desempenho dos serviços.

---

### 3. Qual das alternativas abaixo é uma vantagem de usar um sistema multi-cloud?

- **a)** Maior dependência de um único provedor
- **b)** Redução da complexidade de gerenciamento
- **c)** Redução da dependência de um único provedor
- **d)** Melhora da qualidade de backup local

**Resposta:** **c)**. Sistemas multi-cloud reduzem a dependência de um único provedor, aumentando a resiliência contra falhas ou interrupções de um fornecedor específico.

---

### 4. Qual é a função de um site quente?

- **a)** Oferecer recuperação rápida com configuração mínima
- **b)** Armazenar dados em off-site sem infraestrutura
- **c)** Conter apenas móveis e espaço para instalação
- **d)** Proteger dados locais contra incêndios

**Resposta:** **a)**. Um site quente está pronto para operar rapidamente com configuração mínima e é uma cópia quase idêntica do site principal.

---

### 5. O que é considerado em um plano de continuidade de operações (COOP)?

- **a)** Desastres naturais apenas
- **b)** Somente ataques cibernéticos
- **c)** Abordagem de "todos os perigos"
- **d)** Apenas backup de dados críticos

**Resposta:** **c)**. COOP aborda um espectro de ameaças, com uma abordagem de "todos os perigos", cobrindo emergências variadas.

---

### 6. Em um teste de failover, qual configuração ativa a redundância sem intervenção humana?

- **a)** Passiva
- **b)** Ativa/Ativa
- **c)** Ativa/Passiva
- **d)** Backup em nuvem

**Resposta:** **b)**. Em uma configuração ativa/ativa, todos os dispositivos estão operando simultaneamente, compartilhando a carga e proporcionando failover automático.

---

### 7. Qual método de backup permite recuperação rápida para estados específicos de dados?

- **a)** Backup incremental
- **b)** Backup diferencial
- **c)** Snapshot
- **d)** Backup completo

**Resposta:** **c)**. Snapshots capturam um "instantâneo" do estado dos dados, permitindo recuperação para momentos específicos.

---

### 8. Qual é o propósito de um UPS?

- **a)** Fornecer energia permanente em caso de falha elétrica
- **b)** Converter energia mecânica em elétrica
- **c)** Fornecer proteção imediata contra interrupções de energia
- **d)** Substituir o gerador principal

**Resposta:** **c)**. Um UPS oferece proteção quase instantânea em caso de falhas de energia, permitindo tempo para um desligamento seguro.

---

### 9. Qual é uma prática de diversificação de plataformas?

- **a)** Usar apenas um provedor de cloud
- **b)** Combinar diferentes fornecedores de hardware e software
- **c)** Manter todos os sistemas no mesmo data center
- **d)** Eliminar a redundância

**Resposta:** **b)**. A diversidade de plataformas usa diferentes fornecedores, reduzindo o risco de falhas e aumentando a resiliência.

---

### 10. Qual técnica envolve executar tarefas simultaneamente em sistemas primário e secundário?

- **a)** Failover ativo/ativo
- **b)** Processamento paralelo
- **c)** Backup diferencial
- **d)** Clustering

**Resposta:** **b)**. O processamento paralelo testa se o sistema de backup pode replicar o desempenho do primário.

---

### 11. Qual tipo de backup copia apenas dados alterados desde o último backup completo?

- **a)** Backup incremental
- **b)** Backup diferencial
- **c)** Backup em espelho
- **d)** Backup contínuo

**Resposta:** **b)**. O backup diferencial copia dados alterados desde o último backup completo.

---

### 12. O que é um exercício de simulação em mesa?

- **a)** Simulação física de desastre
- **b)** Discussão teórica de um plano de resposta a incidentes
- **c)** Teste de backup incremental
- **d)** Exercício de falha de servidor

**Resposta:** **b)**. Exercícios em mesa discutem teoricamente a resposta a incidentes, preparando as equipes para um possível ataque.

---

### 13. O que é uma desvantagem do backup em site físico?

- **a)** Recuperação lenta
- **b)** Vulnerabilidade a desastres locais
- **c)** Necessidade de criptografia
- **d)** Alto custo de largura de banda

**Resposta:** **b)**. Backups locais são vulneráveis a desastres físicos no mesmo local, como incêndios.

---

### 14. Qual tipo de backup salva todas as alterações de dados continuamente?

- **a)** Backup completo
- **b)** Backup diferencial
- **c)** Backup incremental
- **d)** Proteção contínua de dados (CDP)

**Resposta:** **d)**. CDP armazena cada versão dos dados continuamente, garantindo recuperação para qualquer ponto no tempo.

---

### 15. Qual é o propósito de um gerador em um plano de recuperação?

- **a)** Fornecer energia temporária para desligar sistemas
- **b)** Substituir permanentemente o UPS
- **c)** Garantir energia em áreas sem eletricidade
- **d)** Fornecer suporte temporário para um site quente

**Resposta:** **c)**. Geradores fornecem energia em caso de falha, ou para áreas sem infraestrutura elétrica.

---

### 16. Qual é uma vantagem do uso de plataforma diversificada?

- **a)** Simplificar o gerenciamento de TI
- **b)** Reduzir riscos sistêmicos de ponto único de falha
- **c)** Melhorar a eficiência de custo
- **d)** Unificar a infraestrutura

**Resposta:** **b)**. Diversificar plataformas reduz o risco de dependência em um único sistema, aumentando a resiliência.

---

### 17. Qual a função de um site frio?

- **a)** Armazenar dados sem necessidade de configuração
- **b)** Oferecer uma configuração completa de emergência
- **c)** Fornecer infraestrutura básica para restauração posterior
- **d)** Garantir recuperação imediata

**Resposta:** **c)**. Um site frio tem estrutura básica, mas precisa de configuração significativa antes de estar operacional.

---

### 18. Qual é o objetivo principal do planejamento de capacidade?

- **a)** Reduzir a necessidade de backups
- **b)** Planejar o uso futuro de pessoas, tecnologia e infraestrutura
- **c)** Minimizar o número de funcionários
- **d)** Evitar desastres físicos

**Resposta:** **b)**. O planejamento de capacidade antecipa as necessidades futuras de pessoal, tecnologia e infraestrutura.

---

### 19. Qual é uma diferença chave entre o balanceamento de carga e o clustering?

- **a)** Balanceamento distribui o tráfego; clustering combina servidores para operar como um único sistema
- **b)** Balanceamento é para sistemas em nuvem; clustering é para sistemas locais
- **c)** Balanceamento requer menos configuração
- **d)** Clustering é mais barato

**Resposta:** **a)**. O balanceamento distribui o tráfego, enquanto o clustering combina servidores como um único sistema.

---

### 20. Qual a principal vantagem de realizar simulações?

- **a)** Reduzir o custo de backups
- **b)** Fornecer treinamento prático para a equipe
- **c)** Simplificar o planejamento de capacidade
- **d)** Eliminar a necessidade de UPS

**Resposta:** **b)**. Simulações treinam a equipe em resposta a incidentes reais, melhorando a preparação e resposta.