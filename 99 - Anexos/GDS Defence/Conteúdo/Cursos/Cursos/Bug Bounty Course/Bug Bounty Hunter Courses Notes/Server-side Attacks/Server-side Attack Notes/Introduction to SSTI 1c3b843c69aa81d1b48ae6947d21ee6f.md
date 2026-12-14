# Introduction to SSTI

Tags: SSTI
Página: 8

### Injeção de Template no Lado do Servidor (SSTI)

Como o nome sugere, a Injeção de Template no Lado do Servidor (SSTI) ocorre quando um atacante consegue injetar código de template em um template que é posteriormente renderizado pelo servidor. Se um atacante injetar código malicioso, o servidor pode executar esse código durante o processo de renderização, permitindo que o atacante tome controle total do servidor.

### Injeção de Template no Lado do Servidor

Como vimos na seção anterior, a renderização de templates lida inerentemente com valores dinâmicos fornecidos ao motor de template durante a renderização. Muitas vezes, esses valores dinâmicos são fornecidos pelo usuário. No entanto, motores de template podem lidar com a entrada do usuário de maneira segura se forem fornecidos como valores para a função de renderização. Isso ocorre porque os motores de template inserem os valores nos lugares correspondentes no template e não executam nenhum código dentro dos valores. Por outro lado, a SSTI ocorre quando um atacante pode controlar o parâmetro do template, já que os motores de template executam o código fornecido no template.

Se a templating for implementada corretamente, a entrada do usuário é sempre fornecida à função de renderização como valores e nunca na string do template. No entanto, a SSTI pode ocorrer quando a entrada do usuário é inserida no template antes que a função de renderização seja chamada no template. Outra instância seria se uma aplicação web chamasse a função de renderização no mesmo template várias vezes. Se a entrada do usuário for inserida no resultado do primeiro processo de renderização, ela seria considerada parte da string do template no segundo processo de renderização, potencialmente resultando em SSTI. Por fim, aplicações web que permitem que os usuários modifiquem ou enviem templates existentes resultam em uma óbvia vulnerabilidade de SSTI.