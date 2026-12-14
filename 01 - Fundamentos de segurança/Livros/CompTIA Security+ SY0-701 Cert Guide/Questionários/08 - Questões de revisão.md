---
tipo: curso
notion_id: 1c3b843c69aa81a89ebdc9e0edb65fac
fonte_url: https://app.notion.com/p/1c3b843c69aa81a89ebdc9e0edb65fac
titulo_original: Capítulo 8
caminho_original:
- GDS Defence
- Cursos
- CompTIA Security+
- Por Capítulo
tags_originais:
- Ameaças Vulnerabilidades e Mitigações
ultima_edicao_origem: '2025-03-27T17:47:12.844Z'
tags:
- area/fundamentos-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/exercicio-livro
- tema/principios-de-seguranca
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/CompTIA Security+/Por Capítulo/Capítulo 8 1c3b843c69aa81a89ebdc9e0edb65fac.md
cobertura_conteudo: completa
responsavel: gds_area_01
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica e cotejar a unidade com a fonte original, atualizando versões de ferramentas, frameworks ou normas quando aplicável.
areas_de_origem:
- 21 - Análise de malware e engenharia reversa
papel_estudo: exercicio-livro
obra: CompTIA Security+ SY0-701 Cert Guide
capitulo: 8
areas_relacionadas:
- area/analise-de-malware-e-engenharia-reversa
ordem_leitura: 17
---
# 08 - Questões de revisão

[[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/00 - Índice - CompTIA Security+ SY0-701 Cert Guide|CompTIA Security+ SY0-701 Cert Guide]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/08 - Indicadores de atividade maliciosa|Leitura]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/Questionários/07 - Questões de revisão|← Anterior]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/Questionários/09 - Questões de revisão|Próximo →]]

Tags: Ameaças Vulnerabilidades e Mitigações
Parte: 2
Status: Done

# Perguntas

**1. Quais são os componentes principais de softwares maliciosos (malware), como vírus, worms e cavalos de Troia, e como eles diferem entre si?**

**Alternativas:**

A) Todos são tipos de antivírus.

B) Vírus precisam de execução do usuário, worms se auto-replicam, e Trojans parecem ser programas úteis.

C) Todos são protegidos por senha.

D) Eles são idênticos.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    Vírus, worms e Trojans têm comportamentos distintos. Vírus precisam ser executados pelo usuário, worms se replicam sozinhos e Trojans parecem úteis, mas executam ações maliciosas.
    

---

**2. Discuta os dois tipos especializados de ataques de negação de serviço distribuído (DDoS): ataques amplificados e refletidos. Como eles operam e o que os diferencia?**

**Alternativas:**

A) Ataques amplificados retornam mais dados do que recebem, enquanto os refletidos falsificam o IP da vítima.

B) Ataques amplificados e refletidos sempre se concentram em redes sem fio.

C) Ambos são focados em hacktivismo e redes sociais.

D) Não há diferenças entre eles.

- **Alternativa correta:**
    
    A
    
    **Explicação:**
    
    Ataques amplificados usam protocolos que respondem com mais dados, enquanto ataques refletidos utilizam IPs falsificados para sobrecarregar o alvo.
    

---

**3. Descreva a natureza do ransomware e seus métodos comuns de infecção. Quais são alguns exemplos conhecidos e como o ransomware emprega criptografia?**

**Alternativas:**

A) O ransomware infecta apenas por dispositivos físicos.

B) Ransomware restringe acesso, exigindo pagamento, e frequentemente se propaga por phishing.

C) Ransomware se autopropaga sem criptografia.

D) Ransomware é um tipo de keylogger.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    O ransomware restringe o acesso aos dados e pede pagamento para restaurá-los. Ele se propaga por phishing e geralmente usa criptografia para bloquear arquivos.
    

---

**4. Quais medidas podem ser tomadas para defender contra ataques de força bruta, tanto offline quanto online? Explique a importância do hashing de senha forte, uso de “salts” e monitoramento de acessos não autorizados.**

**Alternativas:**

A) Utilizar senhas simples e fáceis de lembrar.

B) Utilizar hashing seguro, "salts" e monitorar acessos não autorizados.

C) Depender apenas de sistemas de backup.

D) Permitir que as contas nunca bloqueiem.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    A utilização de hashing seguro e "salts" aumenta a dificuldade de quebra de senhas e o monitoramento de acessos ajuda a identificar tentativas de força bruta.
    

---

