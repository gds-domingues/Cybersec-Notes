---
tipo: curso
notion_id: 1c3b843c69aa814f80d0d000463eee3c
fonte_url: https://app.notion.com/p/1c3b843c69aa814f80d0d000463eee3c
titulo_original: Limited File Uploads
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
- Other Upload Attacks
ultima_edicao_origem: '2025-03-27T17:41:51.995Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Upload Attacks/File Uploads Notes/Limited File Uploads 1c3b843c69aa814f80d0d000463eee3c.md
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
# Limited File Uploads

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Upload Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Other Upload Attacks
Página: 8

## Bypass de Uploads de Arquivo: Exploração de Tipos de Arquivo Permitidos

Até agora, temos lidado principalmente com bypass de filtros para obter uploads de arquivos arbitrários através de uma aplicação web vulnerável, que é o foco principal deste módulo. Enquanto formulários de upload de arquivo com filtros fracos podem ser explorados para fazer upload de arquivos arbitrários, alguns formulários de upload têm filtros seguros que podem não ser exploráveis com as técnicas discutidas. No entanto, mesmo que lidemos com um upload de arquivo limitado (isto é, não arbitrário), que só permite que subamos tipos específicos de arquivo, ainda podemos ser capazes de realizar alguns ataques na aplicação web.

Certos tipos de arquivo, como SVG, HTML, XML e até mesmo algumas imagens e documentos, podem permitir que introduzamos novas vulnerabilidades na aplicação web ao enviar versões maliciosas desses arquivos. Por isso, fuzzing de extensões de arquivos permitidas é um exercício importante para qualquer ataque de upload de arquivo. Isso nos permite explorar que ataques podem ser possíveis no servidor web. Vamos explorar alguns desses ataques.

### XSS

Muitos tipos de arquivo podem permitir que introduzamos uma vulnerabilidade de XSS armazenado na aplicação web ao enviar versões maliciosas deles.

O exemplo mais básico é quando uma aplicação web nos permite enviar arquivos HTML. Embora arquivos HTML não permitam executar código (por exemplo, PHP), ainda seria possível implementar código JavaScript neles para realizar um ataque XSS ou CSRF em quem visitar a página HTML enviada. Se o alvo vê um link de um site que confia e o site é vulnerável a envio de documentos HTML, pode ser possível enganá-los para visitar o link e realizar o ataque em suas máquinas.

Outro exemplo de ataques XSS são aplicações web que exibem metadados de uma imagem após o upload. Para tais aplicações web, podemos incluir uma carga útil de XSS em um dos parâmetros de Metadados que aceitam texto bruto, como os parâmetros Comment ou Artist, da seguinte forma:

```bash
Gabriel D@htb[/htb]$ exiftool -Comment=' "><img src=1 onerror=alert(window.origin)>' HTB.jpg
Gabriel D@htb[/htb]$ exiftool HTB.jpg
...SNIP...
Comment                         :  "><img src=1 onerror=alert(window.origin)>
```

Podemos ver que o parâmetro Comment foi atualizado para nossa carga útil de XSS. Quando os metadados da imagem forem exibidos, a carga útil de XSS deve ser disparada e o código JavaScript será executado para realizar o ataque XSS. Além disso, se mudarmos o MIME-Type da imagem para text/html, algumas aplicações web podem exibi-lo como um documento HTML em vez de uma imagem, caso em que a carga útil de XSS seria disparada mesmo que os metadados não fossem exibidos diretamente.

Finalmente, ataques XSS também podem ser realizados com imagens SVG, juntamente com vários outros ataques. Imagens Scalable Vector Graphics (SVG) são baseadas em XML e descrevem gráficos vetoriais 2D, que o navegador renderiza em uma imagem. Por essa razão, podemos modificar seus dados XML para incluir uma carga útil de XSS. Por exemplo, podemos escrever o seguinte em HTB.svg:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN" "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="1" height="1">
    <rect x="1" y="1" width="1" height="1" fill="green" stroke="black" />
    <script type="text/javascript">alert(window.origin);</script>
</svg>
```

Uma vez que subimos a imagem para a aplicação web, a carga útil de XSS será disparada sempre que a imagem for exibida.

Para mais informações sobre XSS, você pode se referir ao módulo de Cross-Site Scripting (XSS).

**Exercício:** Tente os ataques acima com o exercício no final desta seção e veja se a carga útil de XSS é disparada e exibe o alerta.

### XXE

Ataques similares podem ser realizados para exploração de XXE. Com imagens SVG, também podemos incluir dados XML maliciosos para vazar o código-fonte da aplicação web e outros documentos internos dentro do servidor. O exemplo a seguir pode ser usado para uma imagem SVG que vaza o conteúdo de (/etc/passwd):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE svg [ <!ENTITY xxe SYSTEM "file:///etc/passwd"> ]>
<svg>&xxe;</svg>
```

