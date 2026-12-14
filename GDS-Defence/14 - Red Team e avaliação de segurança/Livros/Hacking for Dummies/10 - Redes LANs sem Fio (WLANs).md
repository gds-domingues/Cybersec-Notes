---
tipo: referência
notion_id: 1c3b843c69aa8185b109c46fc92ff1a0
fonte_url: https://app.notion.com/p/1c3b843c69aa8185b109c46fc92ff1a0
titulo_original: Redes LANs sem Fio (WLANs)
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Hacking for Dummies
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.321Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/redes
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Hacking for Dummies/Untitled/Redes LANs sem Fio (WLANs) 1c3b843c69aa8185b109c46fc92ff1a0.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: capitulo
obra: Hacking for Dummies
capitulo: 10
areas_relacionadas:
- area/redes-e-telecomunicacoes
ordem_leitura: 20
---
# 10 - Redes LANs sem Fio (WLANs)

[[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/00 - Índice - Hacking for Dummies|Hacking for Dummies]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/09 - Infraestrutura de Rede|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/11 - Windows|Próximo →]]

Capítulo: 10
Parte: 3
Tópico: Hackeando a Rede

### **Vulnerabilidades de Redes Sem Fio**

As WLANs, especialmente as baseadas no padrão IEEE 802.11, são altamente suscetíveis a ataques, mais do que redes cabeadas. Se comprometida, uma rede sem fio pode resultar em:

- **Perda de Acesso**: Incluindo interrupção de e-mail, web e outros serviços essenciais.
- **Roubo de Informações Confidenciais**: Dados sensíveis, como senhas e informações de clientes.
- **Responsabilidade Legal**: Acesso não autorizado pode resultar em problemas legais.

Muitos dos problemas de segurança surgem devido a falhas no protocolo 802.11 e na configuração inadequada dos pontos de acesso (APs) e dispositivos sem fio dos usuários.

---

### **Escolha de Ferramentas para Análise de Segurança de WLANs**

Diversas ferramentas são essenciais para avaliar a segurança das WLANs:

1. **Ferramentas para Descoberta de Redes**: **NetStumbler** para Windows e **Kismet** para Linux são populares para detecção de SSIDs e análise de redes.
2. **Ferramentas para Quebra de Criptografia**: **Aircrack** e **AirSnort** são eficazes na captura de pacotes e quebra de chaves WEP, especialmente em redes onde o tráfego é denso.

### **Ataques Comuns a Redes Sem Fio**

Vários ataques podem ser realizados contra WLANs, incluindo:

- **Ataques de Negação de Serviço (DoS)**: Derrubam a rede saturando-a com pacotes, interrompendo o sinal RF.
- **Sequestro de Sessão (Man-in-the-Middle)**: Ferramentas como **ESSID-jack** permitem que um atacante intercepte dados trocados entre cliente e ponto de acesso.
- **Jamming de Sinal**: Interfere no sinal dos APs, forçando clientes a se conectarem a um AP falso.

### **Contramedidas para Segurança em Redes Sem Fio**

Para mitigar riscos de ataques a WLANs, recomenda-se:

1. **Criptografia Robusta**: Utilize WPA ou WPA2 com chaves pré-compartilhadas (PSK) ou autenticação baseada em servidor, como RADIUS, que gerencia as credenciais dos usuários.
2. **Monitoramento Contínuo e Controle de Acessos**: Habilitar filtragem de endereços MAC pode adicionar uma camada de proteção, embora MAC spoofing seja uma técnica comum entre invasores.

## Perguntas

- **Quais são as vulnerabilidades comuns em redes sem fio?**
    
    Configurações padrão, falta de criptografia e uso de protocolos inseguros como WEP.
    
- **Como a criptografia ajuda na segurança de redes sem fio?**
    
    Impede que invasores leiam dados transmitidos na rede, mesmo que consigam interceptá-los.
    
- **O que é um ponto de acesso (AP) desonesto?**
    
    É um ponto de acesso não autorizado que pode ser usado para interceptar dados ou realizar ataques de man-in-the-middle.
    
- **Como proteger a rede contra APs desonestos?**
    
    Monitorar a rede em busca de dispositivos não autorizados e restringir o acesso físico.
    
- **Quais são as boas práticas para segurança de redes sem fio?**
    
    Usar criptografia WPA2 ou WPA3, desativar SSID broadcasting e implementar autenticação multifator.
