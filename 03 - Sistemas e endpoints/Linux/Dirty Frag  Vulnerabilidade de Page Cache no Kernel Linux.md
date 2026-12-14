---
tipo: artigo
notion_id: 359b843c69aa80f49dc5f1c1fadf0e0b
fonte_url: https://app.notion.com/p/359b843c69aa80f49dc5f1c1fadf0e0b
titulo_original: 'Dirty Frag: Vulnerabilidade de Page Cache no Kernel Linux '
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-13T21:25:15.728Z'
tags:
- area/sistemas-e-endpoints
- tipo/artigo
- origem/gds-defence
- tecnologia/linux
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/Dirty Frag Vulnerabilidade de Page Cache no Kernel 359b843c69aa80f49dc5f1c1fadf0e0b.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
---

# Dirty Frag  Vulnerabilidade de Page Cache no Kernel Linux

Assuntos: Kernel, Linux, Vulnerabilidade
DOI: CVE-2026-43284 / CVE-2026-43500
Publicação: Publicado
Tipo de Estudo: Vulnerabilidade

# Resumo

Dirty Frag é uma classe de vulnerabilidades de escalonamento de privilégios no kernel Linux descoberta por Hyunwoo Kim (@v4bel), composta por duas falhas críticas: CVE-2026-43284 (xfrm-ESP Page-Cache Write) e CVE-2026-43500 (RxRPC Page-Cache Write). Ambas exploram o mesmo padrão — a função `splice()` insere uma referência de página do page cache (acesso somente leitura) no slot `frag` do skb do remetente, e o código do kernel realiza criptografia in-place sobre esse frag, modificando permanentemente o page cache em RAM. O encadeamento das duas variantes permite que um único exploit funcione mesmo quando uma das variantes é bloqueada por políticas de segurança como AppArmor.

## Introdução

O kernel Linux tem um histórico significativo de vulnerabilidades de page cache: Dirty COW (CVE-2016-5195), Dirty Pipe (CVE-2022-0847) e, mais recentemente, Copy Fail (CVE-2026-31431). Dirty Frag eleva este padrão ao demonstrar que o problema não está isolado a um único subsistema — tanto o IPsec (xfrm-ESP) quanto o sistema de chamada remota RxRPC são vulneráveis ao mesmo padrão de ataque.

A descoberta é particularmente significativa porque o exploit pode ser encadeado: a variante ESP (poderosa, com 4 bytes arbitrariamente controlados) requer privilégios de namespace (`unshare`), enquanto a variante RxRPC (8 bytes via brute force de chave) não requer privilégios mas depende do módulo `rxrpc.ko`. Uma cobre a falha da outra.

## Background

### O Padrão de Ataque: splice + Criptografia In-Place

A vulnerabilidade segue um padrão consistente:

1. **splice()** insere uma página do page cache no frag do skb (`MSG_SPLICE_PAGES`)
2. O skb viaja para o receptor via loopback
3. O código do kernel no receptor realiza criptografia in-place (src = dst = frag)
4. A descriptografia modifica permanentemente o page cache em RAM
5. A autenticação falha *depois* da modificação — o dano já está feito

### Diferenças para Dirty Pipe e Copy Fail

- **Dirty Pipe** sobrescreve `struct pipe_buffer`
- **Copy Fail** explora o template `authencesn` via sockets AF_ALG (requer `algif_aead`)
- **Dirty Frag** sobrescreve o `frag` de `struct sk_buff` e **não depende** do `algif_aead`

Isto significa que sistemas com a mitigação de Copy Fail (blacklist do `algif_aead`) **ainda estão vulneráveis** ao Dirty Frag.

## Método Científico

### Observação

O pesquisador Hyunwoo Kim observou que, no caminho de envio zero-copy do kernel Linux, a função `splice()` pode plantar uma referência de página do page cache (arquivo somente leitura) no slot `frag` do skb do remetente. No lado receptor, o kernel realiza operações criptográficas in-place sobre esse frag, modificando permanentemente o page cache de arquivos como `/usr/bin/su` ou `/etc/passwd`.

### Questões de Pesquisa

