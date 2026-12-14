---
tipo: curso
notion_id: 1c3b843c69aa81ba987fec5828c5e082
fonte_url: https://app.notion.com/p/1c3b843c69aa81ba987fec5828c5e082
titulo_original: Virtual Hosts
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Information Gathering - Web Edition
- Info Gathering Notes
tags_originais:
- DNS
ultima_edicao_origem: '2025-03-27T17:41:51.993Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- tecnologia/dns
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Virtual Hosts 1c3b843c69aa81ba987fec5828c5e082.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Information Gathering - Web Edition
---
# Virtual Hosts

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: DNS
Página: 9

### Virtual Hosts: Como Funcionam e a Descoberta de Subdomínios

Uma vez que o DNS direciona o tráfego para o servidor correto, a configuração do servidor web se torna crucial para determinar como as solicitações recebidas são tratadas. Servidores web como Apache, Nginx ou IIS são projetados para hospedar múltiplos sites ou aplicações em um único servidor. Eles alcançam isso através do hospedagem virtual, que permite diferenciar entre domínios, subdomínios ou mesmo sites separados com conteúdo distinto.

### Como Funcionam os Virtual Hosts: Entendendo VHosts e Subdomínios

No cerne do hospedagem virtual está a capacidade dos servidores web distinguirem entre vários sites ou aplicações que compartilham o mesmo endereço IP. Isso é alcançado aproveitando o cabeçalho HTTP Host, uma informação incluída em cada solicitação HTTP enviada por um navegador web.

- **Subdomínios**: São extensões de um nome de domínio principal (por exemplo, blog.example.com é um subdomínio de example.com). Subdomínios geralmente têm seus próprios registros DNS, apontando para o mesmo endereço IP do domínio principal ou um diferente. Eles podem ser usados para organizar diferentes seções ou serviços de um site.
- **Virtual Hosts (VHosts)**: São configurações dentro de um servidor web que permitem hospedar múltiplos sites ou aplicações em um único servidor. Eles podem estar associados a domínios de primeiro nível (por exemplo, example.com) ou subdomínios (por exemplo, dev.example.com). Cada virtual host pode ter sua própria configuração separada, permitindo controle preciso sobre como as solicitações são tratadas.

Se um virtual host não possui um registro DNS, ainda é possível acessá-lo modificando o arquivo hosts em sua máquina local. Esse arquivo permite mapear manualmente um nome de domínio para um endereço IP, ignorando a resolução DNS.

Os sites frequentemente têm subdomínios que não são públicos e não aparecem nos registros DNS. Esses subdomínios são acessíveis apenas internamente ou através de configurações específicas. A fuzzing de VHosts é uma técnica para descobrir subdomínios públicos e não públicos e VHosts testando vários nomes de host contra um endereço IP conhecido.

Os virtual hosts também podem ser configurados para usar diferentes domínios, não apenas subdomínios. Por exemplo:

```
# Exemplo de configuração de hospedagem virtual baseada em nome no Apache
<VirtualHost *:80>
    ServerName www.example1.com
    DocumentRoot /var/www/example1
</VirtualHost>

<VirtualHost *:80>
    ServerName www.example2.org
    DocumentRoot /var/www/example2
</VirtualHost>

<VirtualHost *:80>
    ServerName www.another-example.net
    DocumentRoot /var/www/another-example
</VirtualHost>
```

Aqui, example1.com, example2.org e another-example.net são domínios distintos hospedados no mesmo servidor. O servidor web usa o cabeçalho Host para servir o conteúdo apropriado com base no nome de domínio solicitado.

### Busca de Virtual Hosts pelo Servidor

O seguinte ilustra o processo de como um servidor web determina o conteúdo correto para servir com base no cabeçalho Host:

![[99 - Anexos/GDS Defence/attachments/e613502d-756f-4e74-b570-91d6e1d5cd9e/Untitled.png]]

