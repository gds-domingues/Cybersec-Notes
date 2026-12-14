---
tipo: referência
notion_id: 1c3b843c69aa8108b079d427fcd9fe05
fonte_url: https://app.notion.com/p/1c3b843c69aa8108b079d427fcd9fe05
titulo_original: Monitoramento de Rede
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Nmap para Iniciantes
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.959Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/redes
- tecnologia/nmap
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Monitoramento de Rede 1c3b843c69aa8108b079d427fcd9fe05.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 12
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 24
---
# 12 - Monitoramento de Rede

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/11 - Auditoria de Segurança|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/13 - Análise de Sistemas IoT|Próximo →]]

Capítulo: 12
Parte: 4
Tópico: Casos de Uso

O Nmap não se limita à descoberta inicial; ele também pode ser usado para monitorar alterações em uma rede.

---

### **12.1 Detectando Novos Dispositivos**

1. **Verificação agendada de uma rede**:
Configure um cronjob para escanear periodicamente:
    
    ```bash
    nmap -sn 192.168.1.0/24 -oX scan_results.xml
    ```
    
2. **Comparação de escaneamentos antigos e novos**:
Use a ferramenta `ndiff` para comparar dois escaneamentos:
    
    ```bash
    ndiff scan_old.xml scan_new.xml
    ```
    

---

### **12.2 Detectando Serviços Inesperados**

1. **Verificação de portas abertas recentemente**:
Salve resultados e compare para identificar mudanças:
    
    ```bash
    nmap -p- 192.168.1.1 -oX scan_results.xml
    ```
    
2. **Automatizando alertas**:
Crie um script para enviar notificações quando novas portas forem abertas.
