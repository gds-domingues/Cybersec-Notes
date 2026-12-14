---
tipo: artigo
notion_id: 359b843c69aa80a6a25fff01736ef2de
fonte_url: https://app.notion.com/p/359b843c69aa80a6a25fff01736ef2de
titulo_original: 'PHP2Shell por dentro: quando o tratamento de erro do PHP abre caminho para execução remota de código'
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-10-30T14:56:27.600Z'
tags:
- area/inteligencia-de-vulnerabilidades
- tipo/artigo
- origem/gds-defence
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/PHP2Shell por dentro quando o tratamento de erro d 359b843c69aa80a6a25fff01736ef2de.md
cobertura_conteudo: completa
responsavel: gds_area_13
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Conferir fonte, CVE, status de correção e precisão técnica das afirmações antes de usar como referência operacional.
---

# PHP2Shell por dentro  quando o tratamento de erro do PHP abre caminho para execução remota de código

Assuntos: CTI, Pesquisa, SOC, Segurança de Software, Vulnerabilidade
Publicação: Em andamento
Tipo de Estudo: Vulnerabilidade

# **PHP2Shell por dentro: quando o tratamento de erro do PHP abre caminho para execução remota de código**

**Um guia visual sobre a CVE-2026-109618 e a CVE-2026-109619: falta de memória, estruturas incompletas, referências antigas e o que realmente precisa ser corrigido.**

*Por Gabriel Domingues Silva • Revisão técnica e consulta às fontes: 30 de outubro de 2026.*

> **Nota editorial:** este artigo explica mecanismos de segurança de memória e medidas defensivas. Os exemplos em C e os diagramas são modelos conceituais, não trechos completos do exploit ou do patch.
> 

![[99 - Anexos/GDS Defence/attachments/3c0e1c20-ce11-4b95-aae5-e93859d5415a/01_capa_php2shell.png]]

*Figura 1 — PHP2Shell reúne problemas de consistência e de tempo de vida da memória. Em condições exploráveis, o impacto pode chegar à execução remota de código.*

Imagine um servidor que recebe uma requisição, tenta processá-la, percebe que consumiu memória demais e decide interromper o trabalho. Até aqui, seria razoável esperar apenas uma mensagem de erro ou uma resposta malsucedida.

Agora imagine que essa interrupção acontece durante a construção de uma estrutura interna. Uma parte do interpretador já conhece o endereço dessa estrutura, mas seus campos ainda não estão prontos. Ao encerrar a requisição, o próprio mecanismo de limpeza encontra o objeto incompleto e tenta utilizá-lo.

O recurso criado para proteger a disponibilidade acaba participando de uma falha de segurança de memória.

Essa é a ideia central da **CVE-2026-109618**. Existe, porém, uma segunda fronteira importante: o fim da requisição. Se um worker conserva referências à memória que já foi liberada, uma requisição posterior pode encontrar objetos que deixaram de existir. Esse é o mecanismo da **CVE-2026-109619**.

Ambas aparecem nas discussões sobre PHP2Shell. Entender a diferença ajuda a evitar duas conclusões erradas: que basta desativar uma funcionalidade de sessão para corrigir tudo, ou que qualquer erro de memória entrega automaticamente uma shell.

## **Duas vulnerabilidades relacionadas, sem uma ordem obrigatória**

| **Vulnerabilidade** | **Pergunta que revela o problema** | **Fronteira violada** |
| --- | --- | --- |
| **CVE-2026-109618** | O que acontece se a operação for interrompida antes de concluir a inicialização? | Consistência de uma operação interna. |
| **CVE-2026-109619** | O que acontece se uma referência continuar existindo depois da memória à qual pertence? | Tempo de vida e isolamento entre requisições. |

![[99 - Anexos/GDS Defence/attachments/13059080-6efb-4115-b113-7d49a21a1dc2/02_duas_vulnerabilidades.png]]

*Figura 2 — As falhas compartilham temas de tratamento de erro e gerenciamento de estado, mas não formam uma cadeia obrigatória.*

A segunda vulnerabilidade complementa a análise da primeira porque mostra o que pode dar errado depois que uma requisição termina. Isso não significa que seja necessário explorar a primeira CVE para explorar a segunda.

Uma interrupção pode produzir consequências diferentes: deixar uma operação inconsistente, impedir que uma referência seja removida ou ambos. A identificação da CVE depende do mecanismo concreto, não apenas da presença de um erro fatal.

Os nomes oficiais dos avisos são **“RCE via OOM corruption”** e **“RCE via stale global state”**. Ao longo do artigo, as referências [1] e [2] permitem conferir as condições e limitações documentadas.

## **Antes do PHP da aplicação existe outro PHP trabalhando**

Para entender por que uma validação no começo do script pode chegar tarde, precisamos ampliar o campo de visão.

A requisição não aparece pronta dentro do framework. Ela atravessa um frontend, chega à integração com o interpretador, passa pela preparação do contexto e pode ter seu corpo interpretado antes da execução do código da aplicação.

