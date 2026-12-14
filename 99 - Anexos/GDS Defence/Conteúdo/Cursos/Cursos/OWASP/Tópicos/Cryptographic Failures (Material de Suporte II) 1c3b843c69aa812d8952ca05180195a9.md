# Cryptographic Failures (Material de Suporte II)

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
    
    ![image.png](../../../../../../attachments/16bd3ab4-c05d-48f4-b192-775b1363e8c6/image.png)
    
2. **Inserir o Hash:**
    
    Vamos tentar inserir o hash da senha de **Joy Paulson** que encontramos na tarefa anterior: `5f4dcc3b5aa765d61d8327deb882cf99`.
    
3. **Resolver o Captcha:**
    
    Depois de inserir o hash, resolva o Captcha e clique no botão "Crack Hashes".
    
4. **Resultado:**
    
    O Crackstation consegue quebrar o hash com sucesso, revelando que a senha do usuário era **"password"**. Não muito segura, certo?
    
    ![image.png](../../../../../../attachments/fff64fab-e124-4af5-9b08-567ef579af0a/image.png)
    

### **Observação:**

- O Crackstation utiliza uma gigantesca wordlist. Se a senha não estiver nessa wordlist, ele não conseguirá quebrar o hash.
- No contexto deste desafio, caso o Crackstation não consiga quebrar algum hash, pode-se assumir que ele foi projetado especificamente para não ser quebrável.

## Responda as perguntas a seguir:

### Leia o material sobre quebra de hashs

- [ ]  Marcar como lido

---

**Próximas Ações:**

Leia o material de apoio sobre quebra de hashes e continue respondendo às perguntas e tarefas do desafio.