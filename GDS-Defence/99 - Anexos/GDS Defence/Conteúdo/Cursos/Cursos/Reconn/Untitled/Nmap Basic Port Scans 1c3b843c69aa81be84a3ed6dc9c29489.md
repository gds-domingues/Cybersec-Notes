# Nmap Basic Port Scans

Tags: Nmap

### Tipos de Varredura de Portas e Exemplos de Comando:

- **Varredura TCP Connect**:
    
    Exemplo: `nmap -sT MACHINE_IP`
    
- **Varredura TCP SYN**:
    
    Exemplo: `sudo nmap -sS MACHINE_IP`
    
- **Varredura UDP**:
    
    Exemplo: `sudo nmap -sU MACHINE_IP`
    

Esses tipos de varredura são um bom ponto de partida para descobrir serviços TCP e UDP em execução em um host-alvo.

### Opções e seus Propósitos:

- **p-**: Varre todas as portas
- **p1-1023**: Varre as portas de 1 a 1023
- **F**: Varre as 100 portas mais comuns
- **r**: Varre as portas em ordem consecutiva
- **T<0-5>**: Define a velocidade da varredura (T0 sendo a mais lenta e T5 a mais rápida)
- **-max-rate 50**: Limita a taxa a 50 pacotes por segundo
- **-min-rate 15**: Garante uma taxa mínima de 15 pacotes por segundo
- **-min-parallelism 100**: Garante pelo menos 100 sondagens em paralelo