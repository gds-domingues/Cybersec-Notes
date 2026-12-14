---
tipo: curso
notion_id: 1c3b843c69aa8165aea7c3f315b1d682
fonte_url: https://app.notion.com/p/1c3b843c69aa8165aea7c3f315b1d682
titulo_original: Preventing File Upload Vulnerabilities
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- File Upload Attacks
- File Uploads Notes
tags_originais:
- Prevention
ultima_edicao_origem: '2025-03-27T17:41:51.997Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacao-de-exposicao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Upload Attacks/File Uploads Notes/Preventing File Upload Vulnerabilities 1c3b843c69aa8165aea7c3f315b1d682.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: File Upload Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Preventing File Upload Vulnerabilities

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Upload Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Prevention
Página: 10

## Recomendações de Segurança para Upload de Arquivos

Ao longo deste módulo, discutimos vários métodos de exploração de diferentes vulnerabilidades de upload de arquivo. Em qualquer teste de penetração ou exercício de bug bounty que participamos, devemos ser capazes de relatar pontos de ação a serem tomados para retificar as vulnerabilidades identificadas.

Esta seção discutirá o que podemos fazer para garantir que nossas funções de upload de arquivo estejam codificadas de forma segura e protegidas contra exploração, e quais pontos de ação podemos recomendar para cada tipo de vulnerabilidade de upload de arquivo.

### Validação de Extensão

O primeiro e mais comum tipo de vulnerabilidade de upload discutido neste módulo foi a validação de extensão de arquivo. As extensões de arquivo desempenham um papel importante em como os arquivos e scripts são executados, pois a maioria dos servidores web e aplicações web tendem a usar extensões de arquivo para definir suas propriedades de execução. Por isso, devemos garantir que nossas funções de upload de arquivo possam lidar de forma segura com a validação de extensão.

Embora a lista branca de extensões seja sempre mais segura, como vimos anteriormente, é recomendado usar ambas as abordagens, listando as extensões permitidas e colocando na lista negra as extensões perigosas. Desta forma, a lista negra impedirá o upload de scripts maliciosos se a lista branca for eventualmente contornada (por exemplo, `shell.php.jpg`). O exemplo a seguir mostra como isso pode ser feito com uma aplicação web em PHP, mas o mesmo conceito pode ser aplicado a outros frameworks:

```php
$fileName = basename($_FILES["uploadFile"]["name"]);

// teste de lista negra
if (preg_match('/^.+\.ph(p|ps|ar|tml)/', $fileName)) {
    echo "Apenas imagens são permitidas";
    die();
}

// teste de lista branca
if (!preg_match('/^.*\.(jpg|jpeg|png|gif)$/', $fileName)) {
    echo "Apenas imagens são permitidas";
    die();
}
```

Observamos que, com a extensão na lista negra, a aplicação web verifica se a extensão existe em qualquer lugar no nome do arquivo, enquanto com a lista branca, a aplicação web verifica se o nome do arquivo termina com a extensão. Além disso, também devemos aplicar validação de arquivo tanto no back-end quanto no front-end. Mesmo que a validação no front-end possa ser facilmente contornada, ela reduz as chances de os usuários fazerem upload de arquivos não intencionais, potencialmente acionando um mecanismo de defesa e nos enviando um alerta falso.

### Validação de Conteúdo

Como também aprendemos neste módulo, a validação de extensão não é suficiente, pois também devemos validar o conteúdo do arquivo. Não podemos validar um sem o outro e devemos sempre validar tanto a extensão do arquivo quanto seu conteúdo. Além disso, devemos sempre garantir que a extensão do arquivo corresponda ao conteúdo do arquivo.

O exemplo a seguir mostra como podemos validar a extensão do arquivo por meio de uma lista branca e validar tanto a Assinatura do Arquivo quanto o cabeçalho HTTP Content-Type, garantindo que ambos correspondam ao tipo de arquivo esperado:

