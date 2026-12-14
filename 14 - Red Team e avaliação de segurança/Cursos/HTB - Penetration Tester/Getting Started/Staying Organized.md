---
tipo: curso
notion_id: 1c3b843c69aa81f7964ef53724729f97
fonte_url: https://app.notion.com/p/1c3b843c69aa81f7964ef53724729f97
titulo_original: Staying Organized
caminho_original:
- GDS Defence
- Cursos
- Penetration Tester Course (HTB)
- Nova base de dados
- Getting Started
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:47:35.557Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Penetration Tester Course (HTB)/Untitled/Getting Started/Tópicos/Staying Organized 1c3b843c69aa81f7964ef53724729f97.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Penetration Tester Course (HTB)
modulo: Getting Started
---
# Staying Organized

[[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/00 - Curso - Penetration Tester Course (HTB)#Getting Started|Penetration Tester Course (HTB)]]

Capítulo: 3
Tema: Setup

### Mantendo a Organização

Seja realizando avaliações para clientes, jogando CTFs, fazendo um curso na Academy ou em outro lugar, ou jogando caixas/laboratórios no **Hack The Box (HTB)**, a organização é sempre crucial. É essencial priorizar uma documentação clara e precisa desde o início. Essa habilidade será útil independentemente do caminho que seguirmos na segurança da informação ou em outras carreiras.

### Estrutura de Pastas

Ao atacar uma caixa, laboratório ou ambiente de cliente, devemos ter uma estrutura de pastas clara na nossa máquina de ataque para salvar dados como: informações de escopo, dados de enumeração, evidências de tentativas de exploração, dados sensíveis como credenciais e outros dados obtidos durante as fases de reconhecimento, exploração e pós-exploração. Uma estrutura de pastas exemplo pode ser assim:

```
Gabriel D@htb[/htb]$ tree Projects/

Projects/
└── Acme Company
    ├── EPT
    │   ├── evidence
    │   │   ├── credentials
    │   │   ├── data
    │   │   └── screenshots
    │   ├── logs
    │   ├── scans
    │   ├── scope
    │   └── tools
    └── IPT
        ├── evidence
        │   ├── credentials
        │   ├── data
        │   └── screenshots
        ├── logs
        ├── scans
        ├── scope
        └── tools
```

Aqui, temos uma pasta para o cliente **Acme Company** com duas avaliações: **Internal Penetration Test (IPT)** e **External Penetration Test (EPT)**. Dentro de cada pasta, há subpastas para armazenar dados de varreduras, ferramentas relevantes, logs, informações de escopo (como listas de IPs/redes para serem usadas em ferramentas de varredura) e uma pasta de evidências, que pode conter credenciais obtidas durante a avaliação, dados relevantes e capturas de tela.

A organização de pastas é uma preferência pessoal. Algumas pessoas criam uma pasta para cada host-alvo e salvam as capturas de tela dentro dela, enquanto outras organizam suas anotações por host ou rede e salvam capturas de tela diretamente na ferramenta de anotações. Experimente diferentes estruturas de pastas e veja o que funciona melhor para você manter-se organizado e eficiente.

### Ferramentas de Anotações

Produtividade e organização são muito importantes. Um testador de penetração altamente técnico, mas desorganizado, terá dificuldades para ter sucesso nesta indústria. Existem várias ferramentas que podem ser usadas para organização e anotações. A escolha de uma ferramenta de anotações é algo muito pessoal. Algumas pessoas podem não precisar de recursos que outras consideram essenciais para seu fluxo de trabalho. Algumas ótimas opções para explorar incluem:

- **Cherrytree**
- **Visual Studio Code**
- **Evernote**
- **Notion**
- **GitBook**
- **Sublime Text**
- **Notepad++**

Algumas dessas ferramentas são mais focadas em anotações, enquanto outras, como **Notion** e **GitBook**, oferecem recursos mais avançados, como a criação de páginas no estilo Wiki, cheatsheets e mais. É importante garantir que qualquer dado de cliente seja armazenado localmente e não sincronizado na nuvem ao usar essas ferramentas em avaliações do mundo real.

**Dica**: Aprender a linguagem **Markdown** é fácil e muito útil para tomar notas, já que pode ser representada de maneira visualmente atraente e organizada.

### Outras Ferramentas e Dicas

Todo profissional de infosec deve manter uma base de conhecimento. Essa base pode ser no formato de sua escolha (embora as ferramentas acima sejam recomendadas). Essa base de conhecimento deve conter guias rápidos de referência para tarefas de configuração que realizamos em avaliações e cheatsheets com comandos comuns que utilizamos em cada fase de uma avaliação.

Conforme completamos caixas, laboratórios, avaliações, cursos de treinamento, etc., devemos agregar todos os payloads, comandos e dicas, pois nunca sabemos quando eles podem ser úteis. Ter essas informações acessíveis aumentará nossa eficiência e produtividade geral. Cada módulo da **HTB Academy** contém um cheatsheet de comandos relevantes mostrados nas seções do módulo, que você pode baixar e guardar para referência futura.

Também devemos manter checklists, templates de relatórios para diferentes tipos de avaliações e construir um banco de dados de descobertas/vulnerabilidades. Esse banco pode ser um simples planilha ou algo mais complexo, contendo o título da descoberta, descrição, impacto, conselhos de remediação e referências. Ter essas descobertas já escritas economizará tempo e retrabalho durante a fase de relatórios, já que a maior parte das descobertas estará pronta e só precisará de pequenas customizações para o ambiente alvo.

### Próximos Passos

Experimente várias ferramentas de anotações e desenvolva a estrutura de pastas que funcione para você e que corresponda à sua metodologia. Comece cedo, para que isso se torne um hábito! O guia prático do Nibbles, mais adiante neste módulo, é uma excelente oportunidade para praticar nossa documentação. Além disso, este módulo contém muitos comandos que são úteis para adicionar ao nosso cheatsheet de comandos comuns.

---

Essa abordagem ajuda a manter a organização, crucial para gerenciar e documentar adequadamente todas as fases de uma avaliação de segurança.
