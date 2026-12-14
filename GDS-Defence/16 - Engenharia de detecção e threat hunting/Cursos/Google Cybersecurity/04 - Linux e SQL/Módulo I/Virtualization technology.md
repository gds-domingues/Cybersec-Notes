---
tipo: curso
notion_id: 1c3b843c69aa81978303e2cfa337abbf
fonte_url: https://app.notion.com/p/1c3b843c69aa81978303e2cfa337abbf
titulo_original: Virtualization technology
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Tools of the Trade: Linux and SQL IV'
- Module I
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.922Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/sistemas-operacionais
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Tools of the Trade Linux and SQL IV/Module I/Virtualization technology 1c3b843c69aa81978303e2cfa337abbf.md
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 09 - Nuvem e plataformas
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 04 - Linux e SQL · Módulo I
areas_relacionadas:
- area/nuvem-e-plataformas
---
# Virtualization technology

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo I|Google Cybersecurity Certificate]]  ·  [[09 - Nuvem e plataformas/Mapa - Nuvem e plataformas|Nuvem e plataformas]]

Você explorou bastante sobre sistemas operacionais. Um aspecto adicional a considerar é que sistemas operacionais podem ser executados em máquinas virtuais. Nesta leitura, você aprenderá sobre máquinas virtuais e o conceito geral de virtualização. Você explorará como as máquinas virtuais funcionam e os benefícios de usá-las.

O que é uma máquina virtual?
Uma máquina virtual (VM) é uma versão virtual de um computador físico. Máquinas virtuais são um exemplo de virtualização. Virtualização é o processo de usar software para criar representações virtuais de vários dispositivos físicos. O termo "virtual" refere-se a máquinas que não existem fisicamente, mas operam como se existissem porque seu software simula hardware físico. Sistemas virtuais não usam hardware físico dedicado. Em vez disso, usam versões definidas por software do hardware físico. Isso significa que uma única máquina virtual possui uma CPU virtual, armazenamento virtual e outros componentes virtuais. Sistemas virtuais são apenas código.

Um computador cinza escuro com setas para computadores cinza claro que têm "VM" na tela e são cercados por linhas pontilhadas.
Você pode executar várias máquinas virtuais usando o hardware físico de um único computador. Isso envolve dividir os recursos do computador hospedeiro para serem compartilhados entre todos os componentes físicos e virtuais. Por exemplo, a Random Access Memory (RAM) é um componente de hardware usado para memória de curto prazo. Se um computador tiver 16GB de RAM, pode hospedar três máquinas virtuais para que o computador físico e as máquinas virtuais tenham cada uma 4GB de RAM. Além disso, cada uma dessas máquinas virtuais teria seu próprio sistema operacional e funcionaria de maneira semelhante a um computador típico.

Benefícios de máquinas virtuais
Profissionais de segurança comumente usam virtualização e máquinas virtuais. A virtualização pode aumentar a segurança para muitas tarefas e também pode aumentar a eficiência.

Segurança
Um benefício é que a virtualização pode fornecer um ambiente isolado, ou uma "sandbox", no computador físico hospedeiro. Quando um computador tem várias máquinas virtuais, essas máquinas virtuais são "convidadas" do computador. Especificamente, elas são isoladas do computador hospedeiro e de outras máquinas virtuais convidadas. Isso fornece uma camada de segurança, pois as máquinas virtuais podem ser mantidas separadas dos outros sistemas. Por exemplo, se uma máquina virtual individual for infectada por malware, ela pode ser tratada com mais segurança porque está isolada das outras máquinas. Um profissional de segurança também poderia intencionalmente colocar malware em uma máquina virtual para examiná-lo em um ambiente mais seguro.

Nota: Embora o uso de máquinas virtuais seja útil ao investigar máquinas potencialmente infectadas ou executar malware em um ambiente restrito, ainda existem alguns riscos. Por exemplo, um programa malicioso pode escapar da virtualização e acessar o computador hospedeiro. Por isso, nunca se deve confiar completamente em sistemas virtualizados.

Eficiência
Usar máquinas virtuais também pode ser uma maneira eficiente e conveniente de realizar tarefas de segurança. Você pode abrir várias máquinas virtuais de uma vez e alternar facilmente entre elas. Isso permite otimizar tarefas de segurança, como testar e explorar várias aplicações.

Você pode comparar a eficiência de uma máquina virtual a um ônibus da cidade. Um único ônibus da cidade tem muito espaço e é uma maneira eficiente de transportar muitas pessoas simultaneamente. Se ônibus da cidade não existissem, então cada pessoa no ônibus teria que dirigir seu próprio carro. Isso usaria mais gasolina, carros e outros recursos do que andar de ônibus da cidade.

Assim como muitas pessoas podem andar em um único ônibus, muitas máquinas virtuais podem ser hospedadas no mesmo computador físico. Dessa forma, máquinas físicas separadas não são necessárias para realizar determinadas tarefas.

Gerenciando máquinas virtuais
Máquinas virtuais podem ser gerenciadas com um software chamado hipervisor. Hipervisores ajudam os usuários a gerenciar várias máquinas virtuais e conectar o hardware virtual e físico. Hipervisores também ajudam na alocação de recursos compartilhados do computador físico hospedeiro para uma ou mais máquinas virtuais.

Um hipervisor útil para você se familiarizar é o Kernel-based Virtual Machine (KVM). O KVM é um hipervisor de código aberto suportado pela maioria das principais distribuições do Linux. Ele está integrado ao kernel do Linux, o que significa que pode ser usado para criar máquinas virtuais em qualquer máquina que execute um sistema operacional Linux, sem a necessidade de software adicional.

Outras formas de virtualização
Além das máquinas virtuais, existem outras formas de virtualização. Algumas dessas tecnologias de virtualização não usam sistemas operacionais. Por exemplo, vários servidores virtuais podem ser criados a partir de um único servidor físico. Redes virtuais também podem ser criadas para usar de maneira mais eficiente o hardware de uma rede física.

Principais conclusões
Máquinas virtuais são versões virtuais de computadores físicos e são um exemplo de virtualização. A virtualização é uma tecnologia fundamental na indústria de segurança, e é importante para os analistas de segurança entenderem os conceitos básicos. Existem muitos benefícios em usar máquinas virtuais, como o isolamento de malware e outros riscos de segurança. No entanto, é importante lembrar que ainda há um risco de software malicioso escapar de seus ambientes virtualizados.