1. Como a função `esp_input()` no subsistema IPsec do kernel pode contornar `skb_cow_data()` e realizar descriptografia in-place diretamente sobre páginas do page cache?
2. Como a função `rxkad_verify_packet_1()` no subsistema RxRPC pode realizar descriptografia in-place sobre páginas do page cache sem verificação de cópia?
3. O encadeamento das duas vulnerabilidades pode cobrir os pontos cegos de mitigação de cada variante individual?

### Hipótese

O branch `skip_cow` em `esp_input()` (ativado quando o skb não é clonado e não tem frag_list) permite que a descriptografia AEAD in-place ocorra diretamente sobre páginas do page cache inseridas via splice. Similarmente, `rxkad_verify_packet_1()` não verifica se o skb é nonlinear antes de realizar descriptografia in-place com `pcbc(fcrypt)`. O encadeamento das duas variantes permite que um único binário de exploit funcione em praticamente todas as distribuições Linux.

### Metodologia

**Análise Estática:** O pesquisador analisou manualmente o código fonte do kernel Linux nos seguintes arquivos: `net/ipv4/esp4.c` e `net/ipv6/esp6.c` (função `esp_input()`, branch `skip_cow`); `net/rxrpc/call_event.c` e `net/rxrpc/conn_event.c` (função `rxkad_verify_packet_1()`, caminho de descriptografia in-place); `net/ipv4/ip_output.c` e `net/ipv6/ip6_output.c` (caminho `__ip_append_data()` com splice).

**Desenvolvimento do Exploit — Variante ESP:**

1. Criação de novo user namespace e network namespace via `unshare(CLONE_NEWUSER | CLONE_NEWNET)` para obter `CAP_NET_ADMIN`
2. Registro de 48 SAs XFRM com SPIs separadas (0xDEADBE10 + i), cada uma carregando 4 bytes de shellcode no campo `XFRMA_REPLAY_ESN_VAL.seq_hi`
3. Para cada chunk: vmsplice do cabeçalho ESP forjado (SPI + seq_no_lo + IV) + splice de 16 bytes do `/usr/bin/su` no offset i*4 → splice para socket UDP com `UDP_ENCAP_ESPINUDP`
4. A rota de recebimento: `udp_rcv → xfrm4_udp_encap_rcv → xfrm_input → esp_input → skip_cow → crypto_authenc_esn_decrypt → STORE de 4 bytes em page[offset] = seq_hi`
5. 48 STOREs de 4 bytes = shellcode ELF de 192 bytes montado no page cache de `/usr/bin/su`

**Desenvolvimento do Exploit — Variante RxRPC:**

1. Abertura de `/etc/passwd` RO e identificação dos ciphertexts nos offsets 4, 6, 8 da linha 1
2. Brute force de chaves K_A, K_B, K_C em userspace usando porta do `crypto/fcrypt.c` (~18 M/s): K_A ≈ 5ms para padrão `"::"`; K_B ≈ 5ms para padrão `"0:"` com correção de ciphertext encadeado; K_C ≈ 1s para padrão `"0:GGGGGG:"`
3. Para cada posição: registro de chave RxRPC via `add_key("rxrpc", desc, ...)`, handshake com servidor falso via CHALLENGE forjado, cálculo de cksum com `pcbc(fcrypt)` via AF_ALG, splice de 8 bytes do `/etc/passwd` para socket UDP → recvmsg → `rxkad_verify_packet_1 → crypto_pcbc_decrypt → STORE de 8 bytes em page[offset]`

**Testes:** Exploit funcional testado em múltiplas distribuições Linux, com encadeamento automático: tenta variante ESP primeiro (requer unshare); se falha (AppArmor bloqueando ou SA não registra), cai para variante RxRPC.

### Resultados Principais

- **CVE-2026-43284 (xfrm-ESP):** O branch `skip_cow` em `esp_input()` permite que a descriptografia AEAD in-place ocorra diretamente sobre páginas do page cache. O atacante controla tanto a localização (offset no arquivo) quanto o valor (4 bytes via `XFRMA_REPLAY_ESN_VAL.seq_hi`) da escrita. A autenticação AEAD falha após o STORE, mas o page cache já foi modificado permanentemente.
- **CVE-2026-43500 (RxRPC):** `rxkad_verify_packet_1()` realiza descriptografia `pcbc(fcrypt)` in-place sem verificar se o skb é nonlinear. Como `fcrypt` usa chave de 56 bits fornecida pelo atacante via `add_key("rxrpc", ...)` (sem privilégios), o atacante pode fazer brute force da chave em userspace até que `fcrypt_decrypt(C, K)` produza os 8 bytes desejados. Para `/etc/passwd`, 12 bytes precisam ser modificados em 3 STOREs, com brute force de ~1 segundo.
- **Encadeamento:** O exploit tenta ESP primeiro. Se `unshare(CLONE_NEWUSER)` retorna `EPERM` (AppArmor Ubuntu), ou `esp4.ko` não está carregado, ou o registro do SA falha, cai automaticamente para RxRPC.