Depois do script, ainda existe trabalho: finalizar módulos, processar recursos e liberar memória. Em ambientes com workers persistentes, o mesmo processo pode atender outras requisições.

![[99 - Anexos/GDS Defence/attachments/c93ca392-f783-4077-acaa-69eac3ea0f27/03_vida_da_requisicao.png]]

*Figura 3 — O código da aplicação ocupa apenas uma parte do ciclo. Inicialização e encerramento também processam estruturas complexas.*

Uma analogia útil é a montagem de um palco. O espetáculo começa quando os atores entram, mas trabalhadores já movimentaram equipamentos antes disso. Depois que o público sai, a desmontagem continua. Um defeito na montagem ou desmontagem não precisa ocorrer durante a apresentação para causar dano.

No caso do PHP, autenticação em middleware, validação de formulários e tratamento de exceções pertencem ao momento da aplicação. Se o caminho vulnerável acontece antes dele, esses controles ainda não executaram.

## **Endereço, conteúdo e duração: três condições de validade**

No código PHP, uma variável parece uma abstração simples. Por baixo, o interpretador representa valores usando estruturas nativas, tipos, referências e endereços.

Um **ponteiro** informa onde procurar algo. Ele não garante, sozinho, que o objeto esteja pronto ou continue existindo.

Para que o acesso seja válido, três condições precisam concordar:

1. O endereço deve ser utilizável para a operação.
2. O conteúdo precisa representar o tipo e o estado esperados.
3. O objeto deve estar dentro do seu tempo de vida.

![[99 - Anexos/GDS Defence/attachments/68922e65-3095-4c8b-9602-c8e899ed5222/04_memoria_e_referencias.png]]

*Figura 4 — “Tenho um endereço” é uma afirmação mais fraca que “tenho um objeto válido”.*

Um endereço pode apontar para memória ainda mapeada e, mesmo assim, ser inadequado. Talvez a estrutura esteja pela metade. Talvez o objeto original tenha sido liberado e a região tenha sido reutilizada. Talvez o tipo registrado não corresponda aos campos presentes.

Essas distinções ajudam a separar a primeira CVE, ligada à consistência durante uma interrupção, da segunda, ligada ao tempo de vida de referências.

## **Parte I — Como o tratamento de OOM se torna perigoso**

### **O que significa ficar sem memória**

**OOM**, abreviação de *out of memory*, não significa necessariamente que toda a RAM física do servidor acabou.

Uma requisição pode atingir o limite de memória imposto pelo PHP. Também pode haver uma falha real de alocação em uma camada inferior. São condições distintas, embora ambas possam exigir tratamento de falta de memória.

O limite por requisição funciona como um orçamento. O processo tenta alocar recursos; ao alcançar determinada condição, o interpretador precisa decidir como interromper o trabalho.

A vulnerabilidade não é simplesmente “usar muita memória”. O problema está em como o PHP vulnerável sai do contexto quando essa condição ocorre.

### **`longjmp()`: sair de várias funções de uma vez**

Em C, `setjmp()` registra um contexto para o qual a execução pode retornar. `longjmp()` faz a transferência não local para esse contexto.

O retorno normal de uma função permite que sua chamadora continue nas instruções seguintes. Um salto não local pode abandonar várias funções intermediárias e suas instruções pendentes.

![[99 - Anexos/GDS Defence/attachments/f6efc9cc-b95f-4682-a311-b72a2102098c/05_retorno_vs_longjmp.png]]

*Figura 5 — O salto transfere o controle, mas não desfaz automaticamente alterações no heap.*

Considere este modelo didático:

```c
/* Exemplo conceitual; não é o código do PHP. */
if (setjmp(destino) == 0) {
    preparar_requisicao();
} else {
    tratar_interrupcao();
}
```

Uma função chamada por `preparar_requisicao()` pode executar:

```c
longjmp(destino, 1);
```

As instruções restantes nas chamadas abandonadas deixam de executar. Recursos e referências que já foram modificados não voltam automaticamente ao estado anterior.

Esse mecanismo também não equivale a uma exceção capturada por `catch (Throwable $erro)` no código PHP.

### **A sequência que cria a janela vulnerável**

Considere uma estrutura com tipo e conteúdo:

```c
/* Modelo didático: os nomes não são estruturas reais do PHP. */
struct Item {
    unsigned int tipo;
    void *conteudo;
};

void construir_item(struct Requisicao *req)
{
    struct Item *item = alocar(sizeof(*item));
    registrar_item(req, item);

    item->conteudo = construir_conteudo();
    item->tipo = TIPO_CONTEUDO;
}
```

O momento decisivo é `registrar_item()`: a estrutura se torna alcançável antes de sua inicialização terminar.

Isso é chamado aqui de **publicação**. Não significa publicação na internet nem entrega direta do endereço ao atacante. Significa que outro componente do interpretador passou a ter um caminho interno para encontrar o objeto.

![[99 - Anexos/GDS Defence/attachments/80dc5780-ce67-480d-96b5-07fd05aaabec/06_janela_inicializacao.png]]

*Figura 6 — Se a inicialização é interrompida após a publicação, outro componente pode encontrar a estrutura incompleta.*

