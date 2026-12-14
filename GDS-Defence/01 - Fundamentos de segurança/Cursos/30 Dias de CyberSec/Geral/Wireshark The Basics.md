---
tipo: curso
notion_id: 1c3b843c69aa810f8917d5b30c5a2cde
fonte_url: https://app.notion.com/p/1c3b843c69aa810f8917d5b30c5a2cde
titulo_original: 'Wireshark: The Basics'
caminho_original:
- GDS Defence
- Cursos
- 30 Dias de CyberSec
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.296Z'
tags:
- area/fundamentos-de-seguranca
- tipo/curso
- origem/gds-defence
- tecnologia/wireshark
- tema/operacoes-de-soc
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/30 Dias de CyberSec/Wireshark The Basics 1c3b843c69aa810f8917d5b30c5a2cde.md
cobertura_conteudo: completa
responsavel: gds_area_01
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa81aea9cde7022c85e6ac
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81aea9cde7022c85e6ac
caminhos_notion_associados:
- GDS Defence / Cursos
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: 30 Dias de CyberSec
modulo: Geral
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Wireshark The Basics

[[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec#Geral|30 Dias de CyberSec]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

## Introduction

Wireshark is a tool for analyzing network packets, available as open-source software that works across various platforms. This tool allows users to capture and inspect live network traffic as well as analyze saved packet captures (PCAP files). Wireshark is widely recognized as a powerful packet analysis tool, offering valuable insights into network communications.

## Tool Overview

Wireshark stands out as a highly powerful traffic analysis tool, offering various applications, including:

1. **Detecting and Troubleshooting Network Issues:**
    - Identifying points of network load failure.
    - Investigating congestion problems.
2. **Detecting Security Anomalies:**
    - Uncovering rogue hosts on the network.
    - Identifying abnormal port usage.
    - Analyzing suspicious traffic patterns.
3. **Investigating Protocol Details:**
    - Learning about response codes.
    - Examining payload data.

It's important to note that Wireshark serves as a tool for packet discovery and in-depth investigation; however, it does not function as an Intrusion Detection System (IDS). Wireshark reads packets without modifying them, and the effectiveness in detecting anomalies or network issues heavily relies on the analyst's knowledge and investigative skills.

**GUI and Data:**
Upon opening Wireshark's graphical user interface (GUI), users are presented with a unified page that facilitates thorough traffic investigation. The interface comprises five prominent sections, providing a comprehensive view for users to delve into traffic analysis.

| **Toolbar** | The main toolbar contains multiple menus and shortcuts for packet sniffing and processing, including filtering, sorting, summarising, exporting and merging. |
| --- | --- |
| **Display Filter Bar** | The main query and filtering section. |
| **Recent Files** | List of the recently investigated files. You can recall listed files with a double-click. |
| **Capture Filter and Interfaces** | Capture filters and available sniffing points (network interfaces).  The network interface is the connection point between a computer and a network. The software connection (e.g., lo, eth0 and ens33) enables networking hardware. |
| **Status Bar** | Tool status, profile and numeric packet information. |

The below picture shows Wireshark's main window. The sections explained in the table are highlighted. Now open the Wireshark and go through the walkthrough.

![[99 - Anexos/GDS Defence/attachments/72c5af51-a33a-4af9-b2c1-655faa6682c7/Untitled.png]]

The image above displays the initial interface of Wireshark, appearing empty with the only visible information being the recently processed "http1.cap" file. To explore Wireshark's detailed packet presentation, let's load this file. It's worth mentioning that you can employ various methods to load a file, such as using the "File" menu, dragging and dropping the file, or simply double-clicking on the file. Wireshark provides flexibility in how users can initiate the loading of a pcap file.

![[99 - Anexos/GDS Defence/attachments/316049f4-c930-4830-af07-92c014c5935a/Untitled.png]]

Now, we can see the processed filename, detailed number of packets and packet details. Packet details are shown in three different panes, which allow us to discover them in different formats.

| Packet List Pane | Summary of each packet (source and destination addresses, protocol, and packet info). You can click on the list to choose a packet for further investigation. Once you select a packet, the details will appear in the other panels. |
| --- | --- |
| Packet Details Pane | Detailed protocol breakdown of the selected packet. |
| Packet Bytes Pane | Hex and decoded ASCII representation of the selected packet. It highlights the packet field depending on the clicked section in the details pane. |

**Colouring Packets**

Wireshark employs packet colouring to quickly highlight different conditions and protocols, aiding in the identification of anomalies and specific protocols within captures. The default colouring helps users easily discern information during analysis. Custom colour rules can be created using display filters to highlight events of interest, and this will be further explored in the next section. For now, let's focus on the default settings and understand how to view and utilize the represented data details.

Wireshark provides two types of packet colouring methods: temporary rules, applicable only during a program session, and permanent rules, saved in the preference file (profile) for use in subsequent sessions. You can create permanent colouring rules through the "right-click menu" or "View --> Coloring Rules" menu. The "Colourise Packet List" menu allows activation and deactivation of colouring rules. Temporary packet colouring is achieved using the "right-click menu" or "View --> Conversation Filter" menu, which will be covered in TASK-5.

The default permanent colouring is shown below.

![[99 - Anexos/GDS Defence/attachments/2836066e-d1a9-4914-be0c-d784c5d1a3d7/Untitled.png]]

To start capturing network traffic in Wireshark, I simply click the blue "shark button." This action initiates the sniffing process, allowing me to observe and analyze the packets. If I want to pause the packet capture, I click the red button, and to resume, I hit the green button. The status bar at the bottom of the interface provides real-time information, including the interface being used for sniffing and the current count of collected packets. This user-friendly interface gives me control over the packet capture process, making it easy to manage and analyze network activity.

![[99 - Anexos/GDS Defence/attachments/6bb3bbef-de33-4794-be68-49adf2571887/Untitled.png]]

**Merge PCAP Files**

Combining two pcap files into a single file in Wireshark is a straightforward process. I navigate to the "File" menu and select "Merge." Then, I choose the second pcap file that I want to merge with the currently processed one. Wireshark conveniently displays the total number of packets in the selected file. After clicking "open," it seamlessly merges the existing pcap file with the chosen one, creating a new pcap file. It's important to remember to save the "merged" pcap file before proceeding with any further analysis or investigation. This feature allows for the consolidation of packet capture data for more comprehensive examination.

![[99 - Anexos/GDS Defence/attachments/edc018d5-b20d-43a3-a812-9ddb01e8fc38/Untitled.png]]

It's essential to have insights into file details, particularly when dealing with multiple pcap files. In Wireshark, accessing this information is straightforward. I navigate to "Statistics" and select "Capture File Properties." Alternatively, I can click on the pcap icon located at the bottom left of the window. This reveals valuable details about the file, including its hash, capture time, comments, interface, and statistics. Having this information readily available aids in file identification, classification, and prioritization, streamlining the analysis process, especially when working with a variety of captured data.

![[99 - Anexos/GDS Defence/attachments/44a3efb0-dd26-4147-a3f0-dc4ab15eb16f/Untitled.png]]

## Packet Dissection

Packet dissection, also referred to as protocol dissection, involves scrutinizing the details of packets by decoding the available protocols and fields. Wireshark, a powerful network packet analyzer, supports an extensive list of protocols for dissection. Additionally, users have the flexibility to create their own dissection scripts. Understanding how Wireshark utilizes the OSI (Open Systems Interconnection) model's layers to deconstruct packets is crucial for effective analysis. Familiarity with the OSI model and its functioning is assumed in this section. If you need more information on dissection.

To inspect the details of a packet in Wireshark, simply clicked on the desired packet in the packet list pane. Alternatively, a double-click will open the details in a new window. Packets are composed of 5 to 7 layers, aligning with the OSI model. Let's delve into the details of each layer using an HTTP packet from a sample capture. The image below illustrates the examination of packet number 27.

![[99 - Anexos/GDS Defence/attachments/b9617e6a-ddb7-4db6-a033-90fd9b9ba9e2/Untitled.png]]

Each time you click a detail, it will highlight the corresponding part in the packet bytes pane.

![[99 - Anexos/GDS Defence/attachments/96d44f64-e37e-457f-9d3d-3a705af80e60/Untitled.png]]

Let's have a closer view of the details pane.

![[99 - Anexos/GDS Defence/attachments/8a6f47b2-cfd8-4fc7-9a94-39edebae2249/Untitled.png]]

The packet details reveal seven distinct layers: frame/packet, source [MAC], source [IP], protocol, protocol errors, application protocol, and application data. Let's delve into each layer for a more detailed understanding.

**The Frame (Layer 1):** This will show you what frame/packet you are looking at and details specific to the Physical layer of the OSI model.

![[99 - Anexos/GDS Defence/attachments/c2956272-04d5-4277-8133-cbeae3fbc8cd/Untitled.png]]

**Source [MAC] (Layer 2):** This will show you the source and destination MAC Addresses; from the Data Link layer of the OSI model.

![[99 - Anexos/GDS Defence/attachments/acc59322-f7d3-43a7-a9f9-e36112baedd1/Untitled.png]]

**Source [IP] (Layer 3):** This will show you the source and destination IPv4 Addresses; from the Network layer of the OSI model.

![[99 - Anexos/GDS Defence/attachments/76e9fd56-3b0f-4712-9822-8e42a99e26e0/Untitled.png]]

**Protocol (Layer 4):** This will show you details of the protocol used (UDP/TCP) and source and destination ports; from the Transport layer of the OSI model.

![[99 - Anexos/GDS Defence/attachments/723a39ab-fc21-43ca-94eb-085f31b3bff8/Untitled.png]]

**Protocol Errors:** This continuation of the 4th layer shows specific segments from TCP that needed to be reassembled.

![[99 - Anexos/GDS Defence/attachments/6195e67f-f0fa-4eca-86f4-bddbc21a5a22/Untitled.png]]

**Application Protocol (Layer 5):** This will show details specific to the protocol used, such as HTTP, FTP,  and SMB. From the Application layer of the OSI model.

![[99 - Anexos/GDS Defence/attachments/efedaa6a-e1e8-4ce9-a3a8-7a897db95713/Untitled.png]]

**Application Data:** This extension of the 5th layer can show the application-specific data.

![[99 - Anexos/GDS Defence/attachments/27c52e07-90bc-4d95-8a51-da1152b18959/Untitled.png]]

Now that we understand what a general packet is composed of, let's look at various application protocols and their specific details.

## Packet Navigation

**Packet Numbers**

Wireshark enumerates and assigns a unique number to each investigated packet, facilitating the analysis process for large captures and providing an efficient way to reference specific events.

![[99 - Anexos/GDS Defence/attachments/fc9695b0-4288-473a-991f-fb3c1a41516a/Untitled.png]]

**Go to Packet**

The packet numbers in Wireshark serve not only to count the total number of packets or facilitate the identification of specific packets but also provide in-frame packet tracking. This feature allows users to navigate between packets in both upward and downward directions. Utilizing the "Go" menu and toolbar, users can easily access specific packets and track the next packet within a particular part of the conversation.

![[99 - Anexos/GDS Defence/attachments/8f95f524-efdb-4283-ba1b-7a1d9594ee73/Untitled.png]]

**Find Packets**

In addition to navigating packets by their numbers, Wireshark offers the capability to find packets based on their content. The "Edit --> Find Packet" menu allows users to search within the packets for specific events of interest, aiding analysts and administrators in identifying intrusion patterns or failure traces.

When using the packet finding feature, it's essential to consider two key points. First, understand the input type, as the functionality supports four types: Display filter, Hex, String, and Regex. String and regex searches are commonly used, and users can set the case sensitivity of the search by adjusting the radio button.

Second, choose the search field wisely. Searches can be conducted in three panes: packet list, packet details, and packet bytes. Having a clear understanding of the available information in each pane is crucial to finding the desired event. For instance, if the search is focused on information in the packet details pane, attempting the search in the packet list pane won't yield results, even if the information exists.

![[99 - Anexos/GDS Defence/attachments/9aa97b0d-6646-4a33-bed0-f0bb4d0daf9a/Untitled.png]]

**Mark Packets**

Packet marking is a valuable functionality for analysts, enabling them to identify and flag specific packets for further investigation. This feature assists analysts in highlighting events of interest or exporting particular packets from the capture. Packet marking can be done using either the "Edit" menu or the "right-click" menu.

Marked packets are displayed in black, regardless of the original color representing the connection type. It's important to note that marked packet information is reset at the end of each file session, meaning that marked packets will be lost after closing the capture file.

![[99 - Anexos/GDS Defence/attachments/21e23ef1-8efe-455c-bf7d-4bd102e58f5f/Untitled.png]]

**Packet Comments**

Packet commenting is another valuable feature for analysts, allowing them to add comments to specific packets for enhanced investigation. These comments serve as reminders or pointers to important or suspicious points for other analysts working on different layers. Unlike packet marking, comments persist within the capture file until the operator decides to remove them.

![[99 - Anexos/GDS Defence/attachments/8e0054b4-9643-4573-bfcb-797b76d3ae78/Untitled.png]]

**Export Packets**

Exporting packets is a crucial functionality when dealing with large capture files containing thousands of packets. Since Wireshark is not an Intrusion Detection System (IDS), analysts often need to extract specific packets from the file to delve deeper into resolving an incident. This feature enables analysts to selectively share only the suspicious packets within the determined scope, excluding redundant information from the analysis process. The "File" menu provides options for exporting packets in Wireshark.

![[99 - Anexos/GDS Defence/attachments/c02919a1-3122-4cfb-8e9b-5de6b8dcb8aa/Untitled.png]]

**Export Objects (Files)**

Wireshark offers the capability to extract files that have been transferred over the network. This is a crucial functionality for security analysts, allowing them to identify shared files and preserve them for in-depth investigation. The "Export Objects" feature in Wireshark is specifically available for selected protocol streams, including DICOM, HTTP, IMF, SMB, and TFTP. It enables analysts to extract and save files exchanged within these protocols for further analysis.

![[99 - Anexos/GDS Defence/attachments/cd3893e8-af6d-46b6-a972-d8edddad68a3/Untitled.png]]

**Time Display Format**

Wireshark displays captured packets in the order they are captured, and exploring the default flow might not always be the most effective approach. By default, Wireshark presents the time in "Seconds Since Beginning of Capture." However, for a clearer view, it is common to use the UTC Time Display Format. Analysts can adjust the time display format by navigating to the "View --> Time Display Format" menu in Wireshark. This allows them to choose a time display format that suits their analysis preferences and requirements.

![[99 - Anexos/GDS Defence/attachments/70c024e4-c703-43e4-8856-17ef87614dc0/Untitled.png]]

![[99 - Anexos/GDS Defence/attachments/5c86c865-321f-45c5-802d-84574061de2f/Untitled.png]]

**Expert Info**

Wireshark includes a feature to identify specific states of protocols, aiding analysts in quickly identifying potential anomalies and issues. It's important to note that these detections are suggestions, and there is a possibility of false positives or negatives. The "Expert Info" feature categorizes information into three different severities, offering details based on the detected states. The table below provides an overview of these categories:

| **Severity Level** | **Description** |
| --- | --- |
| Note | Additional information or suggestions |
| Warning | Indicates potential issues or anomalies |
| Error | Highlights critical problems or errors |

Analysts can use this information to gain insights into the health and behavior of protocols within the captured traffic.

| **Severity** | **Colour** | **Info** |
| --- | --- | --- |
| **Chat** | **Blue** | Information on usual workflow. |
| **Note** | **Cyan** | Notable events like application error codes. |
| **Warn** | **Yellow** | Warnings like unusual error codes or problem statements. |
| **Error** | **Red** | Problems like malformed packets. |

Frequently encountered information groups are listed in the table below. You can refer to Wireshark's official documentation for more information on the expert information entries.

| **Group** | **Info** | **Group** | **Info** |
| --- | --- | --- | --- |
| **Checksum** | Checksum errors. | **Deprecated** | Deprecated protocol usage. |
| **Comment** | Packet comment detection. | **Malformed** | Malformed packet detection. |

To access all available information entries related to expert information, you can utilize the "lower left bottom section" in the status bar or navigate to the "Analyze --> Expert Information" menu. This will open a dialogue box displaying details such as packet number, summary, group protocol, and total occurrence for each entry. Examining expert information entries can provide valuable insights into the detected states and potential issues within the captured network traffic.

![[99 - Anexos/GDS Defence/attachments/1095d5e0-81e3-4dbb-a7b0-f0ae81c5c4cb/Untitled.png]]

## Packet Filtering

**Packet Filtering**

Wireshark features a robust filter engine that empowers analysts to refine their focus on specific network events. There are two primary types of filters in Wireshark: capture filters and display filters. Capture filters are employed to "capture" only the packets that meet the specified criteria during the packet capture process. On the other hand, display filters are used to "view" packets that match the specified criteria from the captured data. While advanced usage and differences between these filters will be explored in the next section, let's concentrate on the basic application of display filters, which is beneficial for analysts.

Filters are essentially specific queries tailored for the protocols documented in Wireshark's official protocol reference. There are two main methods for filtering traffic and reducing noise from a capture file: utilizing queries and employing the right-click menu. Wireshark, with its powerful graphical user interface (GUI), follows a simple principle for analysts who prefer not to write queries for basic tasks: "If you can click on it, you can filter and copy it."

**Apply as Filter**

This is the most straightforward method of filtering traffic. While examining a capture file, analysts can click on the field they wish to filter and use the "right-click menu" or navigate to "Analyse --> Apply as Filter" to filter based on the specific value. Once the filter is applied, Wireshark generates the necessary filter query, applies it, displays the selected packets according to the chosen criteria, and hides the unselected packets from the packet list pane. The status bar always indicates the total and displayed packet counts.

![[99 - Anexos/GDS Defence/attachments/44bb2471-f592-4986-8ac0-e5071b2c3063/Untitled.png]]

While the "Apply as Filter" option allows you to filter based on a single entity within a packet, the "Conversation Filter" option is useful for investigating a specific packet and all associated packets by focusing on IP addresses and port numbers. This option enables you to view only the relevant packets and hide the rest, making it easier to analyze related network traffic. You can access this feature through the "right-click menu" or by navigating to "Analyse --> Conversation Filter.”

![[99 - Anexos/GDS Defence/attachments/225f090b-e780-4e99-9ddd-9558fc434dad/Untitled.png]]

**Colourise Conversation**

Similar to the "Conversation Filter," the "Colourise Conversation" option highlights linked packets without applying a display filter or reducing the number of displayed packets. This option works in conjunction with the "Colouring Rules" feature and alters the packet colors without considering any previously applied color rules. You can access this option through the "right-click menu" or by navigating to "View --> Colourise Conversation." It allows you to quickly identify and differentiate related packets based on their colors. If needed, you can use the "View --> Colourise Conversation --> Reset Colourisation" menu to undo this operation.

![[99 - Anexos/GDS Defence/attachments/b17cdd8a-62a9-47f4-bff8-0ebbf42bd492/Untitled.png]]

**Prepare as Filter**

The "Prepare as Filter" option, much like "Apply as Filter," facilitates the creation of display filters through the "right-click" menu. However, this option differs in that it doesn't immediately apply the filters upon selection. Instead, it adds the necessary query to the filter pane and awaits further execution commands, such as pressing "Enter" or selecting another filtering option like ".. and/or.." from the "right-click menu." This allows analysts to fine-tune and customize the filter before its application.

![[99 - Anexos/GDS Defence/attachments/06ac6182-5c5a-4bb8-9de6-0c1030fbfd72/Untitled.png]]

**Apply as Column**

The "Apply as Column" feature enhances the packet list pane by allowing users to add additional columns displaying specific packet information. Using the "right-click menu" or "Analyse --> Apply as Column" menu, analysts can select a value or field, and it will become a visible column in the packet list pane. This functionality assists analysts in visually examining the distribution of a particular value or field across various packets within the capture file. Users can easily toggle the visibility of columns by clicking on the top of the packet list pane, enabling a more customized and informative display.

![[99 - Anexos/GDS Defence/attachments/7f0e4efb-2414-4aba-be84-c03ba59f2415/Untitled.png]]

**Follow Stream**

Wireshark provides a powerful feature called "Follow Stream," enabling analysts to reconstruct and view raw traffic as it appears at the application level. This functionality is particularly useful for understanding events of interest and allows the visualization of unencrypted protocol data, including usernames, passwords, and other transferred information.

To access this feature, users can utilize the "right-click menu" or go to "Analyse --> Follow TCP/UDP/HTTP Stream." Following a stream opens a separate dialogue box where packets originating from the server are highlighted in blue, while those from the client are highlighted in red. This stream view facilitates a more comprehensive understanding of the communication between client and server.

![[99 - Anexos/GDS Defence/attachments/6c0ed506-fe3d-4c03-8842-7525cf6b53c2/Untitled.png]]

**Following a Stream in Wireshark: A Step-by-Step Guide**

1. **Identification of Traffic of Interest:** First, identify the traffic or communication stream you are interested in within the Wireshark packet list.
2. **Right-Click Menu or Analyse Menu:** Right-click on a packet related to the desired stream, or use the "Analyse" menu in the Wireshark interface.
3. **Follow TCP/UDP/HTTP Stream:** Select the "Follow TCP Stream," "Follow UDP Stream," or "Follow HTTP Stream" option, depending on the type of traffic you are analyzing.
4. **Stream Dialogue Box:** Wireshark will open a separate dialogue box displaying the reconstructed stream. The packets originating from the server are highlighted in blue, while those from the client are highlighted in red.
5. **Automatic Filter Application:** Wireshark automatically creates and applies the necessary filter to view only the packets related to the selected stream. This allows for a focused analysis of the specific communication.
6. **Adjusting or Removing the Filter:** If needed, you can adjust or remove the applied filter. To view all packets again, click the "X button" located on the right upper side of the display filter bar.

Following a stream in Wireshark is a powerful way to visualize and analyze the application-level data exchanged between the client and server during a specific communication session.

## Conclusion

Now we have valuable insights into Wireshark, its capabilities, and how to effectively use it for traffic analysis. Wireshark is a powerful tool, and understanding its fundamentals is crucial for network and security professionals.