### Conclusão

Dirty Frag demonstra que otimizações de desempenho (operações criptográficas in-place) combinadas com compartilhamento de memória (splice + page cache) criam uma superfície de ataque crítica no kernel Linux. A variante ESP foi corrigida no mainline (commit `f4c50a4034e6`, 2026-05-08). A variante RxRPC ainda aguarda integração do patch. A lição fundamental: verificações de `skb_cloned()` são insuficientes — skbs nonlineares com frags externos também precisam de proteção.

### Limitações

- A variante ESP requer `CAP_NET_ADMIN` (obtido via `unshare(CLONE_NEWUSER)`). Em sistemas com AppArmor bloqueando namespaces (Ubuntu), esta variante não funciona.
- A variante RxRPC exige o módulo `rxrpc.ko` carregado. RHEL 10.1 não inclui este módulo por padrão.
- O brute force para 8 bytes totalmente restritos tem custo `~2^56`, impraticável. A exploração só é viável com restrições parciais.
- O patch para RxRPC ainda não foi integrado ao mainline. Sistemas com `rxrpc.ko` permanecem vulneráveis.

## Análise Técnica Detalhada

### A Raiz Comum: skip_cow Inadequado

Tanto `esp_input()` quanto `rxkad_verify_packet_1()` compartilham a mesma falha fundamental: assumem que operações in-place são seguras porque o skb não é clonado (`!skb_cloned(skb)`). No entanto, esta verificação não leva em conta que um skb nonlinear pode conter frags apontando para páginas externas (page cache inserido via splice).

No caso do ESP, o código em `esp4.c` tem um branch explícito:

```c
if (!skb_cloned(skb)) {
    if (!skb_is_nonlinear(skb)) {
        nfrags = 1;
        goto skip_cow;
    } else if (!skb_has_frag_list(skb)) {
        nfrags = skb_shinfo(skb)->nr_frags;
        nfrags++;
        goto skip_cow;  // <-- BUG: skb nonlinear com frag de page cache
    }
}
```

O patch mesclado adiciona a flag `SKBFL_SHARED_FRAG` para detectar frags externos e força `skb_cow_data()` nestes casos.

No caso do RxRPC, o patch proposto adiciona `|| skb->data_len` à condição `skb_cloned(skb)`, forçando a cópia de qualquer skb nonlinear antes da descriptografia in-place.

### A Primitiva de Escrita ESP: 4 Bytes Arbitrários

A beleza da variante ESP está no controle total que o atacante tem sobre os 4 bytes escritos. O campo `XFRMA_REPLAY_ESN_VAL.seq_hi` de um SA XFRM é especificado livremente pelo atacante durante o registro. Durante a descriptografia, `crypto_authenc_esn_decrypt()` move os 4 bytes de `seq_hi` para o final do buffer SGL como parte da reorganização de bytes ESN:

```c
scatterwalk_map_and_copy(tmp + 1, dst, assoclen + cryptlen, 4, 1);
```

Isto escreve `seq_hi` no offset `assoclen + cryptlen` do buffer de destino. Ao ajustar o tamanho do payload, o atacante faz com que este offset coincida com a página do page cache inserida via splice.

O exploit escreve um shellcode ELF de 192 bytes (48 chunks × 4 bytes) no início do page cache de `/usr/bin/su`. O shellcode executa `setgid(0); setuid(0); execve("/bin/sh", ...)`, e como o binário original tem setuid-root, o novo processo roda como root.

### A Primitiva de Escrita RxRPC: 8 Bytes via Brute Force

