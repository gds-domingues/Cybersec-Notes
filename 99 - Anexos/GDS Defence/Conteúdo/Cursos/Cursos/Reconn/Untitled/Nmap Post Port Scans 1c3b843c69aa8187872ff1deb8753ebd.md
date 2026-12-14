# Nmap Post Port Scans

Tags: Nmap

Aprendemos como detectar os serviços em execução e suas versões, juntamente com o sistema operacional do host. Aprendemos a habilitar o **traceroute** e cobrimos a seleção de um ou mais **scripts** para auxiliar nos testes de penetração. Por fim, discutimos os diferentes formatos para salvar os resultados das varreduras para referência futura. A tabela abaixo resume as opções mais importantes que abordamos nesta sala.

### Opções e seus Significados:

- **sV**: Determina informações sobre o serviço/versão nas portas abertas
- **sV --version-light**: Testa as sondagens mais prováveis (2)
- **sV --version-all**: Testa todas as sondagens disponíveis (9)
- **O**: Detecta o sistema operacional (OS)
- **-traceroute**: Executa o traceroute para o alvo
- **-script=SCRIPTS**: Executa scripts do Nmap
- **sC ou --script=default**: Executa os scripts padrões
- **A**: Equivalente a `sV -O -sC --traceroute`
- **oN**: Salva a saída em formato normal
- **oG**: Salva a saída em formato "grepable" (para fácil filtragem com grep)
- **oX**: Salva a saída em formato XML
- **oA**: Salva a saída nos formatos normal, XML e grepable simultaneamente