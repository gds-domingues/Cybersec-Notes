# Protocols and Servers

Tags: Protocols

Muitos outros protocolos padrões são de interesse para atacantes. Por exemplo, o **Server Message Block (SMB)** oferece acesso compartilhado a arquivos e impressoras entre redes, sendo um alvo interessante. No entanto, o objetivo desta sala é fornecer um bom conhecimento de alguns **protocolos comuns** e como eles funcionam por baixo dos panos. Uma única sala ou até mesmo um módulo completo não consegue cobrir todos os protocolos de rede.

É importante lembrar os **números de portas padrão** dos protocolos comuns. Para conveniência, os serviços que abordamos estão listados na tabela abaixo, organizados em ordem alfabética.

### Protocolos e suas portas

| **Protocolo** | **Porta TCP** | **Aplicação(s)** | **Segurança de Dados** |
| --- | --- | --- | --- |
| **FTP** | 21 | Transferência de Arquivos | Texto claro (Cleartext) |
| **FTPS** | 990 | Transferência de Arquivos | Criptografado (Encrypted) |
| **HTTP** | 80 | Web mundial (WWW) | Texto claro (Cleartext) |
| **HTTPS** | 443 | Web mundial (WWW) | Criptografado (Encrypted) |
| **IMAP** | 143 | Email (MDA) | Texto claro (Cleartext) |
| **IMAPS** | 993 | Email (MDA) | Criptografado (Encrypted) |
| **POP3** | 110 | Email (MDA) | Texto claro (Cleartext) |
| **POP3S** | 995 | Email (MDA) | Criptografado (Encrypted) |
| **SFTP** | 22 | Transferência de Arquivos | Criptografado (Encrypted) |
| **SSH** | 22 | Acesso Remoto e Transferência de Arquivos | Criptografado (Encrypted) |
| **SMTP** | 25 | Email (MTA) | Texto claro (Cleartext) |
| **SMTPS** | 465 | Email (MTA) | Criptografado (Encrypted) |
| **Telnet** | 23 | Acesso Remoto | Texto claro (Cleartext) |

Uma ferramenta muito eficiente para realizar ataques de senha é o **Hydra**, que pode ser executada no terminal. A seguir, um resumo de suas principais opções:

### Opções do Hydra

| **Opção** | **Explicação** |
| --- | --- |
| **-l username** | Fornece o nome de login |
| **-P WordList.txt** | Especifica a lista de senhas a ser usada |
| **server service** | Define o endereço e serviço a ser atacado |
| **-s PORT** | Usa em caso de porta de serviço não padrão |
| **-V ou -vV** | Mostra as combinações de login e senha testadas |
| **-d** | Exibe saída de depuração se o verbose não ajudar |