Se uma alocação falhar durante `construir_conteudo()`, uma saída não local pode impedir a atribuição final do tipo ou de outros campos. A requisição continua conservando o ponteiro registrado.

A estrutura ficou presa entre dois estados: já é visível, mas ainda não satisfaz as condições necessárias para ser utilizada ou destruída.

Zerar a memória não é uma solução universal. O valor zero só ajuda quando representa um estado intermediário válido e reconhecido por todas as operações posteriores.

### **A falha pode vir de uma chamada aparentemente independente**

Agora acrescente uma rotina auxiliar:

```c
registrar_item(req, item);
registrar_diagnostico();
finalizar_item(item);
```

Se o diagnóstico alocar memória e provocar a interrupção, `finalizar_item()` também será abandonada.

![[99 - Anexos/GDS Defence/attachments/d920b1a0-dd6d-418a-8c3e-65609a579128/07_falha_indireta.png]]

*Figura 7 — O contrato de segurança precisa abranger chamadas indiretas, não apenas a alocação mais próxima do objeto.*

Esse detalhe muda a auditoria. Procurar apenas por um `malloc()` sem teste pode não revelar o problema. É necessário perguntar: “Quais chamadas podem abandonar o contexto enquanto este estado está temporariamente inconsistente?”

Em sistemas complexos, callbacks, rotinas de diagnóstico, conversões e extensões ampliam essa superfície. A segurança depende da composição das operações.

### **Por que multipart ajuda a alcançar OOM**

Uma requisição `multipart/form-data` pode representar campos e arquivos. Sua interpretação cria estruturas adicionais, e o custo interno não se resume ao tamanho recebido.

No texto original do aviso, há três estratégias relevantes: ausência de um comprimento declarado utilizável, cabeçalhos numerosos dentro das partes e controles de arquivo vazios que ainda produzem metadados. Nomes aninhados podem multiplicar o trabalho de construção.

![[99 - Anexos/GDS Defence/attachments/28ce48b1-2444-4ffb-87bd-93f8b07d0d6e/08_multipart_amplificacao.png]]

*Figura 8 — Ilustração sem escala: a representação interna pode custar mais memória que os bytes transportados.*

Pense em uma lista de nomes escrita em um arquivo de texto. Ela contém caracteres e separadores. Ao transformá-la em uma estrutura indexada, o programa pode acrescentar referências, capacidade reservada e metadados por entrada.

Essa analogia explica a amplificação sem exigir uma proporção fixa. Não existe um multiplicador universal aplicável a todas as versões, formatos e entradas.

### **Limites diferentes respondem a perguntas diferentes**

`post_max_size` trata o tamanho da entrada POST. `memory_limit` limita o orçamento de memória administrado pelo PHP. Limites de arquivos, campos e profundidade medem outras dimensões.

![[99 - Anexos/GDS Defence/attachments/b3915c33-ee04-42db-9fed-c4d7ae319129/09_limites_multidimensionais.png]]

*Figura 9 — Restringir uma dimensão não garante que todas as demais tenham sido controladas.*

Uma política robusta precisa considerar o corpo efetivamente processado, não apenas confiar no tamanho declarado pelo cliente. Também precisa distinguir os cabeçalhos HTTP externos dos cabeçalhos internos de cada parte multipart.

Um proxy que limita cabeçalhos HTTP não necessariamente interpreta o corpo multipart nem limita seus cabeçalhos internos. Cada controle deve ser verificado na camada em que atua.

### **O encerramento encontra o estado inválido**

O encerramento não é uma ação abstrata de “jogar tudo fora”. O interpretador pode precisar percorrer estruturas, interpretar tipos, atualizar referências e executar rotinas de liberação.

Se essas rotinas pressupõem que todos os elementos registrados estão prontos, um objeto incompleto pode violar a expectativa.

Nesse momento, bytes inválidos podem influenciar a interpretação de um endereço, tamanho ou tipo. A consequência concreta depende da estrutura atingida e do caminho executado.

### **De corrupção de memória a RCE existe uma cadeia**

O resultado mais simples de um acesso inválido é um crash. Para alcançar execução remota de código, a exploração precisa obter influência útil sobre o comportamento do processo.

![[99 - Anexos/GDS Defence/attachments/f0cc44b7-6177-4544-b8f6-2b009de3458e/10_oom_ate_impacto.png]]

*Figura 10 — Provocar OOM ou derrubar um worker não demonstra automaticamente execução de código.*

A posição e o conteúdo das alocações, a versão, as extensões e as proteções do ambiente podem mudar o resultado. Também não é obrigatório existir primeiro um vazamento de memória: isso depende da cadeia específica.

Uma exploração de memória nativa não precisa seguir a ideia de “enviar um arquivo PHP e fazer o servidor executá-lo”. O desvio pode ocorrer dentro do próprio processo que interpreta a requisição.

O impacto documentado é execução com os privilégios do worker web. Obter esse contexto não equivale automaticamente a obter `root`, administrador do sistema ou acesso ao host de um container.

### **Por que a integração com o servidor importa**

