---
tipo: curso
notion_id: 1c3b843c69aa8122b184cb340ba267e9
fonte_url: https://app.notion.com/p/1c3b843c69aa8122b184cb340ba267e9
titulo_original: 'Burp Suite: The Basics'
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
tags_originais:
- Framework
ultima_edicao_origem: '2025-04-08T18:50:22.320Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Burp Suite The Basics 1c3b843c69aa8122b184cb340ba267e9.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa818f855eec0c3d2ee588
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa818f855eec0c3d2ee588
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Aulas avulsas
---
# Burp Suite The Basics

[[00 - Início e mapas/Cursos#Aulas avulsas|Cursos · aulas avulsas]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Criado em: March 27, 2025 2:38 PM
Tags: Framework

## Introduction

This passage outlines the objectives and content focus of a room dedicated to understanding the basics of the Burp Suite web application security testing framework. Here's a breakdown:

1. **Introduction to Burp Suite:**
    - The room aims to provide a comprehensive introduction to Burp Suite, a popular tool used for web application security testing.
2. **Overview of Tools:**
    - The focus extends to a detailed exploration of the various tools integrated within the Burp Suite framework. This includes an understanding of the functionalities each tool offers.
3. **Installation Guidance:**
    - The room offers step-by-step guidance on installing Burp Suite on the user's system. This ensures that participants can seamlessly set up and access the framework for learning and practical application.
4. **Navigation and Configuration:**
    - Detailed guidance is provided on navigating and configuring Burp Suite. This encompasses understanding the user interface and customizing configurations according to specific needs.
5. **Core Component - Burp Proxy:**
    - The Burp Proxy, a fundamental component of Burp Suite, is introduced. It is likely that the room will cover the role of Burp Proxy in intercepting and modifying HTTP/S requests, a crucial aspect of web application testing.
6. **Emphasis on Theory:**
    - The room's approach leans more towards theoretical content, intending to lay a solid theoretical foundation for participants. This foundational knowledge is crucial for effective use of the Burp Suite framework in practical scenarios.
7. **Encouragement for Experimentation:**
    - Participants are encouraged to actively experiment with Burp Suite. This hands-on approach is deemed essential for a deeper understanding of the tool's fundamentals and functionalities.

## What is Burp Suite

This passage provides a comprehensive overview of Burp Suite, highlighting its key features, applications, and editions. Here's a breakdown of the key points:

1. **Definition of Burp Suite:**
    - Burp Suite is a Java-based framework designed for web application penetration testing. It is widely recognized as an industry-standard tool for security assessments of web and mobile applications, including those using APIs.
2. **Core Functionality - HTTP/HTTPS Traffic Capture and Manipulation:**
    - The core capability of Burp Suite lies in capturing and allowing manipulation of all HTTP/HTTPS traffic between a browser and a web server. This interception ability forms the foundational feature of the framework.
3. **Flexibility in Request Handling:**
    - Users can intercept requests and route them to different components within the Burp Suite framework. This flexibility enables in-depth exploration and analysis of web requests.
4. **Invaluable Tool for Manual Web Application Testing:**
    - The ability to intercept, view, and modify web requests before reaching the target server or manipulating responses before reaching the browser makes Burp Suite a crucial tool for manual web application testing.
5. **Editions of Burp Suite:**
    - Burp Suite is available in different editions, with a focus on the Burp Suite Community Edition for non-commercial use. There are also Professional and Enterprise editions with advanced features and licensing requirements.
6. **Burp Suite Professional:**
    - This edition includes features such as an automated vulnerability scanner, a fuzzer/brute-forcer without rate limitations, project saving and report generation, an API for integration with other tools, unrestricted extension capabilities, and access to the Burp Suite Collaborator.
7. **Burp Suite Enterprise:**
    - Primarily used for continuous scanning, Burp Suite Enterprise features an automated scanner that periodically scans web applications for vulnerabilities. It resides on a server and constantly scans target web applications for potential vulnerabilities.
8. **Focus on Burp Suite Community Edition:**
    - The text emphasizes that, for the provided demonstrations, the focus will be on the core feature set provided by the Burp Suite Community Edition, which is freely accessible for non-commercial use within legal boundaries.
9. **Consistent Functionality Across Platforms:**
    - It notes that the demonstrations utilize Burp Suite for Windows, but the functionality remains consistent with the version installed on the AttackBox.

![[99 - Anexos/GDS Defence/attachments/dd3d403a-bc2a-43b6-9ca3-e18315839a4b/Untitled.png]]

## Features of Burp Community

This passage elaborates on the key features of Burp Suite Community Edition, highlighting its capabilities and their relevance in web application testing. Here's a breakdown of the mentioned features:

1. **Proxy:**
    - The Burp Proxy is a prominent and essential component of Burp Suite. It facilitates the interception and modification of requests and responses during interactions with web applications.
2. **Repeater:**
    - Repeater is another well-known feature that allows users to capture, modify, and resend the same request multiple times. This functionality is valuable for tasks like crafting payloads through trial and error (e.g., in SQL Injection) or testing the vulnerability of an endpoint.
3. **Intruder:**
    - Despite rate limitations in Burp Suite Community, Intruder enables spraying endpoints with requests. It is commonly used for tasks like brute-force attacks or fuzzing endpoints to identify vulnerabilities.
4. **Decoder:**
    - Decoder provides a service for data transformation. It can decode captured information or encode payloads before sending them to the target. Leveraging Decoder within Burp Suite is noted for its efficiency.
5. **Comparer:**
    - Comparer allows the comparison of two pieces of data at either the word or byte level. While not exclusive to Burp Suite, its integration accelerates the process by sending potentially large data segments directly to a comparison tool with a single keyboard shortcut.
6. **Sequencer:**
    - Sequencer is typically used when assessing the randomness of tokens, such as session cookie values. It helps identify vulnerabilities in algorithms generating supposedly random data.
7. **Extension Development:**
    - The Java codebase of Burp Suite supports the development of extensions to enhance the framework's functionality. Extensions can be written in Java, Python (using the Java Jython interpreter), or Ruby (using the Java JRuby interpreter).
8. **Extender Module and BApp Store:**
    - The Burp Suite Extender module facilitates the loading of extensions into the framework. The BApp Store, or marketplace, allows users to download third-party modules. Some extensions may require a professional license, but many are available for Burp Community.
9. **Example Extension - Logger++:**
    - An example is given with the Logger++ module, which extends the built-in logging functionality of Burp Suite. This highlights the extensibility and versatility of the framework.

In summary, Burp Suite Community Edition, despite its limitations compared to the Professional edition, provides a robust set of tools crucial for web application testing. The passage also emphasizes the extensibility of Burp Suite through custom extensions, showcasing its adaptability to varying testing needs.

## Installation

This guide provides instructions on installing Burp Suite on various platforms, catering to users involved in web or mobile application assessments, penetration testing, bug bounty hunting, and web app development. Here's a breakdown of the key steps:

1. **Downloads:**
    - Users can download the latest version of Burp Suite by visiting the download page on the official PortSwigger website. For those using Kali Linux, Burp Suite is pre-installed. If missing, it can be easily installed from the Kali apt repositories. For other operating systems (Linux, macOS, and Windows), dedicated installers for Burp Suite Community and Burp Suite Professional are available on the Burp Suite downloads page.

![[99 - Anexos/GDS Defence/attachments/1985d4f6-050c-49fe-a784-10ee57437f72/Untitled.png]]

1. **Installation:**
    - The installation process varies based on the operating system.
        - On Windows, users can run the executable file.
        - On Linux, the installation can be performed by executing the script from the terminal, either with or without sudo. Not using sudo installs Burp Suite in the home directory at ~/BurpSuiteCommunity/BurpSuiteCommunity and doesn't add it to the PATH.
2. **Installation Wizard:**
    - The installation wizard provides clear instructions, and users are generally safe to accept the default settings. However, it is always recommended to review the installer carefully for any specific configuration requirements.
3. **Launching the Application:**
    - Once Burp Suite is successfully installed, users can launch the application. The next task is set to explore the initial setup and configuration.

The guide also notes that if users are using the AttackBox, Burp Suite is already pre-installed, eliminating the need to follow these installation steps.

This step-by-step guide ensures that users can efficiently install Burp Suite on their preferred platforms, allowing them to leverage its features for various purposes, from security assessments to debugging web app development features.

## The Dashboard

This set of instructions provides a walkthrough of launching and getting started with Burp Suite Community Edition in the AttackBox environment. Here's a summary of the key steps:

1. **Using the Pre-installed Burp Suite in AttackBox:**
    - Users can utilize the pre-installed Burp Suite Community Edition in the AttackBox. To launch the AttackBox, they need to click the "Start AttackBox" button at the top of the page.
2. **Initial Setup in Burp Suite:**
    - After launching Burp Suite and accepting the terms and conditions, users are prompted to select a project type. In Burp Suite Community, options are limited, and users can simply click "Next" to proceed.
3. **Configuration Settings:**
    - The next window allows users to choose the configuration for Burp Suite. Generally, it is recommended to keep the default settings, suitable for most situations. Users can click "Start Burp" to open the main Burp Suite interface.
4. **Training Materials:**
    - Upon opening Burp Suite for the first time, users might encounter a screen with training options. It is highly recommended to go through these training materials when time allows.
5. **Burp Dashboard Overview:**
    - The Burp Dashboard is divided into four quadrants: Tasks, Event log, Issue Activity, and Advisory.
        - Tasks: Allows users to define background tasks that Burp Suite will perform while using the application. In the Community edition, the default “Live Passive Crawl” task is sufficient.
        - Event log: Provides information about actions performed by Burp Suite and details about connections made through Burp.
        - Issue Activity: Specific to Burp Suite Professional, displays vulnerabilities identified by the automated scanner, ranked by severity.
        - Advisory: Provides detailed information about identified vulnerabilities, including references and suggested remediations. May not show any vulnerabilities in Burp Suite Community.
    
    ![[99 - Anexos/GDS Defence/attachments/f208e7e2-a909-44c7-9066-c3c1c9d29c36/Untitled.png]]
    
6. **Help Icons:**
    - Throughout Burp Suite, users will notice question mark icons. Clicking on these icons opens a new window with helpful information specific to that section, offering assistance and clarification on features.
7. **Exploring Tabs and Functionalities:**
    - By exploring the different tabs and functionalities of Burp Suite, users will gradually become familiar with its capabilities.

![[99 - Anexos/GDS Defence/attachments/a0c71bc8-05aa-4b5f-8619-9d7b644aaefa/Untitled.png]]

This step-by-step guide aims to assist users in seamlessly launching Burp Suite in the AttackBox environment and navigating its interface, providing essential tips for effective usage.

## Navigation

This passage provides guidance on navigating Burp Suite's interface, highlighting the default navigation structure and options available for users. Here's a breakdown of the key points:

1. **Module Selection:**
    - The top row of the menu bar displays the available modules in Burp Suite. Users can click on each module to switch between them. For example, the image shows the Burp Proxy module being selected.

![[99 - Anexos/GDS Defence/attachments/d7c924b4-3410-4021-8274-0ccfd96a4242/Untitled.png]]

1. **Sub-Tabs:**
    - If a selected module has multiple sub-tabs, they can be accessed through the second menu bar directly below the main menu bar. Sub-tabs typically contain module-specific settings and options. The example in the image showcases the Proxy Intercept sub-tab within the Burp Proxy module.
2. **Detaching Tabs:**
    - Users have the option to view multiple tabs separately by detaching them into separate windows. This can be done by going to the Window option in the application menu above the Module Selection bar, choosing the "Detach" option, and the selected tab will open in a separate window. Detached tabs can be reattached using the same method.

![[99 - Anexos/GDS Defence/attachments/86e9c3d2-ff3e-447a-b621-a505839e1c18/Untitled.png]]

1. **Keyboard Shortcuts:**
    - Burp Suite provides keyboard shortcuts for quick navigation to key tabs. The passage doesn't explicitly list the shortcuts, but it mentions that default shortcuts are available.

Overall, this information guides users on how to navigate Burp Suite efficiently, emphasizing the use of modules, sub-tabs, and additional options like detaching tabs for a customized working environment. The inclusion of keyboard shortcuts adds an extra layer of convenience for users familiar with quick key commands.

| Shortcut | Tab |
| --- | --- |
| `Ctrl + Shift + D` | Dashboard |
| `Ctrl + Shift + T` | Target tab |
| `Ctrl + Shift + P` | Proxy tab |
| `Ctrl + Shift + I` | Intruder tab |
| `Ctrl + Shift + R` | Repeater tab |

## Options

This passage provides an overview of the two types of settings in Burp Suite—Global Settings (User settings) and Project Settings—and guides users on accessing and navigating the settings window. Here's a summary of the key information:

1. **Global Settings (User Settings):**
    - These settings affect the entire Burp Suite installation and are applied every time the application is started. They provide a baseline configuration for the Burp Suite environment.
2. **Project Settings:**
    - These settings are specific to the current project and apply only during the session. However, it's emphasized that Burp Suite Community Edition does not support saving projects, so any project-specific options will be lost when Burp is closed.

![[99 - Anexos/GDS Defence/attachments/d024d573-b57d-4947-b2af-de93d3a181b1/Untitled.png]]

1. **Accessing Settings:**
    - Users can access the settings by clicking on the "Settings" button in the top navigation bar. This action opens a separate settings window.
2. **Settings Window:**
    - The settings window features a menu on the left-hand side, allowing users to switch between different types of settings. These include Search, Type filter (User and Project options), User settings (affecting the entire installation), Project settings (specific to the current project), and Categories (selecting settings by category).

![[99 - Anexos/GDS Defence/attachments/380cc6dc-5a90-4a7e-ae6a-a102b8488c78/Untitled.png]]

1. **Search Feature:**
    - The settings window includes a search feature, enabling users to search for specific settings using keywords. This feature enhances the efficiency of finding relevant configurations.
2. **Tool-Specific Shortcuts:**
    - Many tools within Burp Suite provide shortcuts to specific categories of settings. For example, the Proxy module includes a Proxy settings button that opens the settings window directly to the relevant proxy section.

![[99 - Anexos/GDS Defence/attachments/241a5a27-9e8d-487f-8beb-aa83b9f1c529/Untitled.png]]

1. **Recommendation for Familiarization:**
    - Users are encouraged to familiarize themselves with the range of configurable options in Burp Suite before proceeding with exercises related to configuring Burp Suite settings.

This information provides users with a foundational understanding of Burp Suite's settings structure and navigation, setting the stage for further exploration and configuration based on their specific needs.

## Introduction to the Burp Proxy

This passage provides an overview of the Burp Proxy tool within Burp Suite, emphasizing its fundamental role in capturing and manipulating requests and responses between the user and the target web server. Here are the key points to understand:

1. **Intercepting Requests:**
    - Requests made through the Burp Proxy are intercepted, holding them back from reaching the target server. These intercepted requests can be further manipulated, forwarded, dropped, edited, or sent to other Burp modules. Users can disable intercept by clicking the "Intercept is on" button.

![[99 - Anexos/GDS Defence/attachments/1d57e124-ac1e-4cf0-a91e-f17f7a98bc23/Untitled.png]]

1. **Taking Control:**
    - Intercepting requests empowers testers to gain complete control over web traffic, making it a valuable tool for testing web applications.
2. **Capture and Logging:**
    - Burp Suite captures and logs requests made through the proxy by default, even when interception is turned off. This logging functionality is useful for later analysis and review of prior requests.
3. **WebSocket Support:**
    - Burp Suite captures and logs WebSocket communication, providing additional assistance when analyzing web applications.
4. **Logs and History:**
    - Captured requests can be viewed in the HTTP history and WebSockets history sub-tabs, facilitating retrospective analysis and enabling the sending of requests to other Burp modules as needed.

![[99 - Anexos/GDS Defence/attachments/02697704-a8f9-498d-8146-b4751294900c/Untitled.png]]

1. **Proxy Settings:**
    - Proxy-specific options can be accessed by clicking the Proxy settings button. These options provide extensive control over the Proxy’s behavior and functionality. Familiarizing oneself with these options is crucial for optimizing Burp Proxy usage.
2. **Notable Features in Proxy Settings:**
    - **Response Interception:** The proxy does not intercept server responses by default, unless explicitly requested on a per-request basis. The "Intercept responses based on the following rules" checkbox, along with defined rules, allows for more flexible response interception.
    
    ![[99 - Anexos/GDS Defence/attachments/637fc32c-510b-48d7-bc40-92c97ff16588/Untitled.png]]
    
    - **Match and Replace:** The "Match and Replace" section in Proxy settings enables the use of regular expressions (regex) to modify incoming and outgoing requests, facilitating dynamic changes such as modifying the user agent or manipulating cookies.
3. **Exploration and Experimentation:**
    - Users are encouraged to take the time to explore and experiment with the Proxy options to enhance their understanding and proficiency with the tool.

This information provides users with a comprehensive understanding of Burp Proxy's capabilities, features, and the importance of effective utilization in the testing and analysis of web applications.

## Connecting through the Proxy (FoxyProxy)

This set of instructions guides users through the process of configuring the Burp Suite Proxy using the FoxyProxy extension in Firefox. Here's a summary of the steps:

1. **Install FoxyProxy:**
    - Download and install the FoxyProxy Basic extension. FoxyProxy is already installed on the AttackBox.
2. **Access FoxyProxy Options:**
    - Once installed, a button appears at the top right of the Firefox browser. Click on the FoxyProxy button to access the FoxyProxy options pop-up.
    
    ![[99 - Anexos/GDS Defence/attachments/bec095f3-f22a-4e06-918f-a07c7b80d84d/Untitled.png]]
    
3. **Create Burp Proxy Configuration:**
    - In the FoxyProxy options pop-up, click the Options button. This opens a new browser tab with FoxyProxy configurations. Click the Add button to create a new proxy configuration.
    
    ![[99 - Anexos/GDS Defence/attachments/afc3d004-f0c2-4528-b6a1-93ea5d49c5be/Untitled.png]]
    
4. **Add Proxy Details:**
    - Fill in the following values on the "Add Proxy" page:
        - Title: Burp (or any preferred name)
        - Proxy IP: 127.0.0.1
        - Port: 8080
    
    ![[99 - Anexos/GDS Defence/attachments/1985b0fb-1e8d-450d-ad42-ec2de5381e78/Untitled.png]]
    
5. **Save Configuration:**
    - Click Save to save the Burp Proxy configuration.
6. **Activate Proxy Configuration:**
    - Click on the FoxyProxy icon at the top-right of the Firefox browser and select the Burp configuration. This redirects browser traffic through 127.0.0.1:8080. Ensure Burp Suite is running for the browser to make requests with this configuration.

![[99 - Anexos/GDS Defence/attachments/61fb48f7-9624-4438-aea6-b1df63ac13f4/Untitled.png]]

1. **Enable Proxy Intercept in Burp Suite:**
    - Switch to Burp Suite and ensure that Intercept is turned on in the Proxy tab.

![[99 - Anexos/GDS Defence/attachments/69bf9745-6807-417a-baab-8f8f29f58008/Untitled.png]]

1. **Test the Proxy:**
    - Open Firefox and try accessing a website, such as the homepage for http://MACHINE_IP/. The browser will hang, and the proxy will populate with the HTTP request, indicating a successful interception.
2. **Additional Notes:**
    - When the proxy configuration is active and intercept is switched on in Burp Suite, the browser will hang whenever a request is made.
    - Be cautious not to leave the intercept switched on unintentionally, as it can prevent the browser from making any requests.
    - Right-clicking on a request in Burp Suite allows various actions, such as forwarding, dropping, sending to other tools, or selecting options from the right-click menu.

These details are essential for users beginning to use the Burp Suite Proxy for web application testing and analysis.

## Site Map and Issue Definitions

The Target tab in Burp Suite provides several sub-tabs with distinct functionalities:

1. **Site map:**
    - The site map sub-tab allows users to map out web applications in a tree structure. Each page visited while the proxy is active is displayed in the site map. This feature automates site mapping by capturing pages as users browse the web application.
    - In Burp Suite Professional, the site map can be used for automated crawling of the target, exploring links between pages, and mapping out the site extensively. Even in Burp Suite Community, it serves as a valuable tool during initial enumeration, particularly for mapping out APIs. API endpoints accessed by the web application are captured in the site map.
2. **Issue definitions:**
    - While Burp Suite Community lacks the full vulnerability scanning functionality of Burp Suite Professional, it still provides access to a list of vulnerabilities that the scanner looks for. The Issue definitions section presents an extensive list of web vulnerabilities, complete with descriptions and references. This resource is useful for referencing vulnerabilities in reports or describing identified vulnerabilities during manual testing.
3. **Scope settings:**
    - The scope settings allow users to control the target scope in Burp Suite. It enables the inclusion or exclusion of specific domains/IPs to define the testing scope. Managing the scope helps focus on specific web applications and avoids capturing unnecessary traffic.

In summary, the Target tab goes beyond scoping and includes features for mapping out web applications, fine-tuning target scopes, and accessing a comprehensive list of web vulnerabilities for reference.

The challenge instructs users to explore the site on http://MACHINE_IP/, visit linked pages on the homepage, and check the site map. One endpoint in the site map should stand out as unusual. The user is then prompted to visit this unusual endpoint in the browser or use the "Response" section of the site map entry for that endpoint.

## The Burp Suite Browser

In simpler terms, Burp Suite provides its own built-in browser, a Chromium-based browser, which is already configured to work with the proxy without needing any additional setup like the regular web browser.

To open the Burp Browser, click on the "Open Browser" button in the proxy tab. This action will launch a Chromium window, and any requests made in this browser will automatically pass through the Burp Suite proxy.

![[99 - Anexos/GDS Defence/attachments/49fc2557-7835-461c-bb20-dc6f1b9602e2/Untitled.png]]

It's important to note that there are various settings related to the Burp Browser in the project options and user options settings. Users are encouraged to explore and customize these settings as needed.

However, if you encounter an error preventing the Burp Browser from starting on Linux when running Burp Suite as the root user (as is the case with the AttackBox), there are two simple solutions:

1. **Smart option:**
    - Create a new user and run Burp Suite under a low-privilege account. This allows the Burp Browser to run without issues.
2. **Easy option:**
    - Go to Settings -> Tools -> Burp's browser and check the "Allow Burp's browser to run without a sandbox" option. Enabling this option allows the browser to start without a sandbox. However, it's important to exercise caution, as enabling this option could potentially compromise the browser's security. This option is disabled by default for security reasons, so use it responsibly. In the training environment of the AttackBox, this might not be a significant issue, but it's crucial to be cautious.

## Scoping and Targeting

In simpler terms, scoping in Burp Suite is like setting boundaries for what web applications you want to focus on during testing. It allows you to capture and log only the traffic related to specific web applications, making it more manageable and focused.

Here's how you can set up scoping in Burp Suite:

1. **Add Target to Scope:**
    - Go to the Target tab in Burp Suite.
    - Right-click on your target (web application) from the list on the left.
    - Select "Add To Scope."
    - Burp will prompt you to choose whether you want to stop logging anything that is not in scope. In most cases, you want to select "yes."
    
    ![[99 - Anexos/GDS Defence/attachments/7df782b5-919d-4a88-a1ce-13941c4eadd7/Untitled.png]]
    
2. **Check Scope Settings:**
    - Switch to the Scope settings sub-tab within the Target tab.
    - Here, you can control your target scope by including or excluding domains/IPs.
3. **Proxy Settings - Ignore Out-of-Scope Traffic:**
    - Go to the Proxy settings sub-tab.
    - Select "And URL Is in target scope" from the "Intercept Client Requests" section.

![[99 - Anexos/GDS Defence/attachments/689d967b-b0f0-45d3-929e-72a2aece9de6/Untitled.png]]

Enabling this option ensures that the Burp Proxy will ignore any traffic that is not within the defined scope. This results in a cleaner and more focused view of traffic in Burp Suite.

In summary, scoping helps you filter and focus on specific web applications during testing, making it easier to manage and analyze the captured traffic.

## Proxying HTTPS

To summarize, if you encounter certificate errors when accessing TLS-enabled sites through the Burp Suite Proxy, you can follow these steps to manually add the PortSwigger CA certificate to your browser's list of trusted certificate authorities:

![[99 - Anexos/GDS Defence/attachments/2166583b-4a18-4130-818f-20bc843c2dfa/Untitled.png]]

1. **Download the CA Certificate:**
    - With the Burp Proxy activated, navigate to [http://burp/cert](http://burp/cert).
    - Download the file called **`cacert.der`** and save it on your machine.
2. **Access Firefox Certificate Settings:**
    - Open Firefox and type **`about:preferences`** into the URL bar.
    - Press Enter to go to the Firefox settings page.
    - Search the page for "certificates" and click on the "View Certificates" button.

![[99 - Anexos/GDS Defence/attachments/556aa767-9a7e-48d8-b2e9-696790b42f3b/Untitled.png]]

1. **Import the CA Certificate:**
    - In the Certificate Manager window, click on the "Import" button.
    - Select the **`cacert.der`** file that you downloaded.
2. **Set Trust for the CA Certificate:**
    - In the subsequent window, check the box that says "Trust this CA to identify websites."
    - Click "OK" to complete the process.
    
    ![[99 - Anexos/GDS Defence/attachments/bc00372e-960e-4d2b-877b-44edd7ca4047/Untitled.png]]
    

By following these steps, you add the PortSwigger CA certificate to your browser's trusted certificate authorities. This ensures that your browser trusts the certificate presented by Burp Suite, allowing you to securely communicate with TLS-enabled websites through the Burp Suite Proxy.

## Example Attack

This exercise involves testing for Cross-Site Scripting (XSS) on a support form. Here's a step-by-step walkthrough:

1. Start by navigating to the support form at http://MACHINE_IP/ticket/.
2. Try entering the following payload into the "Contact Email" field:

![[99 - Anexos/GDS Defence/attachments/680833d4-2537-416d-b08e-859fa25b4c5a/Untitled.png]]

```html
<script>alert("Succ3ssful XSS")</script>
```

Notice that there is a client-side filter preventing the entry of special characters.

1. Activate your Burp Proxy and ensure interception is on.
2. Enter legitimate data into the support form, for example:
    - Email: "pentester@example.thm"
    - Query: "Test Attack"
    
    ![[99 - Anexos/GDS Defence/attachments/8914a6bb-c4b2-4c90-bf21-573b108a3ca5/Untitled.png]]
    
3. Submit the form, and the request should be intercepted by the Burp Proxy.
4. In the proxy, change the email field to the XSS payload:
    
    ```html
    <script>alert("Succ3ssful XSS")</script>
    ```
    
    Select the payload, and URL encode it using the Ctrl + U shortcut.
    
5. Press the "Forward" button to send the modified request.
6. You should observe an alert box from the site, indicating a successful XSS attack.

![[99 - Anexos/GDS Defence/attachments/08227db1-f3f2-43d3-9d53-85d8fc78ed81/Untitled.png]]

This exercise demonstrates how to bypass a client-side filter and execute a simple XSS payload on a web application. It's crucial to understand and mitigate such vulnerabilities to enhance the security of web applications.

![[99 - Anexos/GDS Defence/attachments/b2cee5f2-3294-4692-b6df-428f88198556/Untitled.png]]

## Conclusion

If you have any more questions or if there's anything else I can help you with, feel free to ask. Good luck with your continued exploration of web and mobile application penetration testing!
