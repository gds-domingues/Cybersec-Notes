---
tipo: referencia-importada
titulo_original: VLAN, PVID e segmentação de rede
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Manuais/MAN - Intelbras - Switches - VLAN PVID e funcionamento.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/redes-e-telecomunicacoes
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/redes
- tema/vlan
- tema/redes/switches
- tema/segmentacao-e-roteamento
cobertura_conteudo: a_revisar
responsavel: gds_area_02
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar a origem e a extensão da redação sanitizada/redigida, mantendo a remoção de qualquer dado sensível.
---
# VLAN, PVID e segmentação de rede

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# VLAN, PVID e segmentação de rede

## Como a classificação funciona

Uma VLAN cria um domínio lógico de camada 2. O PVID classifica quadros que chegam sem tag, conforme a porta e o modelo. Tráfego 802.1Q marcado deve pertencer a VLAN permitida; a política de saída define se será enviado com ou sem tag. A nomenclatura e os padrões variam entre fabricantes.

```mermaid
flowchart LR
    A[Quadro entra] --> B{Possui tag 802.1Q?}
    B -->|Sim| C[Validar VLAN permitida]
    B -->|Não| D[Classificar pelo PVID]
    C --> E[Aplicar associação e política da porta]
    D --> E
    E --> F[Encaminhar conforme política de saída]
```

## Elementos a documentar

- VLAN ID aprovado e finalidade.
- Associação de cada interface: access, trunk ou perfil equivalente.
- VLANs permitidas, PVID/VLAN nativa e comportamento tagged/untagged.
- Uplinks, agregação, STP, gerência, voz, pontos de acesso e dispositivos PoE.
- ACLs, 802.1X/NAC, DHCP snooping, QoS e controles fora da camada 2.

Criar uma VLAN não cria DHCP, gateway, ACL de roteador ou liberação de firewall. Não copiar a configuração de um modelo de switch para outro nem alterar uma rede em produção sem projeto aprovado, teste, janela e plano de retorno.


## Navegação

- [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
