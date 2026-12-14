# Monitoramento de Rede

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