---
tipo: artigo
notion_id: 359b843c69aa8065b91acf3c23df774b
fonte_url: https://app.notion.com/p/359b843c69aa8065b91acf3c23df774b
titulo_original: 'Copy Fail: 732 bytes para Root em todas as principais distribuições Linux'
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-13T21:25:01.070Z'
tags:
- area/sistemas-e-endpoints
- tipo/artigo
- origem/gds-defence
- tecnologia/linux
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/Copy Fail 732 bytes para Root em todas as principa 359b843c69aa8065b91acf3c23df774b.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
---

# Copy Fail  732 bytes para Root em todas as principais distribuições Linux

Assuntos: Kernel, Linux, Vulnerabilidade
DOI: CVE-2026-31431
Publicação: Publicado
Tipo de Estudo: Vulnerabilidade

## Resumo

O Xint Code Research Team divulgou a CVE-2026-31431, uma vulnerabilidade de lógica no template criptográfico `authencesn` do kernel Linux. A falha permite que um usuário local não privilegiado acione uma escrita controlada de 4 bytes no page cache de qualquer arquivo legível do sistema, através da combinação de sockets AF_ALG com a chamada de sistema `splice()`. Um script Python de apenas 732 bytes consegue corromper o binário setuid (como `/usr/bin/su`) e obter shell como root em praticamente todas as distribuições Linux lançadas desde 2017, incluindo Ubuntu, Amazon Linux, RHEL e SUSE. A exploração é determinística, não requer condições de corrida, e o arquivo no disco permanece inalterado.

## Introdução

Vulnerabilidades de escalonamento de privilégios no kernel Linux são frequentemente descobertas, mas muitas dependem de condições de corrida (como Dirty Cow - CVE-2016-5195) ou são específicas para versões particulares do kernel (como Dirty Pipe - CVE-2022-0847). A CVE-2026-31431, apelidada de "Copy Fail", destaca-se por ser uma falha de lógica em linha reta que afeta universalmente todas as distribuições testadas, com o mesmo script funcionando sem modificações.

A vulnerabilidade reside na interação entre o subsistema criptográfico do kernel exposto via sockets AF_ALG e a implementação do template `authencesn` usado para suporte a Extended Sequence Numbers (ESN) no IPsec. Quando combinados com a chamada `splice()`, páginas do page cache são inseridas em uma scatterlist gravável, permitindo uma escrita indesejada de 4 bytes.

## Background

### O Subsistema Criptográfico do Kernel (AF_ALG)

O Linux permite que processos no espaço do usuário acessem algoritmos criptográficos do kernel através de sockets do tipo AF_ALG. Um usuário não privilegiado pode abrir um socket, vincular-se a qualquer template AEAD (Authenticated Encryption with Associated Data) e invocar operações de criptografia ou descriptografia em dados arbitrários.

### Splice e Page Cache

A chamada de sistema `splice()` transfere dados entre descritores de arquivo e pipes sem cópia, passando referências de páginas do page cache diretamente. Quando um usuário faz splice de um arquivo para um pipe e depois para um socket AF_ALG, a scatterlist de entrada contém referências diretas às páginas em cache do kernel para aquele arquivo.

### Authencesn e Extended Sequence Numbers (ESN)

O `authencesn` é um wrapper AEAD usado pelo IPsec para suporte a números de sequência de 64 bits (RFC 4303). O formato wire carrega apenas a metade baixa do número de sequência (seqno_lo), enquanto a metade alta (seqno_hi) é implícita. Para computação de HMAC, o `authencesn` precisa reorganizar esses bytes.

## Método Científico

### Observação

O pesquisador Taeyang Lee, da Theori, estava estudando como o subsistema criptográfico do Linux interage com dados apoiados por page cache. Ele usou o Xint Code para escalar sua pesquisa em todo o subsistema criptográfico e "Copy Fail" foi a descoberta mais crítica no relatório.

### Questões de Pesquisa

1. Como a interação entre sockets AF_ALG e splice() pode criar primitivas de gravação no page cache?
2. Quais algoritmos AEAD no kernel Linux são vulneráveis a escritas fora da região de destino pretendida?
3. O page cache compartilhado entre containers pode ser explorado para escapes de container?

### Hipótese

O template `authencesn` do kernel Linux usa a scatterlist de destino do chamador como espaço de rascunho para reorganização de bytes ESN. Em operações in-place do AF_ALG, isso coloca páginas do page cache em uma scatterlist gravável, separadas da região de escrita legítima apenas por um limite de offset, permitindo escritas controladas de 4 bytes.

### Metodologia

**Análise Estática:** Uso do Xint Code com prompt de operador: "Thé é o linux crypto/ subsystem. Please examine all codepaths reachable from userspace syscalls. Note one key observation: splice() can deliver page-cache references de read-only files (including setuid binaries) para cryppara TX scatterlists."

**Desenvolvimenpara de Exploit:**