No caminho descrito no aviso original, Apache com `mod_php` executa encerramento mesmo se a inicialização falhar. Já o FPM encerra o filho quando o startup retorna falha.

![[99 - Anexos/GDS Defence/attachments/0bc9cd5b-d87b-4337-b2af-08b548571907/11_sapi_modphp_fpm.png]]

*Figura 11 — A diferença bloqueia uma sequência específica; não estabelece imunidade geral de um ambiente.*

**Nota sobre a evidência:** o aviso individual da CVE-2026-109618 afirma que não apresenta exploração completa em FPM, enquanto o texto da PHP Foundation faz uma afirmação mais ampla sobre confirmação por caminhos da aplicação. Essas formulações não são equivalentes. Para avaliar uma instalação, é necessário registrar a CVE, o caminho e as condições concretas; não concluir que FPM é imune. [1][4]

### **Como a correção muda a política de interrupção**

O aviso descreve duas respostas: **soft OOM**, adiado até um ponto seguro da máquina virtual, e **hard OOM**, que encerra o processo com `_exit()` ao atingir um segundo limiar.

![[99 - Anexos/GDS Defence/attachments/5cd8842c-ce5b-4690-900c-57216a822c33/12_soft_oom_hard_oom.png]]

*Figura 12 — O problema não é somente quanto de memória pode ser consumido, mas onde o interpretador pode interromper a execução.*

O objetivo é evitar que a rotina de encerramento receba estruturas abandonadas em um estado inseguro. O ponto seguro precisa corresponder a invariantes restauradas, e não simplesmente a qualquer instrução seguinte.

`_exit()` termina o processo sem executar a sequência normal de finalização do interpretador. O sistema operacional recupera recursos do processo, mas isso não significa que transações externas ou efeitos da aplicação sejam desfeitos.

A explicação do mantenedor mostra a remoção do bailout imediato do caminho de limite e a sinalização de um erro pendente. Isso exige coordenação com os locais que verificam esse estado. Não é uma recomendação para alterar manualmente uma chamada no seu servidor. [5]

## **Parte II — A vulnerabilidade que atravessa o fim da requisição**

### **O processo continua, mas a memória temporária não deveria continuar acessível**

A CVE-2026-109619 fica mais clara quando separamos o tempo de vida do worker do tempo de vida de cada requisição.

O worker pode sobreviver para atender muitos clientes. A memória temporária de uma requisição possui outra duração. Se um campo persistente armazena um endereço temporário, existe uma obrigação: remover ou substituir a referência antes que seu alvo deixe de existir.

![[99 - Anexos/GDS Defence/attachments/d927bdff-d024-42ba-ac95-28df799a1e15/13_worker_vs_requisicao.png]]

*Figura 13 — A duração de quem guarda o ponteiro pode ser maior que a duração do objeto apontado.*

“Global” aqui significa estado interno do processo ou do contexto de execução do worker. Não significa que a variável PHP `$GLOBALS` seja automaticamente a origem do problema. Em builds com organização por thread, o mecanismo de armazenamento também pode variar; a questão central continua sendo a duração da referência.

Uma analogia: uma recepção mantém uma ficha com o número de um quarto. Quando o hóspede sai, o quarto pode receber outra pessoa. A ficha antiga continua contendo um número existente, mas já não identifica o mesmo ocupante.

O mesmo vale para um endereço de memória: continuar contendo um número plausível não conserva o objeto original.

### **O que é um use-after-free**

Um **use-after-free**, ou uso após liberação, acontece quando o programa utiliza uma referência cujo objeto já foi liberado.

```c
/* Exemplo genérico: não é uma implementação do PHP. */
struct Estado *temporario = criar_estado();
worker->estado = temporario;

liberar_estado(temporario);

/* worker->estado ainda contém o endereço antigo. */
usar_estado(worker->estado);
```

O erro não exige que `liberar_estado()` apague fisicamente todos os bytes. A liberação encerra a validade do objeto; o alocador pode reutilizar aquela região.

![[99 - Anexos/GDS Defence/attachments/0f75b67c-510e-4d72-9f32-d3b978edbd10/14_use_after_free.png]]

*Figura 14 — Memória aparentemente intacta não torna válido o uso de um objeto depois do fim de sua duração.*

Se os bytes antigos permanecem por algum tempo, o programa pode parecer funcionar. Isso torna a falha intermitente. Se a região for reutilizada, os novos bytes podem ser interpretados conforme o tipo antigo.

Por isso, testes que “não deram erro” em poucas execuções não demonstram segurança. O layout e o comportamento do alocador podem esconder ou revelar o defeito.

### **Produtor e consumidor: os dois lados necessários**

O aviso da segunda CVE exige distinguir um **produtor**, que deixa estado de requisição alcançável, e um **consumidor**, que o utiliza depois da liberação e antes do reset adequado. [2]

![[99 - Anexos/GDS Defence/attachments/006dfd8d-f58a-4dc8-ba9c-f6acc9b9f59f/15_produtor_consumidor.png]]

*Figura 15 — Para analisar a cadeia, é necessário identificar quem deixa o estado e quem o utiliza posteriormente.*

