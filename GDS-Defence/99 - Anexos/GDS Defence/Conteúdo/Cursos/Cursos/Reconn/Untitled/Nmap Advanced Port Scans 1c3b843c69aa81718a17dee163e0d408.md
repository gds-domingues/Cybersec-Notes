# Nmap Advanced Port Scans

Tags: Nmap

### Tipos de Varredura de Portas e Exemplos de Comando:

- **Varredura TCP Null**:
    
    Exemplo: `sudo nmap -sN MACHINE_IP`
    
- **Varredura TCP FIN**:
    
    Exemplo: `sudo nmap -sF MACHINE_IP`
    
- **Varredura TCP Xmas**:
    
    Exemplo: `sudo nmap -sX MACHINE_IP`
    
- **Varredura TCP Maimon**:
    
    Exemplo: `sudo nmap -sM MACHINE_IP`
    
- **Varredura TCP ACK**:
    
    Exemplo: `sudo nmap -sA MACHINE_IP`
    
- **Varredura TCP Window**:
    
    Exemplo: `sudo nmap -sW MACHINE_IP`
    
- **Varredura TCP Personalizada**:
    
    Exemplo: `sudo nmap --scanflags URGACKPSHRSTSYNFIN MACHINE_IP`
    
- **Spoofing de IP de Origem**:
    
    Exemplo: `sudo nmap -S SPOOFED_IP MACHINE_IP`
    
- **Spoofing de Endereço MAC**:
    
    Exemplo: `--spoof-mac SPOOFED_MAC`
    
- **Varredura com Decoy**:
    
    Exemplo: `nmap -D DECOY_IP,ME MACHINE_IP`
    
- **Varredura Idle (Zombie)**:
    
    Exemplo: `sudo nmap -sI ZOMBIE_IP MACHINE_IP`
    
- **Fragmentar dados IP em 8 bytes**:
    
    Exemplo: `-f`
    
- **Fragmentar dados IP em 16 bytes**:
    
    Exemplo: `-ff`
    

### Opções e seus Propósitos:

- **-source-port PORT_NUM**: Especifica o número da porta de origem
- **-data-length NUM**: Acrescenta dados aleatórios para atingir o comprimento especificado

Esses tipos de varredura se baseiam em configurar flags TCP de maneiras inesperadas para provocar respostas das portas. As varreduras **Null**, **FIN** e **Xmas** provocam respostas de portas fechadas, enquanto as varreduras **Maimon**, **ACK** e **Window** provocam respostas tanto de portas abertas quanto fechadas.

### Opções Adicionais e seus Propósitos:

- **-reason**: Explica como o Nmap chegou à sua conclusão
- **v**: Saída detalhada
- **vv**: Saída muito detalhada
- **d**: Depuração (debugging)
- **dd**: Mais detalhes para depuração