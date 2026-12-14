---
tipo: curso
notion_id: 1c3b843c69aa812d8952ca05180195a9
fonte_url: https://app.notion.com/p/1c3b843c69aa812d8952ca05180195a9
titulo_original: Cryptographic Failures (Material de Suporte II)
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.928Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- tema/criptografia
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Cryptographic Failures (Material de Suporte II) 1c3b843c69aa812d8952ca05180195a9.md
cobertura_conteudo: completa
responsavel: gds_area_08
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa817d9f16c029739ed287
- 1c3b843c69aa81d7b7c4f14430f40db4
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa817d9f16c029739ed287
- https://app.notion.com/p/1c3b843c69aa81d7b7c4f14430f40db4
caminhos_notion_associados:
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10
areas_de_origem:
- 07 - Criptografia e confiança digital
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
areas_relacionadas:
- area/criptografia-e-confianca-digital
---
# Cryptographic Failures (Material de Suporte II)

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]  ·  [[07 - Criptografia e confiança digital/Mapa - Criptografia e confiança digital|Criptografia e confiança digital]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

Assunto: Cryptographic Failures
Aula: 5
Status: Done
Tipo: Teórico

### Quebrando Hashes

Na tarefa anterior, vimos como consultar um banco de dados SQLite para obter dados sensíveis, como hashes de senhas. Agora, vamos explorar brevemente como quebrar esses hashes.

### **Ferramentas para Quebra de Hashes:**

- O Kali Linux vem pré-instalado com diversas ferramentas de quebra de hash. Se você já sabe como usá-las, fique à vontade para fazê-lo. No entanto, essas ferramentas estão fora do escopo deste material.

### **Usando Crackstation:**

- Para esta tarefa, utilizaremos a ferramenta online [Crackstation](https://crackstation.net/),
 que é excelente para quebrar hashes de senhas fracas.
- No caso de hashes mais complexos, seriam necessárias ferramentas mais avançadas. Porém, os hashes usados neste desafio são **MD5 fracos**, que o Crackstation consegue lidar facilmente.

### **Passos para Quebrar o Hash:**

1. **Acessar o Crackstation:**
    
    Ao acessar o site, você verá uma interface simples.
    
    ![[99 - Anexos/GDS Defence/attachments/16bd3ab4-c05d-48f4-b192-775b1363e8c6/image.png]]
    
2. **Inserir o Hash:**
    
    Vamos tentar inserir o hash da senha de **Joy Paulson** que encontramos na tarefa anterior: `5f4dcc3b5aa765d61d8327deb882cf99`.
    
3. **Resolver o Captcha:**
    
    Depois de inserir o hash, resolva o Captcha e clique no botão "Crack Hashes".
    
4. **Resultado:**
    
    O Crackstation consegue quebrar o hash com sucesso, revelando que a senha do usuário era **"password"**. Não muito segura, certo?
    
    ![[99 - Anexos/GDS Defence/attachments/fff64fab-e124-4af5-9b08-567ef579af0a/image.png]]
    

### **Observação:**

- O Crackstation utiliza uma gigantesca wordlist. Se a senha não estiver nessa wordlist, ele não conseguirá quebrar o hash.
- No contexto deste desafio, caso o Crackstation não consiga quebrar algum hash, pode-se assumir que ele foi projetado especificamente para não ser quebrável.

## Responda as perguntas a seguir:

### Leia o material sobre quebra de hashs

- [ ]  Marcar como lido

---

**Próximas Ações:**

Leia o material de apoio sobre quebra de hashes e continue respondendo às perguntas e tarefas do desafio.
