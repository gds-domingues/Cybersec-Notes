# Passive Reconnaissance

Tags: Reconnaissance

Focamos em **reconhecimento passivo**. Em particular, abordamos ferramentas de linha de comando como **whois**, **nslookup** e **dig**. Também discutimos dois serviços públicos disponíveis: **DNSDumpster** e **Shodan.io**. O grande poder dessas ferramentas está no fato de que você pode coletar informações sobre seus alvos sem se conectar diretamente a eles. Além disso, a quantidade de informações que você pode encontrar utilizando essas ferramentas pode ser enorme, especialmente quando você domina as opções de busca e se acostuma a interpretar os resultados.

### Propósito e Exemplos de Comandos:

- **Buscar o registro WHOIS**:
    
    Exemplo: `whois tryhackme.com`
    
- **Buscar registros DNS do tipo A** (endereço IP associado a um domínio):
    
    Exemplo: `nslookup -type=A tryhackme.com`
    
- **Buscar registros DNS MX** (servidores de e-mail) em um servidor DNS específico:
    
    Exemplo: `nslookup -type=MX tryhackme.com 1.1.1.1`
    
- **Buscar registros DNS TXT** (informações adicionais sobre o domínio):
    
    Exemplo: `nslookup -type=TXT tryhackme.com`
    
- **Buscar registros DNS A** usando o comando `dig`:
    
    Exemplo: `dig tryhackme.com A`
    
- **Buscar registros DNS MX** em um servidor DNS específico com `dig`:
    
    Exemplo: `dig @1.1.1.1 tryhackme.com MX`
    
- **Buscar registros DNS TXT** com `dig`:
    
    Exemplo: `dig tryhackme.com TXT`