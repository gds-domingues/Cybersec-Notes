# FAQ do Nmap

Capítulo: 19
Parte: 6
Tópico: Apêndices

### **21.1 Perguntas Frequentes**

1. **Preciso de privilégios administrativos para usar o Nmap?**
    - Não, mas algumas opções como `sS` ou `O` exigem acesso root.
2. **Por que o escaneamento UDP é tão lento?**
    - O UDP não envia respostas consistentes como o TCP. Use `-max-retries` para acelerar:
        
        ```bash
        nmap -sU --max-retries 3 192.168.1.1
        ```
        
3. **O Nmap pode escanear através da Internet?**
    - Sim, mas use alvos autorizados e com permissão explícita.
4. **O que significa o erro "Host seems down"?**
    - Pode ser que o host esteja offline ou bloqueando ICMP. Tente forçar o escaneamento:
        
        ```bash
        nmap -Pn 192.168.1.1
        ```