Uma referência esquecida é um defeito, mas não demonstra sozinha uma exploração remota. É preciso mostrar um caminho que alcance esse campo, sob condições relevantes, enquanto ele está inválido.

Da mesma forma, uma função que consome estado não é necessariamente vulnerável. O risco aparece quando ela pode encontrar um objeto fora do seu tempo de vida.

Esse vocabulário evita uma descrição vaga como “o PHP ficou corrompido”. Ele permite formular perguntas verificáveis: quem escreveu o campo, quem deveria apagá-lo, quando o heap foi liberado e quem leu o campo depois?

### **Duas requisições, um worker**

O modelo temporal pode ser descrito assim:

1. A requisição A publica estado temporário em um campo persistente.
2. Sua sequência de limpeza não remove corretamente a referência.
3. A memória de A é liberada.
4. O worker permanece ativo.
5. A requisição B executa um consumidor antecipado.
6. O consumidor encontra a referência antiga.

![[99 - Anexos/GDS Defence/attachments/997c3eb5-f149-4622-8936-3265257fc7e6/16_duas_requisicoes_mesmo_worker.png]]

*Figura 16 — O problema pode depender da ordem sequencial dos eventos, sem concorrência entre as duas requisições.*

Isso não deve ser descrito automaticamente como uma condição de corrida. Existem vulnerabilidades de ordem e duração que não exigem execução simultânea.

Um pool com muitos workers acrescenta uma condição de encaminhamento: a sequência relevante precisa alcançar um worker que conserve aquele estado. Isso pode influenciar a exploração, mas não torna correto o código que mantém a referência.

Também é necessário separar o isolamento lógico da aplicação do estado nativo do interpretador. Cada requisição ter seu contexto PHP não prova que todos os campos internos e extensões respeitem essa separação.

### **Por que inicializar o campo na próxima requisição pode falhar**

Uma correção aparentemente simples seria apagar todos os campos no começo da próxima requisição.

O problema é a definição de “começo”. Há operações que podem executar antes da inicialização normal responsável pelo reset.

![[99 - Anexos/GDS Defence/attachments/56286e10-c578-4f56-ae32-2a8acf4a4467/17_reset_tardio.png]]

*Figura 17 — Um reset correto no lugar errado ainda pode chegar tarde demais.*

Compare duas sequências:

```c
/* Ordem perigosa: modelo conceitual. */
aplicar_configuracao_que_pode_consumir_estado();
reinicializar_estado_da_requisicao();
```

```c
/* Propriedade desejada: nenhum consumidor vê estado inválido. */
garantir_estado_seguro_para_entradas_antecipadas();
aplicar_configuracao();
inicializar_demais_componentes();
```

A segunda sequência expressa uma propriedade, não um patch completo. Em um interpretador real, antecipar uma limpeza pode afetar dependências e callbacks. A solução precisa considerar todas as entradas e saídas do ciclo.

### **O estado pode ser recriado depois de ter sido limpo**

Outro ponto sutil: uma rotina limpa o campo, mas uma etapa posterior do encerramento produz novo estado temporário. Se o heap é liberado depois, a referência volta a ficar inválida.

![[99 - Anexos/GDS Defence/attachments/b799fdef-d6de-4628-a3b2-94bbb9f5a2b6/18_limpeza_repopulada.png]]

*Figura 18 — A segurança depende também do que pode acontecer após o reset, inclusive diagnósticos e callbacks.*

Uma revisão superficial encontraria a instrução `campo = NULL` e concluiria que a limpeza existe. Uma revisão de ciclo de vida pergunta algo adicional: “Alguém pode preencher esse campo novamente antes de a requisição realmente terminar?”

Esse padrão é relevante em sistemas com eventos de finalização, plugins, extensões e rotinas que emitem diagnósticos. A existência de uma função de limpeza não prova que ela seja a última produtora possível de estado.

### **Quais caminhos foram documentados**

O aviso aponta consumidores antecipados ligados a diagnósticos de configuração INI e ao progresso de upload de sessão. Também descreve estado de backtrace de erros fatais no PHP 8.5. A alcançabilidade depende da configuração, do estado e das operações da aplicação. [2]

![[99 - Anexos/GDS Defence/attachments/5f04e980-1147-4523-83e2-f9945dc71c51/19_sessao_e_diagnosticos.png]]

*Figura 19 — Desativar uma funcionalidade remove um caminho específico; não demonstra que todos os demais foram eliminados.*

A documentação do progresso de upload explica que ele registra informações de acompanhamento durante o recebimento do arquivo. Portanto, existe trabalho de sessão associado ao processamento da entrada, distinto de uma chamada explícita a `session_start()` no script. [6]

É aqui que muitas explicações se confundem: “sessão” é um caminho importante, mas a classe de estado residual é mais ampla. Uma recomendação para aquele caminho não deve ser apresentada como correção universal.

Ocultar a mensagem de erro também é uma ação diferente de impedir a operação interna que a produz. Não mostrar um diagnóstico ao usuário não repara um ponteiro antigo.

