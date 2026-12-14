---
tipo: curso
notion_id: 1c3b843c69aa815590fde07f1ef4b3f9
fonte_url: https://app.notion.com/p/1c3b843c69aa815590fde07f1ef4b3f9
titulo_original: Saving the Results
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Nmap Enumeration/NMAP Notes/Saving the Results 1c3b843c69aa815590fde07f1ef4b3f9.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Nmap Enumeration
---
# Saving the Results

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Nmap Enumeration|Bug Bounty Course]]

Tags: Enumeration
Página: 5

**Diferentes Formatos**

Enquanto executamos vários escaneamentos, devemos sempre salvar os resultados. Podemos usar esses dados posteriormente para examinar as diferenças entre os diferentes métodos de escaneamento que utilizamos. O Nmap pode salvar os resultados em 3 formatos diferentes:

- Saída normal (-oN) com a extensão de arquivo .nmap
- Saída no formato grep (-oG) com a extensão de arquivo .gnmap
- Saída XML (-oX) com a extensão de arquivo .xml

Também podemos especificar a opção (-oA) para salvar os resultados em todos os formatos. O comando poderia se parecer com isso:

```bash
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.28 -p- -oA target
```

Iniciando Nmap 7.80 ( [https://nmap.org](https://nmap.org/) ) em 2020-06-16 12:14 CEST
Relatório de escaneamento Nmap para 10.129.2.28
Host está ativo (latência de 0.0091s).
Não mostrado: 65525 portas fechadas
PORT STATE SERVICE
22/tcp open ssh
25/tcp open smtp
80/tcp open http
Endereço MAC: DE:AD:00:00:BE

(Intel Corporate)

Nmap concluído: 1 endereço IP (1 host ativo) escaneado em 10.22 segundos

**Opções de Escaneamento**

- **10.129.2.28**: Escaneia o alvo especificado.
- **p-**: Escaneia todas as portas.
- **oA target**: Salva os resultados em todos os formatos, começando o nome de cada arquivo com 'target'.

Se não for especificado um caminho completo, os resultados serão armazenados no diretório em que estamos atualmente. Em seguida, vamos examinar os diferentes formatos que o Nmap criou para nós.

**Saída Normal**

```bash
Gabriel D@htb[/htb]$ cat target.nmap

# Escaneamento Nmap 7.80 iniciado Ter Jun 16 12:14:53 2020 como: nmap -p- -oA target 10.129.2.28
Relatório de escaneamento Nmap para 10.129.2.28
Host está ativo (latência de 0.053s).
Não mostrado: 4 portas fechadas
PORT   STATE SERVICE
22/tcp open  ssh
25/tcp open  smtp
80/tcp open  http
Endereço MAC: DE:AD:00:00:BE:EF (Intel Corporate)

# Nmap concluído Ter Jun 16 12:15:03 2020 -- 1 endereço IP (1 host ativo) escaneado em 10.22 segundos
```

**Saída Grepable**

```bash
Gabriel D@htb[/htb]$ cat target.gnmap

# Escaneamento Nmap 7.80 iniciado Ter Jun 16 12:14:53 2020 como: nmap -p- -oA target 10.129.2.28
Host: 10.129.2.28 ()	Status: Up
Host: 10.129.2.28 ()	Ports: 22/open/tcp//ssh///, 25/open/tcp//smtp///, 80/open/tcp//http///	Ignored State: closed (4)
# Nmap concluído Ter Jun 16 12:14:53 2020 -- 1 endereço IP (1 host ativo) escaneado em 10.22 segundos
```

**Saída XML**

```bash
Gabriel D@htb[/htb]$ cat target.xml

<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE nmaprun>
<?xml-stylesheet href="file:///usr/local/bin/../share/nmap/nmap.xsl" type="text/xsl"?>
<!-- Escaneamento Nmap 7.80 iniciado Ter Jun 16 12:14:53 2020 como: nmap -p- -oA target 10.129.2.28 -->
<nmaprun scanner="nmap" args="nmap -p- -oA target 10.129.2.28" start="12145301719" startstr="Ter Jun 16 12:15:03 2020" version="7.80" xmloutputversion="1.04">
<scaninfo type="syn" protocol="tcp" numservices="65535" services="1-65535"/>
<verbose level="0"/>
<debugging level="0"/>
<host starttime="12145301719" endtime="12150323493"><status state="up" reason="arp-response" reason_ttl="0"/>
<address addr="10.129.2.28" addrtype="ipv4"/>
<address addr="DE:AD:00:00:BE:EF" addrtype="mac" vendor="Intel Corporate"/>
<hostnames>
</hostnames>
<ports><extraports state="closed" count="4">
<extrareasons reason="resets" count="4"/>
</extraports>
<port protocol="tcp" portid="22"><state state="open" reason="syn-ack" reason_ttl="64"/><service name="ssh" method="table" conf="3"/></port>
<port protocol="tcp" portid="25"><state state="open" reason="syn-ack" reason_ttl="64"/><service name="smtp" method="table" conf="3"/></port>
<port protocol="tcp" portid="80"><state state="open" reason="syn-ack" reason_ttl="64"/><service name="http" method="table" conf="3"/></port>
</ports>
<times srtt="52614" rttvar="75640" to="355174"/>
</host>
<runstats><finished time="12150323493" timestr="Ter Jun 16 12:14:53 2020" elapsed="10.22" summary="Nmap concluído Ter Jun 16 12:15:03 2020; 1 endereço IP (1 host ativo) escaneado em 10.22 segundos" exit="success"/><hosts up="1" down="0" total="1"/>
</runstats>
</nmaprun>

**Estilos de Folhas**

Com a saída XML, podemos facilmente criar relatórios HTML que são fáceis de ler, mesmo para pessoas não técnicas. Isso é muito útil posteriormente para a documentação, pois apresenta nossos resultados de maneira detalhada e clara. Para converter os resultados armazenados do formato XML para HTML, podemos usar a ferramenta xsltproc.

```bash
Gabriel D@htb[/htb]$ xsltproc target.xml -o target.html
```

Se abrirmos agora o arquivo HTML em nosso navegador, veremos uma apresentação clara e estruturada de nossos resultados.

**Relatório do Nmap**

![[99 - Anexos/GDS Defence/attachments/0a35c682-0712-4ea7-9ca6-a1e27ea6ad88/Untitled.png]]

Mais informações sobre os formatos de saída podem ser encontradas em: [https://nmap.org/book/output.html](https://nmap.org/book/output.html)
