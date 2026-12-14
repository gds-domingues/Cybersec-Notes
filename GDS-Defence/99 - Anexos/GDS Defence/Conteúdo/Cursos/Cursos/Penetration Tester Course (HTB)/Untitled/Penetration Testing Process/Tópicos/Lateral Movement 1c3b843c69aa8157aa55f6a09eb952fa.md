# Lateral Movement

Categoria: Assessment Specific Stages
Perguntas: Não

Se tudo correu bem e conseguimos penetrar na rede corporativa (Exploitation), coletar informações localmente armazenadas e escalar nossos privilégios (Post-Exploitation), entramos na fase de **Lateral Movement** (Movimentação Lateral). Aqui, o objetivo é testar até onde um atacante pode se mover na rede e o que ele poderia fazer em seu interior. Afinal, o objetivo principal não é apenas explorar um sistema acessível publicamente, mas também obter dados sensíveis ou descobrir como um atacante poderia tornar a rede inutilizável. 

![image.png](../../../../../../../../attachments/da4d43f0-764d-461a-bd6b-5b358dbe2a4c/image.png)

Um exemplo comum é o ransomware: se um sistema na rede corporativa é infectado com ransomware, ele pode se espalhar por toda a rede, bloqueando todos os sistemas com criptografia e os tornando inutilizáveis até que uma chave de descriptografia seja inserida.

### Fases da Movimentação Lateral

Na fase de Movimentação Lateral, passamos por várias fases novamente:

- **Pivoting**
- **Evasive Testing**
- **Information Gathering**
- **Vulnerability Assessment**
- **(Privilege) Exploitation**
- **Post-Exploitation**

Essas etapas nos permitem explorar a rede interna de forma abrangente, entendendo as vulnerabilidades que um atacante poderia aproveitar.

### Pivoting

Frequentemente, o sistema que usamos para realizar os testes não terá as ferramentas para enumerar a rede interna de forma eficiente. Utilizamos técnicas que permitem que o host explorado funcione como um proxy, de modo que nossos escaneamentos sejam feitos a partir de nossa máquina de ataque. Assim, o sistema comprometido representa e encaminha todas as nossas solicitações de rede para a rede interna, permitindo que alcancemos redes não roteáveis (e, portanto, inacessíveis publicamente) para escanear por vulnerabilidades e penetrar mais profundamente na rede.

### Evasive Testing

Nessa fase, devemos considerar se o **Evasive Testing** faz parte do escopo da avaliação. Há procedimentos específicos para cada tática, que nos ajudam a disfarçar as solicitações e evitar o acionamento de alarmes internos entre administradores e equipes de defesa (blue team). Entender como funcionam as proteções internas, como segmentação de rede, monitoramento de ameaças, IPS/IDS, e EDR, é fundamental para adaptarmos nossas táticas e evitarmos a detecção.

### Information Gathering

Antes de atacarmos a rede interna, precisamos ter uma visão geral de quais sistemas podem ser alcançados a partir de nossa posição atual. Esta fase de coleta de informações é uma repetição, mas com uma perspectiva interna. Após descobrirmos todos os hosts e servidores, podemos enumerá-los individualmente.

### Vulnerability Assessment

A avaliação de vulnerabilidades a partir do interior da rede é diferente dos processos anteriores. Muitas vezes, os erros dentro da rede são mais numerosos do que aqueles expostos na internet. Aqui, os grupos de usuários e seus direitos sobre os componentes do sistema desempenham um papel essencial. Além disso, os usuários geralmente compartilham informações e documentos, o que é de particular interesse ao planejar ataques. Por exemplo, se comprometemos a conta de um usuário do grupo de desenvolvedores, poderemos acessar recursos utilizados por desenvolvedores da empresa, ganhando informações internas críticas que podem auxiliar em futuras explorações.

### (Privilege) Exploitation

Depois de identificar e priorizar caminhos, seguimos para a exploração desses acessos. Em muitos casos, encontramos meios de quebrar senhas e hashes ou usar credenciais em outros sistemas. Podemos também interceptar hashes NTLMv2 com ferramentas como o **Responder**. Se interceptarmos um hash de um administrador, podemos usar a técnica de **pass-the-hash** para fazer login como administrador em vários hosts e servidores.

### Post-Exploitation

Ao acessar novos hosts ou servidores, repetimos as etapas de pós-exploração para cada sistema. Coletamos informações do sistema, dados de usuários criados e informações de negócios que podem ser usadas como evidências. No entanto, é essencial considerar as regras de manipulação de dados sensíveis definidas no contrato.

Após completar a Movimentação Lateral, seguimos para a fase **Proof-of-Concept**, onde documentamos nossos resultados e ajudamos o cliente e as equipes de remediação a reproduzirem nossas descobertas de forma eficiente.