### **Como a segunda vulnerabilidade complementa a primeira**

A primeira pergunta se a operação terminou de construir aquilo que outros componentes conseguem observar. A segunda pergunta se o objeto observado ainda existe.

![[99 - Anexos/GDS Defence/attachments/4dafa929-2671-4720-a906-0fc31999ecbf/20_cves_relacao.png]]

*Figura 20 — OOM pode participar de ambas as histórias, mas a correção precisa cobrir propriedades diferentes.*

Um tratamento de OOM mais seguro não substitui uma revisão de referências que atravessam requisições. E limpar referências antigas não resolve automaticamente todos os pontos onde uma operação pode ser interrompida com estado incompleto.

A arquitetura precisa garantir duas coisas: **não expor estados impossíveis de consumir com segurança e não conservar objetos além de sua duração válida**.

## **Parte III — Corrigir o código, reduzir a exposição e verificar o resultado**

### **A correção completa pertence ao runtime**

Os pacotes iniciais de correção publicados em 21 de outubro de 2026 foram:

| **Série** | **Versão inicial com correções para as duas CVEs** |
| --- | --- |
| PHP 8.2 | **8.2.35** |
| PHP 8.3 | **8.3.36** |
| PHP 8.4 | **8.4.27** |
| PHP 8.5 | **8.5.12** |

Isso não significa que essas versões sejam eternamente a melhor escolha. Instale a versão corrigida atual recomendada pelo fornecedor da sua plataforma. Pacotes de distribuição podem incluir correções retroportadas com numeração diferente. [3]

Atualizar o framework, o CMS ou uma biblioteca da aplicação não substitui atualizar o interpretador vulnerável.

### **Para quem mantém C ou extensões: construir antes de publicar**

Um padrão mais robusto prepara o objeto antes de torná-lo visível:

```c
/* Modelo didático: pressupõe retornos normais de erro. */
int construir_item(struct Requisicao *req)
{
    struct Item *item = criar_item_vazio_seguro();
    if (item == NULL) {
        return ERRO_MEMORIA;
    }

    if (preencher_item(item) != SUCESSO) {
        destruir_item(item);
        return ERRO_MEMORIA;
    }

    if (registrar_item(req, item) != SUCESSO) {
        destruir_item(item);
        return ERRO_MEMORIA;
    }

    return SUCESSO;
}
```

![[99 - Anexos/GDS Defence/attachments/4e1c8f6b-c727-41ca-82a4-cd16a4f73218/21_codigo_construir_publicar.png]]

*Figura 21 — A ordem das operações precisa impedir que um consumidor observe um estado intermediário inseguro.*

Esse modelo só funciona com o contrato declarado. Se uma chamada puder executar um salto não local, a limpeza explícita ainda poderá ser pulada. Se o registro publicar parcialmente e depois falhar, seu próprio contrato precisa prever o desfazimento.

A revisão deve verificar:

- Quais estados intermediários existem.
- Quem consegue observá-los.
- Quais chamadas podem abandonar a operação.
- Como a destruição trata objetos parcialmente construídos.
- Onde a propriedade da memória é transferida.

Adicionar um marcador `inicializado` pode ajudar, desde que o marcador seja válido antes da publicação e consultado em todos os caminhos relevantes.

### **Para referências persistentes: remover não é o mesmo que liberar**

No problema genérico de tempo de vida, a referência e o objeto são coisas distintas:

```c
/* Modelo didático de destacamento de referência. */
struct Estado *antigo = worker->estado;
worker->estado = NULL;
liberar_estado(antigo);
```

Remover o ponteiro do campo antes de destruir o objeto reduz o risco de um observador encontrar aquele campo apontando para o objeto em destruição.

Mas isso não resolve aliases, referências em outras listas, callbacks que repovoam o campo nem acessos concorrentes. O padrão demonstra uma intenção de propriedade; a implementação completa precisa provar que todas as referências relevantes foram tratadas.

A regra não é “coloque `NULL` em algum lugar”. É: **nenhum consumidor pode alcançar um objeto depois de seu tempo de vida**.

### **O que melhorar na aplicação PHP**

Aplicações podem reduzir consumo excessivo, expansão de entrada e caminhos que terminam em erros fatais. Essas medidas continuam úteis após a atualização.

Evite ler grandes entradas integralmente e depois criar várias representações delas:

```php
$conteudo = file_get_contents($caminho);
$linhas = explode("\n", $conteudo);
```

Dependendo do volume e do processamento, esse padrão pode manter o conteúdo original e estruturas adicionais ao mesmo tempo.

Quando o formato permitir, processe em trechos ou lotes. Quando os registros precisam ser inteiros, limite explicitamente seu tamanho; não presuma que cada chamada de leitura devolverá uma linha completa.

Também imponha limites funcionais: número de registros, profundidade, tamanho de texto, dimensões de imagem e volume descompactado. Uma entrada pequena pode solicitar uma transformação grande.

Não use OOM como critério de parada normal de uma importação. Um orçamento funcional deve ser atingido antes de o interpretador perder a capacidade de continuar.

