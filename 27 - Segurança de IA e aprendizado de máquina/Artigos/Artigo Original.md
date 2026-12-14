---
tipo: artigo
notion_id: 359b843c69aa800a9906db5d3ef24138
fonte_url: https://app.notion.com/p/359b843c69aa800a9906db5d3ef24138
titulo_original: Artigo Original
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
- Um protocolo de acordo de chaves semicetralizado integrado a múltiplas técnicas de comunicação segura para sistemas de direção autônoma baseados em LLM
tags_originais: []
ultima_edicao_origem: '2026-05-07T21:15:16.180Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_27
estado_pendencia: sem_pendencias_identificadas
pendencias: []
---
# Artigo Original

## Introduction

The integration of artificial intelligence (AI) technologies in autonomous driving has become increasingly widespread. Beyond leveraging deep learning algorithms for tasks such as path planning and automated obstacle avoidance, current research in autonomous driving focuses on critical challenges, including the generation and detection of adversarial examples in AI systems and the use of natural language processing (NLP) to translate human language into vehicle control commands. This has led to an increasing emphasis on the comprehension and execution of verbal commands within the context of autonomous driving.

A substantial body of researches \[1\], \[2\], \[3\], \[4\], \[5\], \[6\], \[7\], \[8\], \[9\] have demonstrated that the deployment of large language models (LLMs) in voice command recognition can effectively address the limitations of traditional NLP techniques, particularly in understanding and adapting to complex human commands. These models are capable of modifying their outputs in response to a range of contextual language inputs, thereby markedly enhancing their reasoning and interpretability capabilities. In unfamiliar or uncommon situations, LLMs have demonstrated the potential to address the challenges faced by conventional autonomous driving systems, which often lack the capacity to comprehend the deeper contextual meaning and emotional undertones of driver commands due to limited training datasets.

Current LLM-based in-vehicle voice command systems, such as the Talk2Drive framework by Cui et al. \[2\], \[3\], \[4\], typically operate through cloud-based telematics. These systems gather contextual information, including weather, road conditions, traffic rules, vehicle sensor data, and driver commands, which are processed by the LLM to generate executable Language Model Programs (LMPs). These LMPs then interact with the vehicle’s Electronic Control Unit (ECU) to translate human intentions into vehicle control actions.

However, despite advancements in cloud-based security measures, such as telematics communication authentication protocols and LLM adversarial sample detection, in-vehicle ECU communication still relies heavily on real-time data transmission over the insecure CAN bus system. Many vehicles remain vulnerable to security threats due to the lack of encryption and identity authentication in CAN bus communications. Manufacturers often prioritize timely and reliable message delivery over security, leaving ECUs exposed to attacks like message eavesdropping, forging, and identity impersonation. These vulnerabilities allow adversaries to inject malicious packets or disable critical ECUs, posing significant safety risks.

Numerous research efforts have explored encryption, message authentication, and key agreement methods for securing CAN bus communications in vehicles \[10\], \[11\], \[12\], \[13\], \[14\], \[15\], \[16\], \[17\], \[18\], \[19\], \[20\], \[21\], \[22\], \[23\], \[24\], \[25\], \[26\], \[27\]. However, these approaches have certain limitations. Using long-term symmetric keys poses a risk of key leakage, which could expose communication content if compromised. Certificate-based methods require significant storage for certificates and involve complex computations that consume substantial ECU resources. Centralized key negotiation, while efficient for key management, introduces a single point of failure, as communication is disrupted if the central authentication node disconnects from the bus. Furthermore, existing methods lack flexibility in dynamically generating session keys, and the key update process becomes cumbersome when ECUs join or leave the network. Thus, a more secure solution for CAN bus communication would avoid long-term symmetric keys, adopt decentralized key negotiation, and support fast key updates, ensuring robust ECU identity authentication without compromising system efficiency.

To overcome the limitations associated with long-term key reliance and centralized session key negotiation, a dynamic certificateless semi-centralized key agreement scheme provides a more effective solution. This approach enables multiple ECUs across various CAN subnets within the in-vehicle network to negotiate session keys concurrently within their respective subnets, eliminating dependence on a centralized node. This design enhances negotiation efficiency and reduces the risk of single-point failures.

