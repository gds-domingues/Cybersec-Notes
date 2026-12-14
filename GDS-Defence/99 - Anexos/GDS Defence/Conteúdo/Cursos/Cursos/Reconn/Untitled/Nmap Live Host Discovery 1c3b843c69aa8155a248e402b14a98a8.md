# Nmap Live Host Discovery

Tags: Nmap

Você aprendeu como os protocolos **ARP**, **ICMP**, **TCP** e **UDP** podem detectar hosts ativos ao completar esta sala. Qualquer resposta de um host é uma indicação de que ele está online. Abaixo está um resumo rápido das opções de linha de comando do **Nmap** que cobrimos.

### Tipos de Varredura e Exemplos de Comando:

- **Varredura ARP**:
    
    Exemplo: `sudo nmap -PR -sn MACHINE_IP/24`
    
- **Varredura ICMP Echo**:
    
    Exemplo: `sudo nmap -PE -sn MACHINE_IP/24`
    
- **Varredura ICMP Timestamp**:
    
    Exemplo: `sudo nmap -PP -sn MACHINE_IP/24`
    
- **Varredura ICMP Address Mask**:
    
    Exemplo: `sudo nmap -PM -sn MACHINE_IP/24`
    
- **Varredura TCP SYN Ping** (para as portas 22, 80, 443):
    
    Exemplo: `sudo nmap -PS22,80,443 -sn MACHINE_IP/30`
    
- **Varredura TCP ACK Ping** (para as portas 22, 80, 443):
    
    Exemplo: `sudo nmap -PA22,80,443 -sn MACHINE_IP/30`
    
- **Varredura UDP Ping** (para as portas 53, 161, 162):
    
    Exemplo: `sudo nmap -PU53,161,162 -sn MACHINE_IP/30`
    

Lembre-se de adicionar **-sn** se você estiver interessado apenas na descoberta de hosts sem fazer uma varredura de portas. Se você não usar o **-sn**, o Nmap realizará automaticamente uma varredura de portas nos hosts ativos.

### Opções e seus Propósitos:

- **n**: Não faz a consulta DNS
- **R**: Faz uma consulta DNS reversa para todos os hosts
- **sn**: Apenas descoberta de hosts (sem escaneamento de portas)