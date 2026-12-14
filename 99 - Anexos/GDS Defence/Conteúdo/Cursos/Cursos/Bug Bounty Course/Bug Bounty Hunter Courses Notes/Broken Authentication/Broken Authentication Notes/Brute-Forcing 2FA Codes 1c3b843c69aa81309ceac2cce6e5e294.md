# Brute-Forcing 2FA Codes

Tags: Brute-Force Attacks
Página: 6

### Ataques a Autenticação de Dois Fatores (2FA)

A autenticação de dois fatores (2FA) oferece uma camada adicional de segurança para proteger contas de usuário contra acesso não autorizado. Normalmente, isso é alcançado combinando autenticação baseada em conhecimento (senha) com autenticação baseada em posse (o dispositivo 2FA). No entanto, a 2FA também pode ser implementada combinando quaisquer dois dos três principais tipos de autenticação discutidos anteriormente. Assim, a 2FA torna significativamente mais difícil para os atacantes acessarem uma conta, mesmo que consigam obter as credenciais do usuário. Ao exigir que os usuários forneçam uma segunda forma de autenticação, como um código de uso único gerado por um aplicativo autenticador ou enviado por SMS, a 2FA mitiga o risco de acesso não autorizado. Esta camada extra de segurança melhora significativamente a postura geral de segurança de uma conta, reduzindo a probabilidade de brechas bem-sucedidas.

### Ataques à Autenticação de Dois Fatores (2FA)

Uma das implementações mais comuns da 2FA depende da senha do usuário e de uma senha de uso único baseada em tempo (TOTP) fornecida ao smartphone do usuário por um aplicativo autenticador ou via SMS. Esses TOTPs normalmente consistem apenas em dígitos, tornando-os potencialmente adivinháveis se o comprimento for insuficiente e a aplicação web não implementar medidas contra submissões sucessivas de TOTPs incorretos. Para nosso laboratório, assumiremos que obtivemos credenciais válidas em um ataque de phishing anterior: `admin:admin`. No entanto, a aplicação web está protegida com 2FA, como podemos ver após fazer login com as credenciais obtidas:

![Untitled](../../../../../../../../attachments/a12ec9e3-593e-47ba-bb61-c79aee3e2ff9/Untitled.png)

A mensagem na aplicação web mostra que o TOTP é um código de 4 dígitos. Como existem apenas 10.000 variações possíveis, podemos facilmente tentar todos os códigos possíveis. Para fazer isso, vamos primeiro olhar para a solicitação correspondente para preparar nossos parâmetros para `ffuf`:

![Untitled](../../../../../../../../attachments/336eafbc-3630-40ca-9136-4a5db64196d4/Untitled.png)

[](https://app.notion.comimage)

Como podemos ver, o TOTP é passado no parâmetro POST `otp`. Além disso, precisamos especificar nosso token de sessão no cookie `PHPSESSID` para associar o TOTP com nossa sessão autenticada. Assim como na seção anterior, podemos gerar uma lista de palavras contendo todos os números de 4 dígitos de 0000 a 9999 da seguinte maneira:

```bash
Gabriel D@htb[/htb]$ seq -w 0 9999 > tokens.txt
```

Depois, podemos usar o seguinte comando para fazer força bruta no TOTP correto filtrando as respostas que contêm a mensagem de erro "Código 2FA Inválido":

```bash
Gabriel D@htb[/htb]$ ffuf -w ./tokens.txt -u http://bf_2fa.htb/2fa.php -X POST -H "Content-Type: application/x-www-form-urlencoded" -b "PHPSESSID=fpfcm5b8dh1ibfa7idg0he7l93" -d "otp=FUZZ" -fr "Código 2FA Inválido"
```

**Resultado:**

```yaml
[Status: 302, Size: 0, Words: 1, Lines: 1, Duration: 648ms]
    * FUZZ: 6513
[Status: 302, Size: 0, Words: 1, Lines: 1, Duration: 635ms]
    * FUZZ: 6514

[Status: 302, Size: 0, Words: 1, Lines: 1, Duration: 1ms]
    * FUZZ: 9999
```

Como podemos ver, recebemos muitos acertos. Isso ocorre porque nossa sessão passou com sucesso na verificação de 2FA após fornecermos o TOTP correto. Como `6513` foi o primeiro acerto, podemos assumir que esse foi o TOTP correto. Após isso, nossa sessão é marcada como totalmente autenticada, então todas as solicitações usando nosso cookie de sessão são redirecionadas para `/admin.php`. Para acessar a página protegida, podemos simplesmente acessar o endpoint `/admin.php` no navegador e ver que passamos com sucesso pela 2FA.