```php
$fileName = basename($_FILES["uploadFile"]["name"]);
$contentType = $_FILES['uploadFile']['type'];
$MIMEtype = mime_content_type($_FILES['uploadFile']['tmp_name']);

// teste de lista branca
if (!preg_match('/^.*\.png$/', $fileName)) {
    echo "Apenas imagens PNG são permitidas";
    die();
}

// teste de conteúdo
foreach (array($contentType, $MIMEtype) as $type) {
    if (!in_array($type, array('image/png'))) {
        echo "Apenas imagens PNG são permitidas";
        die();
    }
}
```

### Divulgação de Upload

Outra coisa que devemos evitar é divulgar o diretório de uploads ou fornecer acesso direto ao arquivo enviado. É sempre recomendado ocultar o diretório de uploads dos usuários finais e apenas permitir que eles baixem os arquivos enviados por meio de uma página de download.

Podemos escrever um script download.php para buscar o arquivo solicitado do diretório de uploads e, em seguida, baixar o arquivo para o usuário final. Desta forma, a aplicação web oculta o diretório de uploads e impede que o usuário acesse diretamente o arquivo enviado. Isso pode reduzir significativamente as chances de acessar um script malicioso enviado para executar código.

Se utilizarmos uma página de download, devemos garantir que o script download.php apenas conceda acesso aos arquivos de propriedade dos usuários (ou seja, evitar vulnerabilidades IDOR/LFI) e que os usuários não tenham acesso direto ao diretório de uploads (ou seja, erro 403). Isso pode ser conseguido utilizando os cabeçalhos Content-Disposition e nosniff e usando um cabeçalho Content-Type preciso.

Além de restringir o diretório de uploads, também devemos randomizar os nomes dos arquivos enviados no armazenamento e armazenar seus nomes originais "sanitizados" em um banco de dados. Quando o script download.php precisa baixar um arquivo, ele busca seu nome original no banco de dados e o fornece no momento do download para o usuário. Desta forma, os usuários não saberão o diretório de uploads nem o nome do arquivo enviado. Também podemos evitar vulnerabilidades causadas por injeções nos nomes dos arquivos, como vimos na seção anterior.

Outra coisa que podemos fazer é armazenar os arquivos enviados em um servidor ou contêiner separado. Se um atacante conseguir obter execução remota de código, ele apenas comprometeria o servidor de uploads, não todo o servidor back-end. Além disso, os servidores web podem ser configurados para impedir que aplicações web acessem arquivos fora de seus diretórios restritos, usando configurações como (open_basedir) no PHP.

### Segurança Adicional

As dicas acima devem reduzir significativamente as chances de upload e acesso a um arquivo malicioso. Podemos tomar algumas outras medidas para garantir que o servidor back-end não seja comprometido se alguma das medidas acima for contornada.

Uma configuração crítica que podemos adicionar é desabilitar funções específicas que podem ser usadas para executar comandos do sistema por meio da aplicação web. Por exemplo, para fazer isso no PHP, podemos usar a configuração `disable_functions` no php.ini e adicionar funções perigosas, como exec, shell_exec, system, passthru e algumas outras.

Outra coisa que devemos fazer é desabilitar a exibição de quaisquer erros do sistema ou do servidor, para evitar a divulgação de informações sensíveis. Devemos sempre lidar com erros no nível da aplicação web e imprimir erros simples que expliquem o erro sem divulgar detalhes sensíveis ou específicos, como o nome do arquivo, diretório de uploads ou os erros brutos.

Finalmente, a seguir estão algumas outras dicas que devemos considerar para nossas aplicações web:

- Limitar o tamanho do arquivo
- Atualizar todas as bibliotecas usadas
- Verificar arquivos enviados em busca de malware ou strings maliciosas
- Utilizar um Web Application Firewall (WAF) como uma camada secundária de proteção

Uma vez que realizarmos todas as medidas de segurança discutidas nesta seção, a aplicação web deve estar relativamente segura e não vulnerável a ameaças comuns de upload de arquivos. Ao realizar um teste de penetração web, podemos usar esses pontos como uma lista de verificação e fornecer os que estão faltando para os desenvolvedores preencherem quaisquer lacunas restantes.
