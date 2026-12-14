---
tipo: curso
notion_id: 1c3b843c69aa81ac8d14d449235b3f62
fonte_url: https://app.notion.com/p/1c3b843c69aa81ac8d14d449235b3f62
titulo_original: Pesquisas Avançadas e Uso de Filtros
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OSINT Introdutório
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.969Z'
tags:
- area/inteligencia-de-ameacas-e-osint
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/fontes-abertas
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OSINT Introdutório/Tópicos/Pesquisas Avançadas e Uso de Filtros 1c3b843c69aa81ac8d14d449235b3f62.md
cobertura_conteudo: completa
responsavel: gds_area_18
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica e cotejar a unidade com a fonte original, atualizando versões de ferramentas, frameworks ou normas quando aplicável.
papel_estudo: aula
curso: OSINT Introdutório
modulo: Aulas e materiais
---
# Pesquisas Avançadas e Uso de Filtros

[[18 - Inteligência de ameaças e OSINT/Cursos/OSINT Introdutório/00 - Curso - OSINT Introdutório#Aulas e materiais|OSINT Introdutório]]

Capítulo: 5
Descrição: Explora a aplicação de operadores booleanos para refinar buscas, uso de filtros por geolocalização, portas, serviços e vulnerabilidades, com exemplos de consultas avançadas.

# **5. Pesquisas Avançadas e Uso de Filtros no ZoomEye**

**Aplicação de Operadores Booleanos para Refinar Buscas**

No ZoomEye, os operadores booleanos são ferramentas essenciais para refinar e direcionar suas pesquisas, permitindo combinações específicas de critérios. Os principais operadores incluem:

- **AND**: Restringe a busca para resultados que contenham todos os termos especificados.
    - *Exemplo*: `"webcam" AND "country:BR"` retorna câmeras IP localizadas no Brasil.
- **OR**: Expande a busca para incluir resultados que contenham pelo menos um dos termos especificados.
    - *Exemplo*: `"port:80" OR "port:8080"` retorna dispositivos operando nas portas 80 ou 8080.
- **NOT**: Exclui resultados que contenham o termo especificado.
    - *Exemplo*: `"service:HTTP" NOT "country:CN"` retorna servidores HTTP excluindo os localizados na China.

A utilização desses operadores permite construir consultas complexas e precisas, otimizando a eficiência na identificação de dispositivos ou serviços específicos.

[Trybe Blog](https://blog.betrybe.com/tecnologia/operadores-boleanos/?utm_source=chatgpt.com)

**Uso de Filtros por Geolocalização, Portas, Serviços e Vulnerabilidades**

O ZoomEye oferece diversos filtros que auxiliam na segmentação dos resultados de acordo com critérios específicos:

- **Geolocalização**: Utilize o filtro `country` para especificar o país de interesse.
    - *Exemplo*: `"country:US"` filtra dispositivos localizados nos Estados Unidos.
- **Portas**: O filtro `port` permite buscar dispositivos que operam em portas específicas.
    - *Exemplo*: `"port:22"` retorna dispositivos com a porta 22 (SSH) aberta.
- **Serviços**: O filtro `service` ajuda a identificar dispositivos que executam serviços específicos.
    - *Exemplo*: `"service:FTP"` localiza dispositivos com o serviço FTP ativo.
- **Vulnerabilidades**: Embora o ZoomEye não forneça diretamente um filtro específico para vulnerabilidades, é possível combinar filtros de serviços e versões para identificar potenciais vulnerabilidades.
    - *Exemplo*: `"service:HTTP" AND "version:Apache/2.2.15"` pode ajudar a encontrar servidores HTTP executando uma versão específica do Apache que possa ter vulnerabilidades conhecidas.

**Exemplos de Consultas Avançadas para Identificar Alvos Específicos**

1. **Localizar Servidores MySQL na Alemanha com Porta 3306 Aberta**:
    - **Consulta**: `"service:MySQL" AND "port:3306" AND "country:DE"`
    - **Descrição**: Esta consulta identifica servidores MySQL operando na porta 3306 localizados na Alemanha.
2. **Encontrar Câmeras IP nos Estados Unidos Excluindo a Califórnia**:
    - **Consulta**: `"webcam" AND "country:US" NOT "region:California"`
    - **Descrição**: Esta consulta retorna câmeras IP nos EUA, excluindo aquelas situadas na Califórnia.
3. **Identificar Servidores Apache com Versão Específica no Brasil**:
    - **Consulta**: `"service:HTTP" AND "product:Apache" AND "version:2.4.49" AND "country:BR"`
    - **Descrição**: Esta consulta localiza servidores Apache versão 2.4.49 no Brasil, útil para identificar servidores que possam estar vulneráveis a exploits conhecidos dessa versão.

A combinação de operadores booleanos com filtros específicos permite ao usuário do ZoomEye realizar pesquisas detalhadas e direcionadas, facilitando a identificação de dispositivos ou serviços que atendam a critérios precisos.

## Perguntas e Respostas:

**Capítulo 5: Pesquisas Avançadas e Uso de Filtros**

1. **Qual operador booleano é utilizado para incluir múltiplos termos em uma pesquisa no ZoomEye?**
    - A) AND
    - B) OR
    - C) NOT
    - D) XOR
2. **Como você exclui resultados que contenham um termo específico em sua pesquisa no ZoomEye?**
    - A) Utilizando o operador AND
    - B) Utilizando o operador OR
    - C) Utilizando o operador NOT
    - D) Utilizando o operador INCLUDE
3. **Para buscar dispositivos em uma faixa de endereços IP específica, qual filtro é utilizado no ZoomEye?**
    - A) ip:
    - B) net:
    - C) range:
    - D) subnet:
4. **Qual filtro permite que você busque por dispositivos em uma cidade específica no ZoomEye?**
    - A) city:
    - B) town:
    - C) location:
    - D) place:
5. **Como você pode encontrar dispositivos que utilizam uma versão específica de um serviço no ZoomEye?**
    - A) Usando o filtro version:
    - B) Usando o filtro service:
    - C) Usando o filtro app:
    - D) Usando o filtro software:
6. **Qual operador booleano é utilizado para buscar resultados que contenham pelo menos um dos termos especificados?**
    - A) AND
    - B) OR
    - C) NOT
    - D) NOR
7. **Para refinar uma busca por dispositivos com uma vulnerabilidade específica, qual filtro é apropriado no ZoomEye?**
    - A) vuln:
    - B) cve:
    - C) exploit:
    - D) flaw:
8. **Como você pode limitar os resultados da pesquisa a um intervalo de tempo específico no ZoomEye?**
    - A) Usando o filtro time:
    - B) Usando o filtro date:
    - C) Usando o filtro after: e before:
    - D) Usando o filtro period:
9. **Qual é a função do filtro 'os:' no ZoomEye?**
    - A) Filtrar por sistema operacional do dispositivo
    - B) Filtrar por tamanho do dispositivo
    - C) Filtrar por fabricante do dispositivo
    - D) Filtrar por localização do dispositivo
10. **Como você pode combinar múltiplos filtros em uma única consulta no ZoomEye?**
    - A) Não é possível combinar múltiplos filtros
    - B) Separando cada filtro com uma vírgula
    - C) Separando cada filtro com um espaço
    - D) Separando cada filtro com um ponto e vírgula

**Respostas:**

1. A) AND
2. C) Utilizando o operador NOT
3. A) ip:
4. A) city:
5. A) Usando o filtro version:
6. B) OR
7. B) cve:
8. C) Usando o filtro after: e before:
9. A) Filtrar por sistema operacional do dispositivo
10. C) Separando cada filtro com um espaço
