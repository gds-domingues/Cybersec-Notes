---
tipo: referência
notion_id: 1c3b843c69aa81c590c1fe26d01aa67e
fonte_url: https://app.notion.com/p/1c3b843c69aa81c590c1fe26d01aa67e
titulo_original: 'Capítulo: Pregame'
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- The Hacker Playbook 3
- Capítulos
tags_originais:
- Introdução
ultima_edicao_origem: '2025-03-27T17:46:52.318Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/The Hacker Playbook 3/Capítulos/Capítulo Pregame 1c3b843c69aa81c590c1fe26d01aa67e.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: capitulo
obra: The Hacker Playbook 3
capitulo: 1
ordem_leitura: 2
---
# 01 - Pregame

[[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/00 - Índice - The Hacker Playbook 3|The Hacker Playbook 3]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/01 - Exercícios do capítulo 1|Prática]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/02 - Before the Snap|Próximo →]]

Tags: Introdução
Capítulo: 1

# Capítulo 1: Pregame - O Setup

![[99 - Anexos/GDS Defence/attachments/dade468a-b79d-4b32-bd23-2623a01b311a/image.png]]

### **Exercícios de Assumed Breach**

Nos exercícios de *Assumed Breach*, partimos do princípio de que o atacante já conseguiu comprometer a rede. Diferente de um teste de penetração tradicional, onde se tenta identificar vulnerabilidades que podem permitir o acesso inicial, nos exercícios de *Assumed Breach*, focamos no movimento lateral dentro da rede, coleta de informações e persistência, a fim de avaliar a capacidade de detecção e resposta da equipe defensiva.

Esses exercícios têm o propósito de simular um atacante avançado já dentro da rede, sem precisar passar pelo perímetro de segurança, o que os torna extremamente valiosos para preparar equipes contra ataques reais. No cenário real, uma violação inicial pode acontecer a partir de engenharia social, exploração de um serviço vulnerável, ou mesmo de acesso físico.

![[99 - Anexos/GDS Defence/attachments/2806f76e-234b-478e-b03f-0129199e12ee/image.png]]

---

### **Configurando sua Campanha**

Um dos primeiros passos para configurar sua campanha é garantir que você tem uma infraestrutura robusta de servidores externos. Esses servidores servirão para hospedar suas ferramentas de *Command and Control* (C2), as quais você usará para controlar máquinas comprometidas dentro do ambiente-alvo.

### **Escolhendo seu Servidor**

Muitos times de Red Team usam servidores VPS (Virtual Private Server) ou servidores em nuvem (como AWS ou DigitalOcean) devido à facilidade de configuração e flexibilidade. Certifique-se de usar servidores fora da rede corporativa para evitar rastreamento fácil e mantenha logs e atividades bem discretas.

**Passos básicos para configurar um VPS**:

1. Crie uma conta em um provedor de VPS (ex.: DigitalOcean, Linode, AWS).
2. Escolha a configuração do servidor, geralmente uma distribuição Linux como Ubuntu ou CentOS.
3. Realize a configuração inicial de segurança (atualize pacotes, altere chaves SSH, desabilite o acesso root via SSH).

![[99 - Anexos/GDS Defence/attachments/cb75bebc-f927-46c5-bab6-1286e20d3b55/image.png]]

### **Configuração de DNS**

Ao configurar a infraestrutura, você deve considerar o uso de domínios customizados e configurar DNS para os servidores que hospedam suas ferramentas C2. Isso ajuda a evitar detecção durante as operações.

1. **Registrar um domínio**: Utilize serviços como Namecheap ou GoDaddy para registrar domínios que podem ser usados em phishing ou C2.
2. **Configurar subdomínios**: Subdomínios podem ser usados para enganar os sistemas de detecção, e a configuração de DNS pode ser facilmente feita através do painel do provedor de domínio.

Espaço para **imagem mostrando configuração de DNS**.

---

### **Ferramentas do Ofício**

Agora que você configurou a infraestrutura externa, é hora de focar nas ferramentas de Red Team que você precisará.

### **Metasploit Framework**

O **Metasploit** é uma das plataformas de exploração de vulnerabilidades mais populares. Ele oferece centenas de módulos de exploração, permitindo que você comprometa sistemas com vulnerabilidades conhecidas. O Metasploit também possui um payload chamado **Meterpreter**, que é útil para pós-exploração e movimentação lateral.

Exemplo de comando básico para carregar um módulo de exploração:

```bash
use exploit/windows/smb/ms17_010_eternalblue
set RHOSTS 192.168.1.100
set PAYLOAD windows/x64/meterpreter/reverse_tcp
run
```

Espaço para **captura de tela do Metasploit em ação**.

### **Cobalt Strike**

O **Cobalt Strike** é uma ferramenta de simulação de adversários usada em campanhas de Red Team. Ele permite o uso de *beacons*, que são agentes discretos para comunicação com sistemas comprometidos, além de suportar técnicas avançadas de *lateral movement* e *post-exploitation*.

### **PowerShell Empire**

O **PowerShell Empire** é um framework de pós-exploração que utiliza scripts PowerShell para manter acesso persistente e executar tarefas remotas em máquinas comprometidas. Mesmo após o encerramento do desenvolvimento oficial, ele ainda é amplamente utilizado devido à sua eficiência e flexibilidade.

Espaço para **diagrama de arquitetura do PowerShell Empire**.

### **Outras Ferramentas Essenciais**

- **dnscat2**: Ferramenta para comunicação através de DNS, ideal para contornar firewalls e inspeção de pacotes.
- **p0wnedShell**: Framework baseado em PowerShell para pós-exploração.
- **Pupy Shell**: Framework para comunicação C2 que suporta múltiplas plataformas (Windows, Linux, OSX, Android).
- **PoshC2**: Ferramenta de C2 escrita em PowerShell e Python.
- **Merlin**: Ferramenta que utiliza HTTP/2 para comunicação segura entre cliente e servidor.
- **Nishang**: Coleção de scripts PowerShell para auxiliar em atividades de pentest e Red Team.

![[99 - Anexos/GDS Defence/attachments/f8807797-7f09-4fa5-ace4-cc439fe3611f/image.png]]

---

### **Configurações de Segurança Adicionais**

Mesmo sendo um Red Team, é importante garantir que sua infraestrutura seja segura. Use autenticação multifator (MFA) para proteger suas contas, e sempre monitore seus servidores para detectar atividades suspeitas, garantindo que terceiros não comprometam sua operação.

Além disso, criptografe todas as comunicações entre seu servidor de C2 e os agentes nas máquinas comprometidas. Ferramentas como o **Stunnel** podem ser usadas para criptografar comunicações que não suportam isso nativamente.

![[99 - Anexos/GDS Defence/attachments/ff474c21-ae7b-4f3b-9a3f-157978c090bd/image.png]]

---

### **Conclusão**

A preparação do ambiente é uma das etapas mais importantes de uma campanha de Red Team. Configurar adequadamente seus servidores, ferramentas e domínios não apenas facilita suas operações, mas também reduz as chances de detecção. Lembre-se de que o sucesso de uma operação depende da solidez da preparação.

![[99 - Anexos/GDS Defence/attachments/0cbdc250-0e83-4e4c-bc1a-0162a147e9ac/image.png]]
