---
tipo: referência
notion_id: 1c3b843c69aa8119aef8caecd26ed5b4
fonte_url: https://app.notion.com/p/1c3b843c69aa8119aef8caecd26ed5b4
titulo_original: Auditoria de Segurança
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Nmap para Iniciantes
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.960Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- tema/auditoria-e-conformidade
- estudo/capitulo
- tecnologia/nmap
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Auditoria de Segurança 1c3b843c69aa8119aef8caecd26ed5b4.md
cobertura_conteudo: a_revisar
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar o trecho sobre as seções 11.1–11.2 com o capítulo original e definir se é resumo parcial ou referência completa.
areas_de_origem:
- 22 - Governança, riscos e conformidade
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 11
areas_relacionadas:
- area/governanca-riscos-e-conformidade
ordem_leitura: 22
---
# 11 - Auditoria de Segurança

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/10 - Reconhecimento e Enumeração|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/12 - Monitoramento de Rede|Próximo →]]

Capítulo: 11
Parte: 4
Tópico: Casos de Uso

Após o reconhecimento, é hora de identificar vulnerabilidades em serviços e dispositivos.

---

### **11.1 Identificando Vulnerabilidades Conhecidas**

1. **Com NSE (Nmap Scripting Engine)**:
Execute scripts específicos para detecção de vulnerabilidades:
    
    ```bash
    nmap --script vuln 192.168.1.1
    ```
    
2. **Scripts de vulnerabilidades específicas**:
    - Apache Struts (CVE-2017-5638):
        
        ```bash
        nmap --script http-vuln-cve2017-5638 -p80 192.168.1.1
        ```
        
3. **Detecção de vulnerabilidades SMB**:
    
    ```bash
    nmap --script smb-vuln-ms17-010 -p445 192.168.1.1
    ```
    

---

### **11.2 Avaliando Configurações de Segurança**

1. **Detecção de senhas padrão**:
    - Usando o script `http-default-accounts`:
        
        ```bash
        nmap --script http-default-accounts 192.168.1.1
        ```
        
2. **Verificação de segurança SSH**:
    - Para descobrir métodos de autenticação suportados:
        
        ```bash
        nmap --script ssh-auth-methods -p22 192.168.1.1
        ```
        
3. **Enumeração SNMP**:
    - Verifique configurações SNMP mal protegidas:
        
        ```bash
        nmap --script snmp-info -p161 192.168.1.1
        ```
