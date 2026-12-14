---
tipo: curso
notion_id: 1c3b843c69aa81758a10c3a6e6df2efb
fonte_url: https://app.notion.com/p/1c3b843c69aa81758a10c3a6e6df2efb
titulo_original: Performance
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Nmap Enumeration
- NMAP Notes
tags_originais:
- Enumeration
ultima_edicao_origem: '2025-03-27T17:44:20.096Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Nmap Enumeration/NMAP Notes/Performance 1c3b843c69aa81758a10c3a6e6df2efb.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: Nmap Enumeration
---
# Performance

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Nmap Enumeration|Bug Bounty Course]]

Tags: Enumeration
Página: 8

**Desempenho de Varredura**

O desempenho de varredura desempenha um papel significativo quando precisamos varrer uma extensa rede ou lidar com uma baixa largura de banda de rede. Podemos usar várias opções para dizer ao Nmap com que rapidez (-T <0-5>), com que frequência (--min-parallelism <número>), quais timeouts (--max-rtt-timeout <tempo>) os pacotes de teste devem ter, quantos pacotes devem ser enviados simultaneamente (--min-rate <número>), e com quantas tentativas (--max-retries <número>) os alvos devem ser varridos.

**Timeouts**

Quando o Nmap envia um pacote, leva algum tempo (Round-Trip-Time - RTT) para receber uma resposta da porta escaneada. Geralmente, o Nmap começa com um timeout alto (--min-RTT-timeout) de 100ms. Vamos ver um exemplo varrendo toda a rede com 256 hosts, incluindo as top 100 portas.

**Varredura Padrão**

```bash
sudo nmap 10.129.2.0/24 -F
```

```
Nmap concluído: 256 endereços IP (10 hosts ativos) varridos em 39,44 segundos
```

**RTT Otimizado**

```bash
sudo nmap 10.129.2.0/24 -F --initial-rtt-timeout 50ms --max-rtt-timeout 100ms
```

```
Nmap concluído: 256 endereços IP (8 hosts ativos) varridos em 12,29 segundos
```

**Opções de Varredura**

- **10.129.2.0/24:** Varre a rede alvo especificada.
- **F:** Varre as top 100 portas.
- **-initial-rtt-timeout 50ms:** Define o timeout inicial RTT especificado.
- **-max-rtt-timeout 100ms:** Define o timeout máximo RTT especificado.

Ao comparar as duas varreduras, vemos que encontramos dois hosts a menos com a varredura otimizada, mas a varredura levou apenas um quarto do tempo. Podemos concluir que definir um timeout inicial RTT (--initial-rtt-timeout) muito curto pode fazer com que ignoremos hosts.

**Número Máximo de Retries**

Outra forma de aumentar a velocidade das varreduras é especificar a taxa de retry dos pacotes enviados (--max-retries). O valor padrão para a taxa de retry é 10, então se o Nmap não receber uma resposta de uma porta, ele não enviará mais pacotes para a porta e a ignorará.

**Varredura Padrão**

```bash
sudo nmap 10.129.2.0/24 -F | grep "/tcp" | wc -l
```

```
23
```

**Retries Reduzidos**

```bash
sudo nmap 10.129.2.0/24 -F --max-retries 0 | grep "/tcp" | wc -l
```

```
21
```

**Opções de Varredura**

- **10.129.2.0/24:** Varre a rede alvo especificada.
- **F:** Varre as top 100 portas.
- **-max-retries 0:** Define o número de retries que serão executados durante a varredura.

Novamente, percebemos que acelerar pode ter também um efeito negativo em nossos resultados, o que significa que podemos perder informações importantes.

**Taxas**

Durante um teste de penetração white-box, podemos ser colocados na lista branca dos sistemas de segurança para verificar os sistemas na rede em busca de vulnerabilidades e não apenas testar as medidas de proteção. Se conhecermos a largura de banda da rede, podemos trabalhar com a taxa de pacotes enviados, o que acelera significativamente nossas varreduras com o Nmap. Ao definir a taxa mínima (--min-rate <número>) para enviar pacotes, dizemos ao Nmap para enviar simultaneamente o número especificado de pacotes e tentar manter a taxa correspondente.

**Varredura Padrão**

```bash
sudo nmap 10.129.2.0/24 -F -oN tnet.default
```

```
Nmap concluído: 256 endereços IP (10 hosts ativos) varridos em 29,83 segundos
```

**Varredura Otimizada**

```bash
sudo nmap 10.129.2.0/24 -F -oN tnet.minrate300 --min-rate 300
```

```
Nmap concluído: 256 endereços IP (10 hosts ativos) varridos em 8,67 segundos
```

**Opções de Varredura**

- **10.129.2.0/24:** Varre a rede alvo especificada.
- **F:** Varre as top 100 portas.
- **oN tnet.minrate300:** Salva os resultados em formatos normais, iniciando pelo nome de arquivo especificado.
- **-min-rate 300:** Define o número mínimo de pacotes a serem enviados por segundo.

**Varredura Padrão - Portas Abertas Encontradas**

```bash
cat tnet.default | grep "/tcp" | wc -l
```

```
23
```

**Varredura Otimizada - Portas Abertas Encontradas**

```bash
cat tnet.minrate300 | grep "/tcp" | wc -l
```

```
23
```

**Timing**

Porque tais configurações nem sempre podem ser otimizadas manualmente, como em um teste de penetração black-box, o Nmap oferece seis diferentes modelos de timing (-T <0-5>) para nós utilizarmos. Esses valores (0-5) determinam a agressividade de nossas varreduras. Isso também pode ter efeitos negativos se a varredura for muito agressiva, e os sistemas de segurança podem nos bloquear devido ao tráfego de rede gerado. O modelo de timing padrão usado quando não definimos outra coisa é o normal (-T 3).

**Modelos de Timing:**

- **T 0 / -T paranoid**
- **T 1 / -T sneaky**
- **T 2 / -T polite**
- **T 3 / -T normal**
- **T 4 / -T aggressive**
- **T 5 / -T insane**

Esses templates contêm opções que também podemos configurar manualmente, e já vimos algumas delas. Os desenvolvedores determinaram os valores definidos para esses templates de acordo com seus melhores resultados, facilitando nossa adaptação das varreduras ao ambiente de rede correspondente. As opções exatas usadas com seus valores podem ser encontradas aqui: [Documentação de Templates de Timing do Nmap](https://nmap.org/book/performance-timing-templates.html)

**Varredura Padrão**

```bash
sudo nmap 10.129.2.0/24 -F -oN tnet.default
```

```
Nmap concluído: 256 endereços IP (10 hosts ativos) varridos em 32,44 segundos
```

**Varredura Insana**

```bash
sudo nmap 10.129.2.0/24 -F -oN tnet.T5 -T 5
```

```
Nmap concluído: 256 endereços IP (10 hosts ativos) varridos em 18,07 segundos
```

**Opções de Varredura**

- **10.129.2.0/24:** Varre a rede alvo especificada.
- **F:** Varre as top 100 portas.
- **oN tnet.T5:** Salva os resultados em formatos normais, iniciando pelo nome de arquivo especificado.
- **T 5:** Especifica o template de timing insano.

**Varredura Padrão - Portas Abertas Encontradas**

```bash
cat tnet.default | grep "/tcp" | wc -l
```

```
23
```

**Varredura Insana - Portas Abertas Encontradas**

```bash
cat tnet.T5 | grep "/tcp" | wc -l
```

```
23
```

Mais informações sobre desempenho de varredura podem ser encontradas em [Documentação de Desempenho do Nmap](https://nmap.org/book/man-performance.html).