1. **Navegador Solicita um Site**: Quando você digita um nome de domínio (por exemplo, [www.inlanefreight.com](http://www.inlanefreight.com/)) em seu navegador, ele inicia uma solicitação HTTP para o servidor web associado ao endereço IP desse domínio.
2. **Cabeçalho Host Revela o Domínio**: O navegador inclui o nome de domínio no cabeçalho Host da solicitação, que atua como um rótulo para informar ao servidor web qual site está sendo solicitado.
3. **Servidor Web Determina o Virtual Host**: O servidor web recebe a solicitação, examina o cabeçalho Host e consulta sua configuração de virtual host para encontrar uma entrada correspondente ao nome de domínio solicitado.
4. **Servindo o Conteúdo Correto**: Ao identificar a configuração de virtual host correta, o servidor web recupera os arquivos e recursos correspondentes a esse site a partir de seu diretório raiz de documentos e os envia de volta para o navegador como resposta HTTP.

Em essência, o cabeçalho Host funciona como um interruptor, permitindo que o servidor web determine dinamicamente qual site servir com base no nome de domínio solicitado pelo navegador.

### Tipos de Hospedagem Virtual

Existem três tipos principais de hospedagem virtual, cada um com suas vantagens e desvantagens:

- **Hospedagem Virtual Baseada em Nome**: Este método depende exclusivamente do cabeçalho HTTP Host para distinguir entre sites. É o método mais comum e flexível, pois não requer múltiplos endereços IP. É econômico, fácil de configurar e suporta a maioria dos servidores web modernos. No entanto, requer que o servidor web suporte hospedagem virtual baseada em nome e pode ter limitações com certos protocolos como SSL/TLS.
- **Hospedagem Virtual Baseada em IP**: Este tipo de hospedagem atribui um endereço IP único para cada site hospedado no servidor. O servidor determina qual site servir com base no endereço IP para o qual a solicitação foi enviada. Não depende do cabeçalho Host, pode ser usado com qualquer protocolo e oferece melhor isolamento entre os sites. No entanto, requer múltiplos endereços IP, que podem ser caros e menos escaláveis.
- **Hospedagem Virtual Baseada em Porta**: Diferentes sites são associados a portas diferentes no mesmo endereço IP. Por exemplo, um site pode ser acessível na porta 80, enquanto outro está na porta 8080. A hospedagem virtual baseada em porta pode ser usada quando os endereços IP são limitados, mas não é tão comum ou fácil de usar quanto a hospedagem virtual baseada em nome e pode exigir que os usuários especifiquem o número da porta na URL.

### Ferramentas de Descoberta de Virtual Hosts

Embora a análise manual de cabeçalhos HTTP e pesquisas reversas de DNS possam ser eficazes, ferramentas especializadas de descoberta de virtual hosts automatizam e simplificam o processo, tornando-o mais eficiente e abrangente. Essas ferramentas empregam diversas técnicas para sondar o servidor-alvo e descobrir virtual hosts potenciais.

Algumas ferramentas disponíveis para ajudar na descoberta de virtual hosts incluem:

| Ferramenta | Descrição | Características |
| --- | --- | --- |
| gobuster | Ferramenta multiuso frequentemente usada para brute-forcing de diretórios/arquivos, mas também eficaz para descoberta de virtual hosts. | Rápida, suporta múltiplos métodos HTTP, pode usar wordlists personalizadas. |
| Feroxbuster | Semelhante ao Gobuster, mas com uma implementação baseada em Rust, conhecida por sua velocidade e flexibilidade. | Suporta recursão, descoberta de wildcards e vários filtros. |
| ffuf | Outro fuzzer web rápido que pode ser usado para descoberta de virtual hosts fuzzing do cabeçalho Host. | Entrada de wordlist personalizável e opções de filtragem. |

### Gobuster

Gobuster é uma ferramenta versátil comumente usada para brute-forcing de diretórios e arquivos, mas também se destaca na descoberta de virtual hosts. Ele envia sistematicamente solicitações HTTP com diferentes cabeçalhos Host para um endereço IP-alvo e analisa as respostas para identificar virtual hosts válidos.

Antes de usar Gobuster para descoberta de virtual hosts, é necessário preparar algumas coisas:

- **Identificação do Alvo**: Primeiro, identifique o endereço IP do servidor web alvo. Isso pode ser feito através de pesquisas de DNS ou outras técnicas de reconhecimento.
- **Preparação da Wordlist**: Prepare uma wordlist contendo nomes potenciais de virtual host. Você pode usar uma wordlist pré-compilada, como SecLists, ou criar uma personalizada com base na indústria do seu alvo, convenções de nomenclatura ou outras informações relevantes.

O comando Gobuster para bruteforce de cabeçalhos vhosts geralmente se parece com isso:

```bash
gobuster vhost -u http://<endereço_IP_alvo> -w <arquivo_wordlist> --append-domain
```

- **u**: Especifica o URL-alvo (substitua `<endereço_IP_alvo>` pelo IP real).
- **w**: Especifica o arquivo de wordlist (substitua `<arquivo_wordlist>` pelo caminho para sua wordlist).
- **-append-domain**: Anexa o domínio base a cada palavra na wordlist.

Em versões mais recentes do Gobuster, o uso de `--append-domain` é necessário para anexar o domínio base a cada palavra na wordlist ao realizar a descoberta de virtual hosts. Este flag garante que o Gobuster construa corretamente os nomes completos de virtual hosts, essencial para a enumeração precisa de subdomínios potenciais. Em versões mais antigas do Gobuster, essa funcionalidade era tratada de forma diferente, e a flag `--append-domain` não era necessária. Usuários de versões mais antigas podem não encontrar essa flag disponível ou necessária, já que a ferramenta anexava o domínio base por padrão ou empregava um mecanismo diferente para geração de virtual hosts.

Gobuster emitirá virtual hosts potenciais conforme os descobrir. Analise os resultados cuidadosamente, observando quaisquer descobertas incomuns ou interessantes. Pode ser necessário investigação adicional para confirmar a existência e funcionalidade dos virtual hosts descobertos.

Além disso, há outros argumentos que valem a pena conhecer:

- Considere usar a flag `t` para aumentar o número de threads para uma varredura mais rápida.
- A flag `k` pode ignorar erros de certificado SSL/TLS.
- Use a flag `o` para salvar a saída em um arquivo para análise posterior.

A descoberta de virtual hosts pode gerar tráfego significativo e pode ser detectada por sistemas de detecção de intrusões (IDS) ou firewalls de aplicativos web (WAF). Exerça cautela e obtenha autorização adequada antes de escanear quaisquer alvos.

Espero que este guia sobre virtual hosts e sua descoberta seja útil para entender melhor como os servidores web gerenciam múltiplos sites e subdomínios, bem como as ferramentas disponíveis para explorar essas configurações.
