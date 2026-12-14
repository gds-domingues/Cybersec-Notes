---
tipo: curso
notion_id: 1c3b843c69aa810bb3e2fd6dd17ccd89
fonte_url: https://app.notion.com/p/1c3b843c69aa810bb3e2fd6dd17ccd89
titulo_original: 'Cryptography - Applying Brute Force Tools  '
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
tags_originais:
- Criptografia
ultima_edicao_origem: '2025-03-27T17:38:26.271Z'
tags:
- area/criptografia-e-confianca-digital
- tipo/curso
- origem/gds-defence
- tema/criptografia
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Cryptography - Applying Brute Force Tools 1c3b843c69aa810bb3e2fd6dd17ccd89.md
cobertura_conteudo: completa
responsavel: gds_area_07
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Aulas avulsas
---
# Cryptography - Applying Brute Force Tools

[[00 - Início e mapas/Cursos#Aulas avulsas|Cursos · aulas avulsas]]

Criado em: March 27, 2025 2:38 PM
Tags: Criptografia

# Crunch and Hydra

Upon completing the assignment, a comprehensive understanding was gained in the following areas:

1. The correlation between password complexity and the multitude of potential combinations.
2. The impact of the number of possible combinations on vulnerability to brute force attacks.
3. Proficient creation of password combinations using the 'crunch' tool.
4. Automation of password trials through the use of the 'hydra' tool.

**Introduction**

Consider an imaginary scenario where the password is precisely four characters, with each character having the following options:

- A digit: 10 digits (0 to 9)
- An uppercase English letter: 26 letters (A to Z)
- A lowercase English letter: 26 letters (a to z)

Hence, each character can be one of 62 different choices. Consequently, for a four-character password, the total number of possible combinations is calculated as 62×62×62×62 = 62⁴ = 14,776,336 unique passwords.

To enhance the password's complexity, symbols can be introduced, adding more than 30 characters to the set of choices.

Below is a table displaying the number of possible passwords for character lengths of 4, 6, 8, 10, 12, 14, and 16. The characters are limited to uppercase, lowercase, and digits.

While 14 million is a substantial number, a computer system can attempt all possible password combinations through brute force. If trying a password takes 0.001 seconds due to system throttling (limiting to 1,000 passwords per second), finding the password would take up to four hours.

For those curious about the mathematics, 62⁴ × 0.001 = 14,776 seconds is the time required to try out all the passwords. Converting this to hours (1 hour = 3,600 seconds) yields 14,776/3,600 = 4.1 hours. In reality, due to the password's potential location in the list, on average, finding the password could take around two hours (4.1/2 = 2.05 hours). Therefore, a four-character password is generally considered insecure.

It's essential to note that in this hypothetical scenario, assuming the ability to try 1,000 passwords every second, most systems would impose restrictions, such as lockouts or extended waiting periods, after a few incorrect attempts. However, with a password hash, offline attempts allow for faster trials limited only by the computer's speed.

To enhance password security, complexity can be increased by specifying a minimum password length and character variety. For instance, requiring at least one uppercase letter, one lowercase letter, one digit, and one symbol contributes to a more secure password.

**Pratical procedure:**

The process initiated by connecting to the TryHackMe website to access a virtual application for conducting tests using the Crunch and Hydra tools.

While on the site, Cryptograph rooms were searched to utilize the application from one of them. Once the application was accessed online, the testing phase began. The selected application featured a 16-character numeric keypad, as illustrated in the provided image.

![[99 - Anexos/GDS Defence/attachments/cd69f757-a197-4285-8b17-cb625c360fc0/Untitled.png]]

A list of PIN codes adhering to specified criteria needed to be compiled. This was achieved using Crunch, a tool designed to generate a comprehensive list of potential password combinations. The following command was executed:

```bash
crunch 3 3 0123456789ABCDEF -o 3digits.txt
```

The command breakdown is as follows:

- **`3`**: The first number denotes the minimum length of the generated password.
- **`3`**: The second number signifies the maximum length of the generated password.
- **`0123456789ABCDEF`**: This character set is used to generate the passwords.
- **`o 3digits.txt`**: This option saves the output to a file named 3digits.txt.

![[99 - Anexos/GDS Defence/attachments/d6425280-6c92-41ff-8245-d891ea3dbf0b/Untitled.png]]

After executing the command, the file **`3digits.txt`** was ready for brute-forcing the website.

An automated tool, Hydra, was employed to test the generated digit combinations. Hydra is a highly reliable tool for password testing.

Before initiating the process, it was essential to examine the HTML code of the page. This was achieved by right-clicking on the page and selecting "View Page Source." The observed details included the post method, the URL http://MACHINE_IP:8000/login.php, and the transmission of the PIN code value with the name "pin."

![[99 - Anexos/GDS Defence/attachments/e2da9b08-3f0f-4ace-9e31-717d27a1045b/Untitled.png]]

In simpler terms, the primary login page at http://MACHINE_IP:8000/pin.php receives user input and forwards it to /login.php using the name "pin." These details—post method, /login.php endpoint, and the "pin" parameter—are essential for configuring Hydra.

Hydra was used to systematically test every potential password within the system. The command for brute-forcing the specified form was as follows:

```bash
hydra -l '' -P 3digits.txt -f -v MACHINE_IP http-post-form "/login.php:pin=^PASS^:Access denied" -s 8000
```

The command sequentially tried passwords from the 3digits.txt file and included various specifications such as a blank login name, the password file to use, halting after finding a valid password, verbose output, the target's IP address, the HTTP method to use, and details about the login page and PIN code submission.

- **`l ''`**: Specifies that the login name is blank, as the security lock only requires a password.
- **`P 3digits.txt`**: Specifies the password file to use.
- **`f`**: Halts Hydra after discovering a valid password.
- **`v`**: Provides verbose output, aiding in error identification.
- **`MACHINE_IP`**: Represents the target's IP address.
- **`http-post-form`**: Declares the HTTP method to be used.
- **`"/login.php:pin=^PASS^:Access denied"`**: Consists of three parts separated by colons.
- **`s 8000`**: Specifies the port number on the target.

Executing this Hydra command is expected to take approximately three minutes to discover the password. An example of running the command is provided below.

![[99 - Anexos/GDS Defence/attachments/5e60a9c7-e598-4bdc-b05f-0457c2d201f4/Untitled.png]]

The output indicated that Hydra successfully identified a valid password. When executed on the AttackBox, this command was expected to complete within three minutes.

The newly discovered password for the IT server room was then input at http://MACHINE_IP:8000/ using the AttackBox's web browser, granting access to control.

**Conclusion:**

In conclusion, this assignment provided a comprehensive understanding of key aspects in the realm of cybersecurity and password security. The exploration of password complexity, its correlation with potential combinations, and the subsequent vulnerability to brute force attacks revealed critical insights. Additionally, the hands-on experience in proficiently creating password combinations using the 'crunch' tool and automating password trials through the 'hydra' tool added a practical dimension to the theoretical concepts.

The exploration extended to a hypothetical scenario where the complexity of passwords was analyzed, considering factors such as character types, lengths, and the impact of introducing symbols. This theoretical foundation was then applied practically, involving the generation of a list of potential password combinations and their systematic testing using the 'hydra' tool.

The practical procedure involved connecting to the TryHackMe website, accessing a virtual application, and utilizing the 'crunch' and 'hydra' tools to conduct tests. The application's unique feature, a 16-character numeric keypad, added a layer of complexity to the task. The compilation of a list of PIN codes adhering to specified criteria using the 'crunch' tool and subsequent testing with the 'hydra' tool showcased a step-by-step approach to password security testing.

The conclusion of the practical procedure marked the successful identification of a valid password for the IT server room. The demonstrated processes, from theoretical considerations to hands-on application, underscore the importance of robust password security practices in the ever-evolving landscape of cybersecurity.

# CeWL

**Objetives:**

1. **Understanding CeWL:**
    - What is CeWL.
    - What are the capabilities of CeWL
2. **Leveraging CeWL for Wordlist Generation:**
    - How can CeWL be used to generate a custom wordlist from a website.
3. **Customizing CeWL Output:**
    - How can the output of CeWL be tailored for specific tasks.

**Introduction:**

CeWL is a custom word list generator tool designed to crawl websites and generate word lists based on the site's content. In the realm of web security and penetration testing, spidering refers to the automated process of navigating and cataloguing a website's content. CeWL's unique capability lies in its capacity to extract site structure, content, and other relevant details, making it particularly valuable for penetration testers.

The tool's utility extends beyond mere wordlist generation. CeWL can compile lists of email addresses or usernames identified in team members' page links. This collected data then becomes potential input for brute-force operations, especially useful for uncovering login credentials or hidden directories using organization-specific terminology. CeWL proves to be a versatile asset for penetration testers seeking to enhance their reconnaissance and testing efforts.

CeWL distinguishes itself as a wordlist generator through its unique approach, setting it apart from other tools in the cybersecurity toolkit. Unlike many tools that rely on predefined lists or common dictionary attacks, CeWL sets itself apart in the following ways:

1. **Target-Specific Wordlists:** CeWL excels in crafting wordlists tailored to the content of a specific target website. This ensures that the generated list aligns inherently with the vocabulary and terminology unique to that site, thereby enhancing the efficiency of brute-force attacks.
2. **Depth of Search:** Going beyond single-page extraction, CeWL's capability to spider a website to a specified depth enables the extraction of words not only from the target page but also from linked pages up to the designated depth.
3. **Customizable Outputs:** CeWL offers a range of customization options for fine-tuning wordlists. Users can specify parameters such as minimum word length, removal of numbers, and inclusion of meta tags, allowing for tailored lists that suit specific credential or vulnerability targeting.
4. **Built-in Features:** While its primary function is wordlist generation, CeWL extends its utility with features like username enumeration from author meta tags and email extraction, providing added value to its users.
5. **Efficiency:** High degree of customizability, CeWL often generates shorter yet more relevant word lists compared to generic alternatives. This characteristic enhances the speed and precision of password attacks.
6. **Integration with Other Tools:** As a command-line-based tool, CeWL seamlessly integrates into automated workflows. Its outputs can be directly utilized by other cybersecurity tools, streamlining and enhancing the overall testing process.
7. **Actively Maintained:** One of CeWL's strengths is its active maintenance and regular updates. This commitment ensures its relevance and compatibility with contemporary security requirements, staying abreast of evolving cybersecurity challenges.

**Pratical Procedure:**

To carry out the practical exercise, a new Cryptograph room was selected on the TryHackMe site, focusing on the application of the CeWL tool. The chosen room featured a website named "AntarctiCrafts," where the application was deployed. The process involved accessing the login page at http://MACHINE_IP/login.php for further evaluation and testing using the CeWL tool.

Customizing the output for specific tasks is a notable feature of CeWL, offering a range of options to tailor wordlists according to specific requirements. Here are some key customization options:

1. **Specify Spidering Depth:** The -d option empowers users to determine how deeply CeWL should spider. For example, to spider two links deep, the following command can be used:

```bash
cewl http://MACHINE_IP -d 2 -w output1.txt
```

1. **Set Minimum and Maximum Word Length:** The -m and -x options allow users to establish the minimum and maximum word length, respectively. For instance, to gather words between 5 and 10 characters, the command would be:
2. **Handle Authentication:** For scenarios where the target site requires login credentials, the -a flag enables CeWL to handle form-based authentication.

```bash
cewl http://MACHINE_IP -m 5 -x 10 -w output2.txt
```

1. **Custom Extensions:** CeWL provides options such as --with-numbers, which appends numbers to words. Additionally, using --extension allows users to append custom extensions to each word, proving useful for directory or file brute-forcing.
2. **Follow External Links:** By default, CeWL does not spider external sites. However, the --offsite option permits users to include external sites in the spidering process.

These versatile customization features enhance CeWL's adaptability, making it a valuable tool for various penetration testing scenarios. Users can fine-tune wordlists to match specific criteria, thereby optimizing their testing efforts.

1. **Creating a password list using CeWL:** Using the AntarctiCrafts homepage to generate a wordlist that could potentially hold the key to the portal.

```bash
cewl -d 2 -m 5 -w passwords.txt http://MACHINE_IP --with-numbers
```

Using cat command to see the output:

```bash
cat passwords.txt
```

![[99 - Anexos/GDS Defence/attachments/612b8e3c-8635-4854-89c8-ff4f1105f9dd/Untitled.png]]

1. **Creating a username list using CeWL:** Using the AntarctiCrafts' Team Members page to generate a wordlist that could potentially contain the usernames of the employees.

```bash
cewl -d 0 -m 5 -w usernames.txt http://MACHINE_IP/team.php --lowercase
```

Using cat to see the output:

```bash
cat usernames.txt
```

![[99 - Anexos/GDS Defence/attachments/0937bb0e-b3fc-41ff-8e39-f0e1bdc14b39/Untitled.png]]

1. **Brute-forcing the login portal using wfuzz:** With the wordlist ready and the list of usernames from the Team Members page, it's time to test the login portal. Use **wfuzz** to brute-force the `/login.php`.

Wfuzz is a tool designed for brute-forcing web applications. It can be used to find resources not linked directories, servlets, scripts, etc, brute-force GET and POST parameters for checking different kinds of injections (SQL, XSS, LDAP), brute-force forms parameters (user/password) and fuzzing.

```bash
wfuzz -c -z file,usernames.txt -z file,passwords.txt --hs "Please enter the correct credentials" -u http://MACHINE_IP/login.php -d "username=FUZZ&password=FUZ2Z"
```

![[99 - Anexos/GDS Defence/attachments/e9da0c70-cb6d-40e5-b892-916393a4eece/Untitled.png]]

Customizing the parameters for specific tasks is crucial when using the command involving Hydra and CeWL:

1. **Load Usernames List:** The -z file,usernames.txt option is utilized to load the usernames list into Hydra.
    
    ```bash
    -z file,usernames.txt
    ```
    
2. **Load Passwords List:** The -z file,passwords.txt option incorporates the password list generated by CeWL into Hydra.
    
    ```bash
    -z file,passwords.txt
    ```
    
3. **Hide Unwanted Responses:** The --hs "Please enter the correct credentials" flag conceals responses that contain the specified string, "Please enter the correct credentials." This string typically represents the message displayed for incorrect login attempts.
    
    ```bash
    --hs "Please enter the correct credentials"
    ```
    
4. **Specify Target URL:** The -u option designates the target URL for the brute-force attack.
    
    ```bash
    -u [TARGET_URL]
    ```
    
5. **Define POST Data Format:** The -d "username=FUZZ&password=FUZ2Z" option outlines the POST data format, where FUZZ will be dynamically replaced by usernames, and FUZ2Z by passwords during the attack.
    
    ```bash
    -d "username=FUZZ&password=FUZ2Z"
    ```
    

Note: The displayed output may contain the term REDACTED to conceal the correct combination of username and password, ensuring sensitive information is not revealed. This precaution is taken to protect the confidentiality of valid login credentials.

1. The login portal of the application is located at **`http://MACHINE_IP/login.php`**. Using the credentials obtained from the brute-force attack to log in to the application.

![[99 - Anexos/GDS Defence/attachments/b047900f-53db-4d19-beac-52fccd49a1c1/Untitled.png]]

**Conclusion:**

The incident of AntarctiCrafts experiencing an unforeseen breach has shed light on the effectiveness of targeted brute-force attacks. The rapid and successful unauthorized access strongly suggests that the attacker may have employed a specialized and context-specific wordlist, potentially created using tools like CeWL. This particular tool has the capability to analyze a company's public content, generating a wordlist that is tailored with unique industry jargon and terminologies.

This breach emphasizes the dual nature of such tools — while they prove invaluable for security assessments, they can also become potent weapons in the wrong hands. In the case of AntarctiCrafts, this incident underscores the critical importance of implementing robust security measures and maintaining consistent awareness of potential threats. It serves as a stark reminder of the need for vigilance and proactive security practices in safeguarding against unauthorized access and potential breaches.