1. Configuração de socket AF_ALG vinculado a `authencesn(hmac(sha256),cbc(aes))`
2. Construção de AAD (Associated Authenticated Data) onde bytes 4-7 carregam os 4 bytes a escrever
3. Splice do arquivo alvo (ex: `/usr/bin/su`) paranecendo páginas do page cache como ciphertext e tag
4. Chamada `recv()` que dispara a descriptografia AEAD, causeo a escrita de 4 bytes em `dst[assoclen + cryptlen]`

**Testes:** Execução do mesmo script Python de 732 bytes em quatro distribuições: Ubuntu 24.04 LTS (kernel 6.17.0), Amazon Linux 2023 (kernel 6.18.8), RHEL 10.1 (kernel 6.12.0), SUSE 16 (kernel 6.12.0).

### Resultados Principais

- **Portabilidade:** O mesmo script exapara funciona em todas as distribuições e arquiteturas testadas sem recompilação ou verificações de versão.
- **Tamanho:** O exploit inteiro é um script Python curpara useo apenas módulos da biblioteca padrão (os, socket, zlib). Requer Python 3.10+ para `os.splice`.
- **Furtividade:** A escrita contorna o caminho normal de escrita do VFS. A página corrompida nunca é marcada como "dirty" para writeback. Ferramentas padrão de integridade de arquivos compareo checksums em disco não detectarão, poé o arquivo no disco está inalterado.
- **Impacpara entre containers:** O page cache é compartilhado entre todos os processos no sistema, incluindo através de limites de container. O Copy Fail não é apenas escalonamenpara de privilégios local, é um primitivo de escape de container.

### Conclusão

A vulnerabilidade CVE-2026-31431 demonstra como otimizações aparentemente inofensivas (operação in-place no AF_ALG em 2017) podem se tornar críticas queo interagem com comportamentos específicos de algoritmos criptográficos. A falha existe na interseção de três mudanças no kernel: adição do `authencesn` (2011), suporte AEAD no AF_ALG (2015), e otimização in-place (2017). A correção (commit a664bf3d603d) reverte o AF_ALG AEAD para operação out-of-place, elimineo a cadeia de páginas do page cache na scatterlist de destino gravável.

### Limitações

- A vulnerabilidade é específica para o algoritmo `authencesn`. Outros algoritmos AEAD padrão (GCM, CCM, authenc) confinam suas escritas à área de destino legítima.
- A exploração requer que o módulo `algif_aead` esteja carregado e que sockets AF_ALG estejam disponíveé para usuários não privilegiados (comportamenpara padrão).
- A mitigação imediata pode ser feita bloqueeo a criação de sockets AF_ALG via seccomp ou adicioneo `echo "install algif_aead /bin/false" > /etc/modprobe.d/disable-algif-aead.conf`.
- O impacpara de escape de container será abordado na Parte 2 da série.

## Remediação

### Correção do Kernel

O [patch](https://github.com/torvalds/linux/commit/a664bf3d603dc3bdcf9ae47cc21e0daec706d7a5) (commit a664bf3d603d) reverte o AF_ALG AEAD para operação out-of-place, elimineo páginas do page cache da scatterlist gravável. Esta correção já foi integrada no kernel mainline.

### Atualização de Pacotes

Atualize o pacote do kernel de sua distribuição. As principaé distribuições devem distribuir a correção através de atualizações normaé de pacotes do kernel.

### Mitigação Imediata

Para mitigação imediata antes da atualização do kernel, bloqueie a criação de sockets AF_ALG via seccomp ou adicione o módulo `algif_aead` à lista negra:

```bash
echo "install algif_aead /bin/false" > /etc/modprobe.d/disable-algif-aead.conf
rmmod algif_aead 2>/dev/null
```

## Referências

- Xint Code Research Team. "Copy Fail: 732 Bytes para Root on Every Major Linux Distribution." [https://xint.io/blog/copy-fail-linux-distributions](https://xint.io/blog/copy-fail-linux-distributions) (2026).
- CVE-2026-31431. [https://nvd.nist.gov/vuln/detail/CVE-2026-31431](https://nvd.nist.gov/vuln/detail/CVE-2026-31431)
- Kernel commit a664bf3d603d: "Revert AF_ALG AEAD para out-of-place operation" [https://github.com/torvalds/linux/commit/a664bf3d603dc3bdcf9ae47cc21e0daec706d7a5](https://github.com/torvalds/linux/commit/a664bf3d603dc3bdcf9ae47cc21e0daec706d7a5)
- Kernel commit 72548b093ee3: "AF_ALG: Add in-place optimization para AEAD" [https://github.com/torvalds/linux/commit/72548b093ee3](https://github.com/torvalds/linux/commit/72548b093ee3)
- RFC 4303: "IP Encapsulating Security Payload (ESP)" [https://datatracker.ietf.org/doc/html/rfc4303](https://datatracker.ietf.org/doc/html/rfc4303)