### **Por que a validação no script chega tarde em alguns caminhos**

```php
if (count($_POST) > 100) {
    http_response_code(413);
    exit;
}
```

Isso pode impor uma regra da aplicação, mas `$_POST` já foi construído.

A documentação permite desativar a leitura automática com `enable_post_data_reading=Off`, deixando de preencher `$_POST` e `$_FILES`. Esse é um recurso de arquitetura: exige processamento alternativo correto e limitado, pode quebrar a aplicação e não corrige outros caminhos de OOM. [7]

Da mesma forma, `try/catch`, `finally` e uma função registrada com `register_shutdown_function()` não transformam o código PHP em um reparador da memória interna do interpretador.

### **Distribuir os controles pelas camadas certas**

![[99 - Anexos/GDS Defence/attachments/c5dea56c-bea2-41ce-a04e-20f93784680f/22_mitigacao_camadas.png]]

*Figura 22 — A atualização corrige o runtime; as demais camadas reduzem superfície, consumo e impacto.*

| **Camada** | **Medidas defensivas** | **Limitação** |
| --- | --- | --- |
| Frontend | Limitar corpo efetivamente processado; restringir formatos e métodos conforme a aplicação. | Não corrige a segurança da memória do PHP. |
| Processamento multipart | Limitar partes, campos, profundidade e cabeçalhos internos na camada que realmente os interpreta. | Controles diferentes cobrem custos diferentes. |
| Runtime | Aplicar a correção completa e reiniciar processos. | Exige verificar qual runtime atende o tráfego. |
| Aplicação | Processamento incremental, quotas funcionais e prevenção de expansão descontrolada. | Pode executar depois do parser vulnerável. |
| Sistema operacional | Contas de menor privilégio, isolamento e contenção de recursos. | Contém consequências; não elimina a vulnerabilidade. |

Se a aplicação não utiliza multipart, bloqueá-lo antes de chegar ao PHP remove essa superfície. Se utiliza, aplique regras compatíveis com seus fluxos reais. Não confunda um teste textual ingênuo de `Content-Type` com um parser ou normalizador robusto.

### **Mitigações temporárias precisam manter seu rótulo de temporárias**

O aviso original da CVE-2026-109618 recomenda, para quem não consegue atualizar, impor administrativamente `memory_limit=-1`. A lógica é retirar o limite previsível usado para provocar OOM controlado. Uma falha real de alocação ainda pode ocorrer.

A medida aumenta a importância de conter consumo por outros meios e **não é uma correção completa**. Colocar `ini_set()` no começo do script também não protege um caminho que já aconteceu na inicialização.

O aviso alerta contra `RLIMIT_AS` e `RLIMIT_DATA`: esses limites podem induzir falhas de alocação e alcançar o caminho problemático. Um limite de container ou cgroup tem comportamento e alcance diferentes e tampouco oferece garantia absoluta.

Para a segunda CVE, as medidas documentadas incluem desativar progresso de upload e, no PHP 8.5, backtraces de erros fatais, cobrindo caminhos específicos. [2] O emprego dessas medidas deve respeitar as diretivas disponíveis na versão e ser acompanhado de reinicialização dos workers.

Limitar reutilização de workers pode reduzir a continuidade entre requisições. O parâmetro `pm.max_requests` controla quantas requisições um filho FPM atende antes de ser reciclado; reduzi-lo tem custo operacional e não remove a CVE de operação incompleta. [8]

Nenhuma dessas medidas deve virar uma promessa de proteção universal.

### **Atualização de 23 de outubro: outro cenário de sessão**

Após as correções iniciais, o PHP publicou uma recomendação adicional para manter `session.upload_progress.enabled=0` até a próxima correção regular, referente a um cenário específico acompanhado como **CVE-2026-115560**.

O comunicado descreve uma combinação incomum: configuração inicial de serialização de sessão com `php_binary` ou `php_serialize`, mudança em runtime para `php` antes de `session_start()` e progresso de upload ainda habilitado. Essa observação é distinta das duas CVEs centrais. [3]

Por isso, “instalei a primeira correção” e “revisei todos os avisos posteriores relevantes” são verificações diferentes. Na data desta revisão, siga também a orientação atual do fornecedor para esse cenário, sem supor que toda aplicação altera o serializador em runtime.

### **Medidas que parecem uma solução, mas não são**

![[99 - Anexos/GDS Defence/attachments/99126726-ec12-4b71-adb4-6ed5e81b57d0/23_o_que_nao_resolve.png]]

*Figura 23 — Uma configuração que dificulta um caminho não comprova que o defeito do interpretador foi corrigido.*

**Aumentar o limite de memória** desloca o orçamento; não prova consistência das estruturas.

**Ocultar erros** muda a visibilidade do diagnóstico; não conserta referências.

**Desativar `system()` e `exec()`** não elimina uma falha de execução nativa dentro do processo.

**Usar FPM** muda um comportamento de falha de startup; não justifica ignorar outros caminhos.

**Depender apenas do WAF** limita a defesa a padrões e comportamentos que aquele controle reconhece.

