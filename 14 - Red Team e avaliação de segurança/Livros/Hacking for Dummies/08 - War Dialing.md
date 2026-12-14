---
tipo: referência
notion_id: 1c3b843c69aa815485c1e9f7de38d513
fonte_url: https://app.notion.com/p/1c3b843c69aa815485c1e9f7de38d513
titulo_original: War Dialing
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Hacking for Dummies
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.319Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Hacking for Dummies/Untitled/War Dialing 1c3b843c69aa815485c1e9f7de38d513.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: capitulo
obra: Hacking for Dummies
capitulo: 8
ordem_leitura: 16
---
# 08 - War Dialing

[[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/00 - Índice - Hacking for Dummies|Hacking for Dummies]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/07 - Senhas|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/09 - Infraestrutura de Rede|Próximo →]]

Capítulo: 8
Parte: 3
Tópico: Hackeando a Rede

### **Introdução ao War Dialing**

War dialing, ou discagem em massa, é o uso de um computador para automaticamente testar linhas telefônicas em busca de modems ativos. Essa prática, popularizada no filme *WarGames* (1983), é importante para avaliar vulnerabilidades em sistemas de acesso remoto que podem comprometer a segurança da rede. Este método ainda é relevante em ambientes corporativos com modems e sistemas telefônicos legados, pois uma única conexão dial-up sem proteção adequada pode expor toda a infraestrutura de TI da empresa.

---

### **Vulnerabilidades do Sistema Telefônico**

War dialing pode revelar vulnerabilidades como:

- **Tons de discagem de repetição**: Muitos sistemas telefônicos possuem tons de repetição para manutenção, que podem ser explorados.
- **Correio de voz vulnerável**: Sistemas de correio de voz, especialmente os de trocas privadas (PBX), podem ser comprometidos via discagem, permitindo acesso remoto a hackers.

### **Execução do War Dialing**

Os principais passos para executar um ataque de war dialing incluem:

1. **Coleta de Informações Públicas**: Identifique intervalos de números de telefone relevantes.
2. **Mapeamento das Linhas Telefônicas**: Utilize ferramentas de discagem para identificar linhas ativas.
3. **Identificação de Serviços Ativos**: Verifique quais serviços e autenticações estão disponíveis nas linhas encontradas.
4. **Penetração dos Sistemas Descobertos**: Teste o acesso aos sistemas através das linhas ativas para explorar vulnerabilidades.

### **Ferramentas para War Dialing**

Diversas ferramentas estão disponíveis para war dialing:

- **ToneLoc** e **THC-Scan**: Ferramentas freeware populares.
- **PhoneSweep**: Uma ferramenta comercial robusta, conhecida por suas funcionalidades de relatórios e capacidade de identificar sistemas específicos em conexão.

### **Contramedidas Contra War Dialing**

Para evitar a exploração via war dialing, é recomendável:

- **Limitar a Publicação de Números**: Revele publicamente apenas números necessários para o público.
- **Documentar o Uso de Modems**: Informe e eduque os funcionários sobre o uso seguro de modems.
- **Desabilitar Acesso Inbound**: Desative o acesso inbound para modems, restringindo seu uso a chamadas de saída.
- **Implementar Detecção e Controle de Discagem**: Sistemas como o Sandtrap da Sandstorm Enterprises podem monitorar e bloquear tentativas de discagem não autorizadas.

Esses elementos cobrem as técnicas e precauções de war dialing discutidas no capítulo. Se precisar de informações adicionais ou quiser avançar para o próximo capítulo, estou à disposição.

## Perguntas

- **O que é war dialing?**
Técnica de discagem automática para identificar linhas telefônicas com modems conectados.
- **Qual é o objetivo do war dialing?**
Encontrar modems ativos e potenciais pontos de entrada na rede.
- **Como a war dialing é realizada?**
Utilizando software que liga para uma lista de números e identifica os que possuem modems conectados.
- **Quais são as contramedidas contra war dialing?**
Desativar modems não utilizados e monitorar linhas telefônicas ativas.
- **Qual é o risco de não proteger modems?**
Acesso não autorizado à rede por meio de pontos de entrada desprotegidos.
