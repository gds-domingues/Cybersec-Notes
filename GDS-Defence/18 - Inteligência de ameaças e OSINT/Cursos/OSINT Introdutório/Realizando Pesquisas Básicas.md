---
tipo: curso
notion_id: 1c3b843c69aa81fba60fe69c1ae22ef9
fonte_url: https://app.notion.com/p/1c3b843c69aa81fba60fe69c1ae22ef9
titulo_original: Realizando Pesquisas Básicas
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OSINT Introdutório
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.970Z'
tags:
- area/inteligencia-de-ameacas-e-osint
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/fontes-abertas
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OSINT Introdutório/Tópicos/Realizando Pesquisas Básicas 1c3b843c69aa81fba60fe69c1ae22ef9.md
cobertura_conteudo: completa
responsavel: gds_area_18
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: OSINT Introdutório
modulo: Aulas e materiais
---
# Realizando Pesquisas Básicas

[[18 - Inteligência de ameaças e OSINT/Cursos/OSINT Introdutório/00 - Curso - OSINT Introdutório#Aulas e materiais|OSINT Introdutório]]

Capítulo: 4
Descrição: Ensina a utilizar filtros simples para localizar dispositivos específicos, interpretar os resultados das pesquisas e fornece exemplos práticos de consultas básicas.

**4. Realizando Pesquisas Básicas no ZoomEye**

**Utilização de Filtros Simples para Localizar Dispositivos Específicos**

O ZoomEye oferece uma interface de busca que permite localizar dispositivos conectados à internet utilizando filtros simples. Para realizar uma pesquisa básica:

1. **Acesse a Barra de Pesquisa**: Após efetuar login, localize a barra de pesquisa no topo da página inicial.
2. **Insira Termos de Busca**: Digite palavras-chave relacionadas ao dispositivo ou serviço que deseja encontrar. Por exemplo, para localizar câmeras IP, insira "webcam" ou "IP camera".
3. **Aplicação de Filtros**: Utilize filtros para refinar os resultados. Os filtros comuns incluem:
    - **País**: Para buscar dispositivos em uma região específica, adicione `country:"BR"` para filtrar resultados no Brasil.
    - **Porta**: Para encontrar dispositivos que utilizam uma porta específica, adicione `port:80` para filtrar por dispositivos na porta 80.
    - **Serviço**: Para buscar por um serviço específico, adicione `service:"HTTP"` para filtrar por dispositivos que utilizam o protocolo HTTP.

**Interpretação dos Resultados das Pesquisas**

Após executar a pesquisa, o ZoomEye exibirá uma lista de dispositivos que correspondem aos critérios definidos. Cada resultado geralmente inclui:

- **Endereço IP**: Identifica o dispositivo na rede.
- **Localização Geográfica**: Indica o país e, possivelmente, a cidade onde o dispositivo está localizado.
- **Serviços e Portas Abertas**: Lista os serviços em execução e as portas correspondentes.
- **Banners de Serviço**: Fornece informações detalhadas sobre os serviços, como versões de software e mensagens de boas-vindas.

Ao analisar os resultados, é importante considerar a relevância e a atualidade das informações, bem como verificar possíveis vulnerabilidades associadas aos serviços identificados.

**Exemplos Práticos de Consultas Básicas**

1. **Localizar Câmeras IP no Brasil**:
    - **Consulta**: `webcam country:"BR"`
    - **Descrição**: Esta consulta busca por câmeras IP localizadas no Brasil.
2. **Encontrar Servidores HTTP na Porta 8080**:
    - **Consulta**: `service:"HTTP" port:8080`
    - **Descrição**: Esta consulta localiza servidores que utilizam o protocolo HTTP na porta 8080.
3. **Identificar Dispositivos com FTP Aberto**:
    - **Consulta**: `service:"FTP" port:21`
    - **Descrição**: Esta consulta encontra dispositivos com o serviço FTP ativo na porta 21.

Essas consultas básicas permitem identificar dispositivos específicos na internet, auxiliando na análise de segurança e no mapeamento de ativos expostos.

## Perguntas e Respostas:

**Capítulo 4: Realizando Pesquisas Básicas**

1. **Qual é a função principal do ZoomEye?**
    - A) Editar documentos de texto
    - B) Pesquisar dispositivos conectados à internet
    - C) Reproduzir arquivos de áudio
    - D) Criar apresentações de slides
2. **Como você pode iniciar uma pesquisa básica no ZoomEye?**
    - A) Inserindo uma palavra-chave ou endereço IP na barra de pesquisa
    - B) Instalando um software adicional
    - C) Enviando um e-mail para o suporte técnico
    - D) Participando de um fórum online
3. **Qual filtro você utilizaria para localizar dispositivos em uma região específica?**
    - A) geolocation:
    - B) device:
    - C) service:
    - D) port:
4. **O que significa o filtro 'port:' no ZoomEye?**
    - A) Filtra dispositivos por número de porta específica
    - B) Filtra dispositivos por tipo de serviço
    - C) Filtra dispositivos por localização geográfica
    - D) Filtra dispositivos por sistema operacional
5. **Como o ZoomEye apresenta os resultados das pesquisas?**
    - A) Em formato de lista com detalhes técnicos de cada dispositivo
    - B) Em gráficos de barras
    - C) Em apresentações de slides
    - D) Em arquivos de áudio
6. **Qual informação NÃO é exibida nos resultados do ZoomEye?**
    - A) Endereço IP do dispositivo
    - B) Sistema operacional utilizado
    - C) Histórico de navegação do usuário
    - D) Serviços e portas abertas
7. **Para que serve o filtro 'service:' no ZoomEye?**
    - A) Para filtrar dispositivos por tipo de serviço em execução
    - B) Para filtrar dispositivos por localização geográfica
    - C) Para filtrar dispositivos por número de porta
    - D) Para filtrar dispositivos por fabricante
8. **Qual é a importância de interpretar corretamente os resultados das pesquisas no ZoomEye?**
    - A) Para identificar potenciais vulnerabilidades e riscos de segurança
    - B) Para aumentar a velocidade da internet
    - C) Para melhorar a qualidade de impressão
    - D) Para reduzir o consumo de energia
9. **Qual filtro você utilizaria para encontrar câmeras de segurança conectadas à internet?**
    - A) device:camera
    - B) port:80
    - C) service:ftp
    - D) geolocation:US
10. **O que você deve fazer após identificar um dispositivo vulnerável usando o ZoomEye?**
    - A) Notificar o proprietário ou administrador do dispositivo
    - B) Ignorar a informação
    - C) Compartilhar a vulnerabilidade publicamente sem consentimento
    - D) Explorar a vulnerabilidade para ganho pessoal

**Respostas:**

1. B) Pesquisar dispositivos conectados à internet
2. A) Inserindo uma palavra-chave ou endereço IP na barra de pesquisa
3. A) geolocation:
4. A) Filtra dispositivos por número de porta específica
5. A) Em formato de lista com detalhes técnicos de cada dispositivo
6. C) Histórico de navegação do usuário
7. A) Para filtrar dispositivos por tipo de serviço em execução
8. A) Para identificar potenciais vulnerabilidades e riscos de segurança
9. A) device:camera
10. A) Notificar o proprietário ou administrador do dispositivo