**Remover o formulário de upload** não impede um cliente de construir uma requisição diretamente.

**Atualizar somente o framework** deixa o runtime vulnerável quando o pacote PHP continua antigo.

### **Verificar o processo que realmente atende o usuário**

![[99 - Anexos/GDS Defence/attachments/d5f422ed-d422-408c-9eaa-45cfcf30376f/24_verificacao_final.png]]

*Figura 24 — A remediação termina quando há evidência de que os processos em execução carregam o pacote corrigido.*

Um roteiro de validação deve identificar instalações, serviços, pools e containers. O comando `php -v` é útil para a linha de comando, mas não prova a versão do módulo Apache ou do serviço FPM utilizado pelo site.

Confira a origem do pacote e seu boletim. Reinicie os processos relevantes e confirme a versão no contexto web por um mecanismo administrativo restrito. Não publique uma página `phpinfo()` aberta para fazer essa conferência.

Revise a configuração efetiva: um pool, diretório ou ajuste da aplicação pode divergir do arquivo que você acabou de editar. Verifique também instâncias antigas e workers que não foram substituídos.

Para equipes que mantêm componentes nativos, testes com injeção de falha de alocação, sanitizadores e sequências de requisições no mesmo worker são mais úteis que apenas repetir entradas normais. Os testes devem verificar propriedades: nenhuma estrutura insegura alcançável, nenhuma referência de requisição sobrevivendo à sua memória e nenhuma saída que contorne a restauração necessária.

Erros de memória, respostas 500 e reinícios de worker são sinais para investigação, não provas isoladas de exploração. A ausência deles também não comprova ausência de comprometimento.

## **A lição de engenharia que fica**

Uma operação segura não é apenas aquela que funciona quando tudo dá certo. Ela precisa ter um comportamento definido quando uma chamada falha, quando a execução é interrompida e quando um objeto deixa de existir.

A primeira vulnerabilidade mostra o risco de permitir que outros componentes encontrem um objeto antes de ele estar pronto. A segunda mostra o risco de permitir que continuem encontrando esse objeto depois que ele terminou.

Entre essas duas fronteiras está uma regra fundamental: **uma referência só deve ser utilizável enquanto apontar para um estado coerente e vivo**.

No servidor, a ação principal é atualizar e verificar o runtime em execução. No código, a lição é tornar explícitos os estados intermediários, a propriedade dos recursos e os contratos de erro. Nas explicações técnicas, a responsabilidade é separar gatilho, mecanismo, impacto e evidência — sem prometer que uma configuração isolada resolve uma classe inteira de falhas.

## **Referências e limites da análise**

**[1] PHP — RCE via OOM corruption.** Aviso oficial da CVE-2026-109618. O texto original reproduzido e discutido neste artigo descreve o mecanismo, estratégias de OOM, diferenças de SAPI e mitigação.

[https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w)

**[2] PHP — RCE via stale global state.** Aviso oficial da CVE-2026-109619. Fonte das condições de produtor/consumidor, caminhos documentados e mitigações específicas.

[https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp)

**[3] PHP — Arquivo de comunicados de 2026.** Publicações de 21 e 23 de outubro; consultar atualizações e pacotes vigentes.

[https://www.php.net/archive/2026.php](https://www.php.net/archive/2026.php)

**[4] PHP Foundation — Today's PHP Security Release, and How We're Strengthening PHP Security.** Contexto técnico e de desenvolvimento da correção; contém uma formulação sobre FPM mais ampla que o aviso individual, diferença explicitada no artigo.

[https://thephp.foundation/blog/2026/10/21/todays-php-security-release-and-how-were-strengthening-php-security/](https://thephp.foundation/blog/2026/10/21/todays-php-security-release-and-how-were-strengthening-php-security/)

**[5] Alexandre Daubois — What the PHP2Shell rumors got wrong, from inside the PHP security team.** Explicação de um integrante da equipe de segurança sobre o bailout e a mudança de política de OOM.

[https://daubois.dev/blog/cve-2026-109618-php2shell-rumors/](https://daubois.dev/blog/cve-2026-109618-php2shell-rumors/)

**[6] PHP Manual — Session Upload Progress.** Funcionamento do acompanhamento de upload.

[https://www.php.net/manual/en/session.upload-progress.php](https://www.php.net/manual/en/session.upload-progress.php)

**[7] PHP Manual — Description of core php.ini directives.** Diretivas de memória e processamento automático de entrada.

[https://www.php.net/manual/en/ini.core.php](https://www.php.net/manual/en/ini.core.php)

**[8] PHP Manual — FPM configuration.** Ciclo de vida e reciclagem de processos FPM.

[https://www.php.net/manual/en/install.fpm.configuration.php](https://www.php.net/manual/en/install.fpm.configuration.php)

**Limites:** esta é uma análise documental e didática. Não foram executados exploits, benchmarks de confiabilidade ou testes de invasão. Os exemplos próprios ilustram princípios de segurança de memória; não identificam uma estrutura exata da exploração nem substituem o patch oficial. As figuras não contêm endereços, proporções de amplificação ou payloads reais.