The integration of certificateless authentication techniques into the key negotiation eliminates the complexities related to certificate storage and updates. Building on the method proposed in \[10\], session keys are negotiated for each CAN Identifier (CANID), facilitating rapid key updates when ECUs join or leave subnets dynamically. This approach strengthens security by mitigating threats such as eavesdropping, masquerading, and replay attacks, while ensuring timely updates, making it well-suited for in-vehicle large language model (LLM)-based autonomous driving systems.

The primary contributions of this work are summarized as follows:

(1) We identify the shortcomings of existing in-vehicle key agreement mechanisms and introduce a semi-centralized protocol specifically designed for LLM-based autonomous driving environments. This protocol incorporates advanced security techniques to address current challenges.

(2) The proposed protocol combines identity authentication, certificateless key generation, and session key negotiation. These phases leverage technologies such as physical unclonable functions (PUF), certificateless public key cryptosystems (CL-PKC), Shamir secret sharing, hash key chains, and covert communication to ensure robust and flexible security.

(3) The protocol is implemented and tested on a CAN prototype test suite. Security objectives are analyzed using the random oracle model. Experimental results demonstrate that the protocol is lightweight, highly secure, and optimally designed for in-vehicle ECUs in LLM-based autonomous systems.

## Access through your organization

Check access to the full text by signing in through your organization.

[Access through ](https://www.sciencedirect.com/user/institution/login?targetUrl=%2Fscience%2Farticle%2Fpii%2FS221421262500050X)[<b>your organization</b>](https://www.sciencedirect.com/user/institution/login?targetUrl=%2Fscience%2Farticle%2Fpii%2FS221421262500050X)

## Section snippets

## Proposed scheme

This section presents the semi-centralized in-vehicle session key agreement protocol, as outlined in the methodological roadmap in Fig. 1. The protocol consists of three main phases: (1) Identity authentication, (2) Certificateless key generation, and (3) Session key negotiation. The symbols used throughout the protocol are listed in Table 2.

The gateway ECU (GECU) is essential for facilitating secure communication between in-vehicle sub-networks. In the authentication phase, the GECU uses PUF

## Security evaluation

This section utilizes the random oracle model to evaluate the semantic security properties of the proposed protocols. A set of queries within the random oracle model is defined, as outlined in Table 3.

## AVISPA security verification

The session key negotiation leverages the Shamir shared secret scheme, initiated after successfully establishing shared points. This section evaluates the security of the shared points during session key negotiation using protocol simulations conducted on AVISPA. The shared points exchanged between the primary ECU and ordinary ECU are denoted as \\left(\\right. X\_\{1\} , G Y\_\{1\} \\left.\\right) and \\left(\\right. X\_\{2\} , G Y\_\{2\} \\left.\\right) in Fig. 6, Fig. 7.

<b>(1) HLPSL Definition of ECUs:</b> The roles of the ordinary ECU (E C U\_\{A\}) and the primary ECU (E C U\_\{C\}) are defined in

## Performance evaluation

In order to evaluate the performance of the proposed in-vehicle key agreement protocol, we utilize Raspberry Pi 4b and MCP2515 microcontrollers to simulate the in-vehicle ECUs. The Raspberry Pis employ the Socket-CAN functionality inherent to the Linux kernel program to establish the protocol connection on automotive CAN bus. Table 5 displays the environmental hardware and software configuration.

A comparison of the computing and storage overhead in our PUF-based identity authentication scheme

## Conclusion

In this paper, we address the pressing challenges posed by the vulnerability of internal communication in LLM-based autonomous driving systems to cyberattacks on the automotive CAN bus. We analyze the limitations of existing key agreement schemes and propose a novel semi-centralized key agreement protocol specifically designed for these systems. Our protocol encompasses crucial components such as identity authentication, certificateless key generation, and session key negotiation, employing

## CRediT authorship contribution statement

<b>Long Yin:</b> Writing – review & editing, Writing – original draft, Methodology. <b>Jian Xu:</b> Writing – review & editing, Validation. <b>Zihao Wang:</b> Validation, Software, Formal analysis. <b>Qiang Wang:</b> Writing – review & editing, Visualization, Validation. <b>Fucai Zhou:</b> Writing – review & editing, Visualization, Investigation.

## Declaration of competing interest

The authors declare the following financial interests/personal relationships which may be considered as potential competing interests: Jian Xu reports financial support was provided by National Natural Science Foundation of China. If there are other authors, they declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Área: [[Mapa - Segurança de IA e aprendizado de máquina]]. [Original no Notion](https://app.notion.com/p/359b843c69aa800a9906db5d3ef24138)
