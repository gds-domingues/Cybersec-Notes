---
tipo: curso
notion_id: 1c3b843c69aa816380eed692b77e1f7f
fonte_url: https://app.notion.com/p/1c3b843c69aa816380eed692b77e1f7f
titulo_original: Introduction to wireless communication protocols
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Connect and Protect: Networks and Network Security III'
- Module II
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:44:46.645Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tema/redes-sem-fio
- tema/wireless
- estudo/aula
estado_importacao: parcial
cobertura_conteudo: a_revisar
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- A fonte está marcada como rascunho/importação incompleta; confirmar a versão de origem e a cobertura antes de fechar.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 03 - Redes · Módulo II
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Introduction to wireless communication protocols

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#03 - Redes · Módulo II|Google Cybersecurity Certificate]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]


Muitas pessoas hoje se referem à internet sem fio como Wi-Fi. Wi-Fi se refere a um conjunto de padrões que definem a comunicação para LANs sem fio. Wi-Fi é um termo de marketing encomendado pela Wireless Ethernet Compatibility Alliance (WECA), que desde então renomeou sua organização para Wi-Fi Alliance.

Os padrões e protocolos Wi-Fi são baseados na família 802.11 de padrões de comunicação da Internet determinados pelo Institute of Electrical and Electronics Engineers (IEEE). Portanto, como analista de segurança, você também pode ver Wi-Fi referido como IEEE 802.11.

As comunicações Wi-Fi são seguras por meio de protocolos de segurança para redes sem fio. Esses protocolos de segurança sem fio evoluíram ao longo dos anos, ajudando a identificar e resolver vulnerabilidades com tecnologias sem fio mais avançadas.

Nesta leitura, você aprenderá sobre a evolução dos protocolos de segurança sem fio, desde WEP até WPA, WPA2 e WPA3. Também aprenderá como o Wireless Application Protocol foi usado para comunicações de internet móvel.

### <b>Wired Equivalent Privacy (WEP)</b>

O WEP (Wired Equivalent Privacy) é um protocolo de segurança sem fio projetado para fornecer aos usuários o mesmo nível de privacidade em conexões de rede sem fio que têm em conexões de rede com fio. Desenvolvido em 1999, é o mais antigo dos padrões de segurança sem fio.

Embora o WEP seja amplamente desuso hoje em dia, os analistas de segurança ainda devem compreendê-lo, pois podem encontrá-lo em certos casos. Por exemplo, um roteador de rede pode ter usado o WEP como protocolo de segurança padrão e o administrador de rede nunca o alterou. Ou, dispositivos em uma rede podem ser muito antigos para suportar protocolos de segurança Wi-Fi mais recentes. No entanto, o WEP pode ser quebrado por atores maliciosos, sendo considerado um protocolo de segurança de alto risco.

### <b>Wi-Fi Protected Access (WPA)</b>

O Wi-Fi Protected Access (WPA) foi desenvolvido em 2003 para melhorar o WEP, abordar os problemas de segurança que ele apresentava e substituí-lo. O WPA sempre foi destinado a ser uma medida de transição para que a compatibilidade retroativa pudesse ser estabelecida com hardware mais antigo.

O WPA abordou as falhas do WEP usando um protocolo chamado Temporal Key Integrity Protocol (TKIP). O algoritmo de criptografia do WPA usa chaves secretas maiores do que as do WEP, tornando mais difícil adivinhar a chave por tentativa e erro.

O WPA também inclui uma verificação de integridade da mensagem que contém uma etiqueta de autenticação da mensagem com cada transmissão. Se um ator malicioso tentar alterar a transmissão de alguma forma ou reenviá-la em outro momento, a verificação de integridade da mensagem do WPA identificará o ataque e rejeitará a transmissão.

Apesar das melhorias de segurança do WPA, ainda possui vulnerabilidades. Atacantes podem usar um ataque de reinstalação de chave (ou ataque KRACK) para descriptografar transmissões usando WPA. Os atacantes podem se inserir no processo de handshake de autenticação do WPA e inserir uma nova chave de criptografia em vez da dinâmica atribuída pelo WPA. Se definirem a nova chave como todos os zeros, é como se a transmissão não estivesse criptografada.

Devido a essa vulnerabilidade significativa, o WPA foi substituído por uma versão atualizada do protocolo chamada WPA2.

### <b>WPA2 & WPA3</b>

### WPA2

A segunda versão do Wi-Fi Protected Access, conhecida como WPA2, foi lançada em 2004. O WPA2 melhora o WPA usando o Advanced Encryption Standard (AES). O WPA2 também melhora o uso do TKIP do WPA. O WPA2 usa o Protocolo de Cadeia de Bloco de Modo de Contador de Código de Autenticação de Mensagem (CCMP), que fornece encapsulamento e garante autenticação e integridade da mensagem. Devido à sua robustez, o WPA2 é considerado o padrão de segurança para todas as transmissões Wi-Fi hoje. O WPA2, assim como seu antecessor, é vulnerável a ataques KRACK. Isso levou ao desenvolvimento do WPA3 em 2018.

- <b>Modo Pessoal do WPA2</b>: Melhor adequado para redes domésticas. Fácil de implementar, a configuração inicial leva menos tempo para a versão pessoal do que para a versão empresarial. A frase secreta global para a versão pessoal do WPA2 precisa ser aplicada a cada computador individual e ponto de acesso em uma rede. Isso o torna ideal para redes domésticas, mas impraticável para organizações.
- <b>Modo Empresarial do WPA2</b>: Funciona melhor para aplicativos empresariais. Fornece a segurança necessária para redes sem fio em ambientes comerciais. A configuração inicial é mais complicada do que o modo pessoal do WPA2, mas o modo empresarial oferece controle individualizado e centralizado sobre o acesso Wi-Fi a uma rede empresarial. Isso significa que os administradores de rede podem conceder ou remover o acesso do usuário à rede a qualquer momento. Os usuários nunca têm acesso às chaves de criptografia, o que impede possíveis ataques para recuperar chaves de rede em computadores individuais.

### WPA3

O WPA3 é um protocolo Wi-Fi seguro e está crescendo em uso à medida que mais dispositivos compatíveis com o WPA3 são lançados. Aqui estão as principais diferenças entre WPA2 e WPA3:

- <b>Autenticação Fortalecida</b>: O WPA3 aborda a vulnerabilidade de autenticação ao ataque KRACK, presente no WPA2.
- <b>Simultaneous Authentication of Equals (SAE)</b>: O WPA3 usa o SAE, um acordo autenticado por senha e compartilhamento de chave. Isso impede que atacantes baixem dados de conexões de rede sem fio para seus sistemas para tentar decodificá-los.
- <b>Criptografia Aprimorada</b>: O WPA3 possui criptografia mais robusta, tornando as senhas mais seguras, com criptografia de 128 bits, e o modo WPA3-Enterprise oferece criptografia opcional de 192 bits.

### <b>Principais Conclusões</b>

Como analista de segurança, conhecer a história do desenvolvimento dos protocolos de segurança Wi-Fi ajuda a entender melhor o que considerar ao proteger redes sem fio. É importante compreender as vulnerabilidades de cada protocolo e o quão importante é que os dispositivos em sua rede usem as tecnologias de segurança mais recentes.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa816380eed692b77e1f7f)
