---
tipo: referência
notion_id: 1c3b843c69aa812d9374d2ac75f248cb
fonte_url: https://app.notion.com/p/1c3b843c69aa812d9374d2ac75f248cb
titulo_original: FAQ do Nmap
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Nmap para Iniciantes
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.957Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/redes
- tecnologia/nmap
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/FAQ do Nmap 1c3b843c69aa812d9374d2ac75f248cb.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 19
ordem_leitura: 38
---
# 19 - FAQ do Nmap

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/18 - Recursos Adicionais|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/20 - Conclusão|Próximo →]]

Capítulo: 19
Parte: 6
Tópico: Apêndices

### **21.1 Perguntas Frequentes**

1. **Preciso de privilégios administrativos para usar o Nmap?**
    - Não, mas algumas opções como `sS` ou `O` exigem acesso root.
2. **Por que o escaneamento UDP é tão lento?**
    - O UDP não envia respostas consistentes como o TCP. Use `-max-retries` para acelerar:
        
        ```bash
        nmap -sU --max-retries 3 192.168.1.1
        ```
        
3. **O Nmap pode escanear através da Internet?**
    - Sim, mas use alvos autorizados e com permissão explícita.
4. **O que significa o erro "Host seems down"?**
    - Pode ser que o host esteja offline ou bloqueando ICMP. Tente forçar o escaneamento:
        
        ```bash
        nmap -Pn 192.168.1.1
        ```