**5. Como os ataques físicos afetam sistemas de informação? Quais são algumas das maneiras pelas quais a segurança física pode ser implementada para dissuadir esses tipos de ataques?**

**Alternativas:**

A) Implementar backup diário.

B) Manter equipamentos em áreas seguras e monitoradas.

C) Permitir acesso público aos sistemas.

D) Utilizar sistemas de controle remoto.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    A segurança física inclui manter os equipamentos em locais seguros e monitorados, prevenindo ataques físicos diretos.
    

---

**6. Explique como funciona um ataque de buffer overflow, quais são suas potenciais consequências e como ele pode ser prevenido.**

**Alternativas:**

A) Ocupa memória extra sem afetar o sistema.

B) Escreve dados em um buffer limitado, podendo corromper ou controlar o sistema.

C) Apenas desacelera o sistema.

D) Reduz a segurança do DNS.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    Um ataque de buffer overflow tenta escrever dados além do buffer, o que pode causar falhas ou execução de código malicioso.
    

---

**7. O que é um ataque de replay no contexto de ataques a aplicações, e como uma organização pode mitigar seus riscos?**

**Alternativas:**

A) Ignorar logs de atividades.

B) Capturar dados de autenticação e retransmiti-los.

C) Usar múltiplos tokens de autenticação.

D) Permitir acesso contínuo a todas as sessões.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    Ataques de replay capturam dados de autenticação para reutilização; mitigação inclui restrições temporais e uso de tokens únicos.
    

---

**8. Entre os indicadores de atividade maliciosa em potencial, discuta a importância do conteúdo bloqueado e as ações que profissionais de segurança podem tomar ao observar um aumento de conteúdo bloqueado em um sistema ou rede.**

**Alternativas:**

A) Ignorar aumentos de conteúdo bloqueado.

B) Considerar bloqueios como indicações de tentativas de acesso mal-intencionadas e investigar.

C) Reduzir filtros de segurança.

D) Desabilitar bloqueios automáticos.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    Aumento no conteúdo bloqueado pode indicar uma ameaça ativa, e é importante investigar e reforçar os controles de segurança quando necessário.
    

**9. Qual é o objetivo de um ataque de escalonamento de privilégios e quais medidas podem ser implementadas para prevenir esse tipo de ataque?**

**Alternativas:**

A) Permitir o acesso irrestrito aos usuários.

B) Explorar vulnerabilidades para obter acesso elevado; implementar o princípio do menor privilégio e monitorar atividades de usuário.

C) Simplificar as permissões de todos os usuários.

D) Conceder acesso total a todos os dispositivos.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    O escalonamento de privilégios explora falhas para ganhar acesso superior. Medidas preventivas incluem aplicar o princípio do menor privilégio e monitorar atividades para detectar abusos.
    

---

**10. O que é um ataque de downgrade e por que é uma ameaça significativa à segurança criptográfica?**

**Alternativas:**

A) Um ataque que melhora a segurança.

B) Um ataque que força a troca de um algoritmo seguro por um mais fraco, facilitando a quebra de criptografia.

C) Uma atualização de sistema.

D) Um ataque que afeta exclusivamente redes locais.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    No ataque de downgrade, um algoritmo mais fraco substitui um mais forte, expondo os sistemas a riscos de interceptação e exploração.
    

---

**11. Explique o conceito de “viagem impossível” e como ele pode servir como um indicador de segurança em uma organização.**

**Alternativas:**

A) Tentativas de login realizadas em locais geograficamente próximos.

B) Tentativas de login de um usuário em locais distantes em curto intervalo de tempo, indicando possível comprometimento de credenciais.

C) Falha de login devido a uma viagem física.

D) Uma tentativa de login que acontece em horários específicos.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    A “viagem impossível” ocorre quando o mesmo usuário realiza logins em locais distantes em pouco tempo, indicando possível comprometimento de credenciais.
    

---

**12. O que é um ataque de injeção, e quais são algumas técnicas eficazes para mitigar esse tipo de ameaça?**

**Alternativas:**

A) Um ataque que tenta modificar endereços de email.

B) Inserir dados maliciosos em consultas para obter acesso não autorizado; mitigado com declarações preparadas e validação de entrada.

C) Um ataque que foca em alterar dispositivos de rede.

D) Desabilitar senhas de administradores.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    Os ataques de injeção inserem dados maliciosos em comandos. Declarações preparadas e validação de entrada protegem contra a execução inadvertida de comandos injetados.
    

---

**13. Qual é a função de um ataque de replay, e quais estratégias são utilizadas para minimizar seu impacto?**