A variante RxRPC é mais limitada mas não requer privilégios. A chave `K` de 56 bits (`fcrypt`) é fornecida pelo atacante via `add_key("rxrpc", desc, ...)`, uma chamada de sistema disponível a usuários não privilegiados.

O valor escrito é `fcrypt_decrypt(C, K)`, onde `C` é o ciphertext existente no offset alvo. O atacante precisa encontrar `K` tal que `fcrypt_decrypt(C, K)` produza o plaintext desejado. O exploit implementa uma porta userspace de `crypto/fcrypt.c`, testando ~18 milhões de chaves por segundo.

Para modificar `/etc/passwd`, o exploit usa três STOREs para transformar a linha 1 de `"root:x:0:0:root:/root:/bin/bash"` para `"root::0:0:GGGGGG:/root:/bin/bash"`, esvaziando o campo de senha. Com `pam_unix.so nullok` configurado, PAM aceita senha vazia e `su` concede acesso root sem prompt.

A técnica de brute force é acelerada pelo uso de correção de ciphertext encadeado: como cada STORE modifica o page cache, os STOREs subsequentes veem ciphertexts diferentes. Esta correção é aplicada em tempo de brute force para garantir que o resultado final seja o esperado.

## Implicações de Segurança

### Por que Dirty Frag é mais perigoso que Copy Fail

A mitigação recomendada para Copy Fail (CVE-2026-31431) é desabilitar o módulo `algif_aead`. Dirty Frag **não depende deste módulo**, tornando esta mitigação ineficaz. A variante ESP usa o caminho xfrm (IPsec), que é funcionalidade nativa do kernel, e a variante RxRPC usa `add_key` + sockets AF_RXRPC, também disponíveis por padrão em várias distribuições.

### O Desafio do Encadeamento

O encadeamento das duas vulnerabilidades torna a mitigação particularmente desafiadora:

- Bloquear `unshare(CLONE_NEWUSER)` (AppArmor) não protege contra RxRPC
- Desabilitar `rxrpc.ko` não protege contra ESP
- A única proteção completa é a atualização do kernel

### A Correção: Shared-Frag Approach

O patch final para ESP, baseado na abordagem de Kuan-Ting Chen, é elegante: ao invés de modificar o caminho críptico do ESP, ele marca frags inseridos via splice com a flag `SKBFL_SHARED_FRAG` no nível de append de socket (IPv4/IPv6), e verifica esta flag nos pontos de decisão de copy-on-write. Isto cria uma barreira genérica: qualquer frag que veio de splice é tratado como compartilhado e protegido contra modificação in-place.

## Conclusão Geral

Dirty Frag é uma demonstração poderosa de como duas vulnerabilidades aparentemente independentes, quando encadeadas, podem criar um vetor de atque mais robusto que qualquer uma individualmente. A comunidade de segurança do kernel respondeu rapidamente — o patch para ESP foi mesclado em apenas 8 dias — mas a variante RxRPC ainda não tem correção no mainline.

Para administradores de sistemas, a recomendação é clara: atualizem seus kernels para versões que incluam o commit `f4c50a4034e6`. Para aqueles que não podem atualizar imediatamente, considere bloquear `unshare(CLONE_NEWUSER)` via AppArmor e desabilitar `rxrpc.ko` como medidas defensivas temporárias.

## Referências

1. Hyunwoo Kim (@v4bel). "Dirty Frag: Linux Kernel Vulnerability." GitHub. [https://github.com/v4bel/dirty-frag](https://github.com/v4bel/dirty-frag) (2026).
2. Commit f4c50a4034e6. [https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f4c50a4034e62ab75f1d5cdd191dd5f9c77fdff4](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f4c50a4034e62ab75f1d5cdd191dd5f9c77fdff4) (2026).
3. CVE-2026-43284. [https://nvd.nist.gov/vuln/detail/CVE-2026-43284](https://nvd.nist.gov/vuln/detail/CVE-2026-43284)
4. CVE-2026-43500. [https://nvd.nist.gov/vuln/detail/CVE-2026-43500](https://nvd.nist.gov/vuln/detail/CVE-2026-43500)
5. Copy Fail: CVE-2026-31431. Xint Code Research Team. [https://xint.io/blog/copy-fail-linux-distributions](https://xint.io/blog/copy-fail-linux-distributions) (2026).