Uma vez que a imagem SVG acima é enviada e visualizada, o documento XML será processado e devemos obter as informações de (/etc/passwd) impressas na página ou exibidas no código-fonte da página. Da mesma forma, se a aplicação web permitir o upload de documentos XML, então a mesma carga útil pode realizar o mesmo ataque quando os dados XML são exibidos na aplicação web.

Ler arquivos do sistema como /etc/passwd pode ser muito útil para a enumeração do servidor, mas pode ter um benefício ainda mais significativo para testes de penetração web, pois nos permite ler os arquivos de código-fonte da aplicação web. Acesso ao código-fonte nos permitirá encontrar mais vulnerabilidades para explorar dentro da aplicação web através de Testes de Penetração de Caixa Branca. Para exploração de Upload de Arquivo, pode nos permitir localizar o diretório de upload, identificar extensões permitidas ou encontrar o esquema de nomeação de arquivos, o que pode ser útil para exploração adicional.

Para usar XXE para ler código-fonte em aplicações web PHP, podemos usar a seguinte carga útil em nossa imagem SVG:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE svg [ <!ENTITY xxe SYSTEM "php://filter/convert.base64-encode/resource=index.php"> ]>
<svg>&xxe;</svg>
```

Uma vez que a imagem SVG é exibida, devemos obter o conteúdo codificado em base64 de index.php, que podemos decodificar para ler o código-fonte. Para mais informações sobre XXE, você pode se referir ao módulo de Ataques Web.

Usar dados XML não é exclusivo de imagens SVG, pois também é utilizado por muitos tipos de documentos, como PDF, Documentos Word, Documentos PowerPoint, entre outros. Todos esses documentos incluem dados XML dentro deles para especificar seu formato e estrutura. Suponha que uma aplicação web use um visualizador de documentos vulnerável a XXE e permita o upload de qualquer um desses documentos. Nesse caso, também podemos modificar seus dados XML para incluir os elementos XXE maliciosos, e seríamos capazes de realizar um ataque XXE cego no servidor web back-end.

Outro ataque semelhante que também é alcançável através desses tipos de arquivo é um ataque SSRF. Podemos utilizar a vulnerabilidade XXE para enumerar os serviços internamente disponíveis ou até mesmo chamar APIs privadas para realizar ações privadas. Para mais informações sobre SSRF, você pode se referir ao módulo de Ataques do Lado do Servidor.

### DoS

Finalmente, muitas vulnerabilidades de upload de arquivo podem levar a um ataque de Denial of Service (DoS) no servidor web. Por exemplo, podemos usar as cargas úteis XXE anteriores para realizar ataques DoS, conforme discutido no módulo de Ataques Web.

Além disso, podemos utilizar uma Bomba de Descompressão com tipos de arquivos que usam compressão de dados, como arquivos ZIP. Se uma aplicação web descompacta automaticamente um arquivo ZIP, é possível enviar um arquivo ZIP malicioso contendo arquivos ZIP aninhados dentro dele, o que pode eventualmente levar a muitos Petabytes de dados, resultando em um crash no servidor back-end.

Outro possível ataque DoS é um ataque de Inundação de Pixels com alguns arquivos de imagem que utilizam compressão de imagem, como JPG ou PNG. Podemos criar qualquer arquivo de imagem JPG com qualquer tamanho de imagem (por exemplo, 500x500) e, em seguida, modificar manualmente seus dados de compressão para dizer que tem um tamanho de (0xffff x 0xffff), o que resulta em uma imagem com um tamanho percebido de 4 Gigapixels. Quando a aplicação web tenta exibir a imagem, ela tentará alocar toda a sua memória para essa imagem, resultando em um crash no servidor back-end.

Além desses ataques, podemos tentar alguns outros métodos para causar um DoS no servidor back-end. Uma maneira é enviar um arquivo excessivamente grande, pois alguns formulários de upload podem não limitar o tamanho do arquivo de upload ou verificá-lo antes do upload, o que pode encher o disco rígido do servidor e causar um crash ou desaceleração considerável.

Se a função de upload for vulnerável a travessia de diretórios, também podemos tentar enviar arquivos para um diretório diferente (por exemplo, ../../../etc/passwd), o que também pode causar um crash no servidor. Tente procurar outros exemplos de ataques DoS através de uma funcionalidade de upload de arquivo vulnerável.
