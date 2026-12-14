# Enumeration

Tags: Introduction
Página: 1

A enumeração é a parte mais crítica de todas. A arte, a dificuldade e o objetivo não são obter acesso ao nosso computador-alvo. Em vez disso, é identificar todas as maneiras pelas quais poderíamos atacar um alvo que devemos encontrar.

Não se baseia apenas nas ferramentas que usamos. Elas só serão úteis se soubermos o que fazer com as informações que obtemos delas. As ferramentas são apenas ferramentas, e elas sozinhas nunca devem substituir nosso conhecimento e nossa atenção aos detalhes. Aqui, trata-se muito mais de interagir ativamente com os serviços individuais para ver que informações eles nos fornecem e que possibilidades nos oferecem.

É essencial entender como esses serviços funcionam e qual sintaxe eles usam para comunicação e interação eficazes com os diferentes serviços.

Esta fase visa melhorar nosso conhecimento e compreensão das tecnologias, protocolos e como eles funcionam, e aprender a lidar com novas informações e adaptar-se ao nosso conhecimento já adquirido. Enumeração é coletar o máximo de informações possível. Quanto mais informações tivermos, mais fácil será encontrar vetores de ataque.

Imagine a seguinte situação:

Nosso parceiro não está em casa e perdeu as chaves do carro. Ligamos para nosso parceiro e perguntamos onde estão as chaves. Se recebermos uma resposta como "na sala", será completamente confuso e poderá levar muito tempo para encontrá-las lá. No entanto, e se nosso parceiro nos disser algo como "na sala, na prateleira branca, ao lado da TV, na terceira gaveta"? Como resultado, será muito mais fácil encontrá-las.

Não é difícil obter acesso ao sistema-alvo quando sabemos como fazer isso. A maioria das maneiras pelas quais podemos obter acesso pode ser reduzida aos seguintes dois pontos:

Funções e/ou recursos que nos permitem interagir com o alvo e/ou fornecer informações adicionais.

Informações que nos fornecem informações ainda mais importantes para acessar nosso alvo.

Ao escanear e inspecionar, procuramos exatamente por essas duas possibilidades. A maior parte das informações que obtemos vem de configurações erradas ou negligência de segurança nos serviços respectivos. As configurações erradas são resultado de ignorância ou de uma mentalidade de segurança errada. Por exemplo, se o administrador confiar apenas no firewall, nos Objetos de Política de Grupo (GPOs) e nas atualizações contínuas, muitas vezes não será suficiente para proteger a rede.

A enumeração é a chave.

É isso que a maioria das pessoas diz e elas estão certas. No entanto, muitas vezes é mal compreendida. A maioria das pessoas entende que não tentaram todas as ferramentas para obter as informações de que precisam. Na maioria das vezes, no entanto, não são as ferramentas que não tentamos, mas sim o fato de não sabermos como interagir com o serviço e o que é relevante.

Essa é exatamente a razão pela qual muitas pessoas ficam presas e não avançam. Se essas pessoas tivessem investido algumas horas aprendendo mais sobre o serviço, como funciona e para que serve, economizariam algumas horas ou até dias para alcançar seu objetivo e obter acesso ao sistema.

A enumeração manual é um componente crítico. Muitas ferramentas de escaneamento simplificam e aceleram o processo. No entanto, nem sempre podem contornar as medidas de segurança dos serviços. A maneira mais fácil de ilustrar isso é usar o seguinte exemplo:

A maioria das ferramentas de escaneamento tem um tempo limite definido até receberem uma resposta do serviço. Se essa ferramenta não responder dentro de um tempo específico, esse serviço/porta será marcado como fechado, filtrado ou desconhecido. Nos dois últimos casos, ainda poderemos trabalhar com ele. No entanto, se uma porta for marcada como fechada e o Nmap não a mostrar para nós, estaremos em uma situação ruim. Este serviço/porta pode nos proporcionar a oportunidade de encontrar uma maneira de acessar o sistema. Portanto, esse resultado pode levar muito tempo desnecessário até encontrá-lo.