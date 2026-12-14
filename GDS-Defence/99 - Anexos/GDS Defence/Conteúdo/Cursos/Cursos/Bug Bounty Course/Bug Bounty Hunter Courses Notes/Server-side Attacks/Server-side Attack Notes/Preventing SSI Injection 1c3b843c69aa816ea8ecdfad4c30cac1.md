# Preventing SSI Injection

Tags: SSI Injection
Página: 15

### Prevenção de Injeção SSI

Como vimos, uma implementação inadequada do SSI pode resultar em vulnerabilidades na web. A injeção SSI pode levar a consequências devastadoras, incluindo execução remota de código e, portanto, à tomada de controle do servidor web. Para prevenir a injeção SSI, uma aplicação web que usa SSI deve implementar medidas de segurança apropriadas.

### Prevenção

Assim como em qualquer vulnerabilidade de injeção, os desenvolvedores devem validar e sanitizar cuidadosamente a entrada do usuário para evitar a injeção SSI. Isso é particularmente importante quando a entrada do usuário é usada dentro das diretivas SSI ou gravada em arquivos que podem conter diretivas SSI de acordo com a configuração do servidor web. Além disso, é crucial configurar o servidor web para restringir o uso de SSI a determinadas extensões de arquivo e, possivelmente, até mesmo a diretórios específicos. Além disso, as capacidades de diretivas SSI específicas podem ser limitadas para ajudar a mitigar o impacto das vulnerabilidades de injeção SSI. Por exemplo, pode ser possível desativar a diretiva `exec` se não for ativamente necessária.