**Alternativas:**

A) Apagar dados de usuários.

B) Capturar dados de autenticação e reutilizá-los; mitigado com tokens de autenticação únicos e restrições temporais.

C) Desabilitar autenticação de rede.

D) Limitar o acesso a sistemas locais.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    Um ataque de replay captura dados de autenticação para reutilização, e o uso de tokens de autenticação únicos e restrições temporais limita seu impacto.
    

---

**14. Quais são as características de um ataque de força bruta online e offline, e como cada um pode ser mitigado de maneira eficaz?**

**Alternativas:**

A) Offline é realizado sem Internet e online é feito na presença de um administrador.

B) Offline ocorre com dados de login armazenados; mitigado com hashing de senha seguro. Online envolve tentativas diretas e é mitigado com bloqueio de conta.

C) Offline é feito em redes Wi-Fi e online em redes cabeadas.

D) Ambos ocorrem em redes físicas.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    Ataques de força bruta offline tentam quebrar senhas armazenadas usando hashing seguro, enquanto online ocorre diretamente no sistema e é prevenido com bloqueio de contas.
    

---

**15. Qual é a importância do uso simultâneo de sessão como indicador de segurança?**

**Alternativas:**

A) Indica que a conta foi deletada.

B) Pode sugerir acesso não autorizado ou compartilhamento de credenciais, devendo ser investigado.

C) Mostra que o sistema não precisa de monitoramento.

D) Representa uma sessão autenticada.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    O uso simultâneo de sessão pode indicar compartilhamento de credenciais ou acesso não autorizado, e a análise é necessária para garantir a integridade da conta.
    

---

**16. Como a falta de registros (logs) pode servir como um indicador de segurança?**

**Alternativas:**

A) Indica que o sistema está funcionando sem erros.

B) Pode indicar tentativa de ocultar atividades maliciosas, devendo ser monitorado regularmente.

C) Significa que o sistema não tem acesso remoto.

D) Representa atividades de backup.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    Registros ausentes ou alterados podem ser um esforço do invasor para ocultar atividades maliciosas, sendo essenciais o monitoramento regular e a verificação de integridade.
    

---

**17. Em que se baseia um ataque de aniversário, e qual é a melhor defesa contra ele?**

**Alternativas:**

A) Baseia-se em tentativas aleatórias de acesso remoto.

B) Tenta encontrar dois valores de hash idênticos; usar algoritmos com alta resistência a colisões, como SHA-2 ou superior.

C) Envolve a falsificação de emails de aniversário.

D) Está relacionado a ataques físicos.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    O ataque de aniversário visa encontrar dois valores com o mesmo hash, e o uso de algoritmos resistentes a colisões reduz a probabilidade de sucesso.
    

---

**18. Como o consumo de recursos pode ser usado para identificar uma possível atividade maliciosa?**

**Alternativas:**

A) Significa que a rede está funcionando normalmente.

B) Um aumento súbito pode indicar infecção por malware ou ataque DDoS, exigindo monitoramento para ação imediata.

C) Indica que a segurança é redundante.

D) Representa um teste de velocidade da rede.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    Um consumo excessivo de recursos, como CPU ou largura de banda, pode sugerir uma infecção por malware ou ataque em andamento, e deve ser monitorado para intervenção rápida.
    

---

**19. Qual é a principal diferença entre spyware e bloatware, e como eles podem afetar um sistema?**

**Alternativas:**

A) Ambos são usados apenas em aplicativos empresariais.

B) Spyware coleta dados sem consentimento; bloatware ocupa recursos mas nem sempre é malicioso.

C) Ambos são tipos de ransomware.

D) Spyware é um hardware, e bloatware é um tipo de memória.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    Spyware monitora secretamente a atividade do usuário, enquanto bloatware consome recursos do sistema sem necessariamente ter intenção maliciosa.
    

---

**20. Como os ataques de clonagem RFID representam riscos à segurança, e quais práticas podem reduzir essa ameaça?**

**Alternativas:**

A) Garantem acesso a redes locais.

B) Consistem em copiar dados de RFID para acessar locais seguros; criptografia de comunicação RFID e autenticação secundária podem proteger contra clonagem.

C) Permitem acesso sem fio a sistemas.

D) São realizados por hackers externos exclusivamente.

- **Alternativa correta:**
    
    B
    
    **Explicação:**
    
    Clonagem de RFID duplica informações de um chip RFID para acesso não autorizado, e a proteção inclui criptografia e autenticação secundária para minimizar o risco.
