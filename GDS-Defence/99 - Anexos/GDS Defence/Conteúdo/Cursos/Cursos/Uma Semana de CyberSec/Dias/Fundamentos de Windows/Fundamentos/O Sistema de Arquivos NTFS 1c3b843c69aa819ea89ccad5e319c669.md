# O Sistema de Arquivos NTFS

O sistema de arquivos utilizado nas versões modernas do Windows é o **New Technology File System (NTFS)**. Ele substituiu sistemas mais antigos como o FAT16/FAT32 (File Allocation Table) e o HPFS (High Performance File System).

---

### **Comparação com FAT e HPFS**

Embora o NTFS seja o padrão em computadores e servidores Windows, ainda é comum encontrar partições FAT em dispositivos como pen drives e cartões MicroSD. No entanto, esses sistemas de arquivos não são usados em PCs ou servidores Windows modernos devido a suas limitações.

![image.png](../../../../../../../../attachments/32ac2b47-9c85-4748-86bd-ac9c38812f82/image.png)

### **Benefícios do NTFS**

O NTFS é um **sistema de arquivos com journaling**, o que significa que ele pode reparar automaticamente pastas e arquivos após uma falha, utilizando informações armazenadas em um arquivo de log. Essa funcionalidade não está disponível em sistemas como FAT. Além disso, o NTFS resolve várias limitações dos sistemas anteriores ao oferecer:

1. **Suporte a arquivos maiores que 4GB**.
2. **Definição de permissões específicas para pastas e arquivos**.
3. **Compressão de arquivos e pastas**.
4. **Criptografia através do EFS (Encryption File System)**.

---

### **Verificando o Sistema de Arquivos**

Se você está usando Windows, é possível verificar o sistema de arquivos da unidade onde o sistema operacional está instalado (geralmente, a unidade C:). Basta clicar com o botão direito na unidade, selecionar **Propriedades** e conferir o sistema listado.

---

### **Permissões NTFS**

Uma das características mais importantes do NTFS é a capacidade de definir permissões detalhadas para arquivos e pastas. As permissões incluem:

- **Controle total**: Permite acesso total e alterações nas permissões.
- **Modificar**: Permite editar, excluir e criar conteúdo.
- **Ler e executar**: Permite abrir e executar arquivos.
- **Listar conteúdo da pasta**: Exibe os itens contidos em uma pasta.
- **Ler**: Permite apenas leitura.
- **Escrever**: Permite adicionar ou modificar arquivos.

![image.png](../../../../../../../../attachments/596965f8-b292-49b0-aa63-a5f63b8a293c/image.png)

### **Como visualizar permissões?**

1. Clique com o botão direito no arquivo ou pasta.
2. Selecione **Propriedades** no menu de contexto.
3. Na aba **Segurança**, selecione o usuário, computador ou grupo cujas permissões deseja verificar.
4. As permissões atribuídas serão exibidas.

![image.png](../../../../../../../../attachments/c5314f63-f73b-4ff2-8bf0-81fad480e50b/image.png)

---

### **Streams Alternativos de Dados (ADS)**

Os **Streams Alternativos de Dados (Alternate Data Streams - ADS)** são um atributo exclusivo do NTFS. Cada arquivo possui pelo menos um stream de dados ($DATA), mas o ADS permite que um arquivo contenha múltiplos streams.

### **Características do ADS**:

- Não são exibidos nativamente no Windows Explorer.
- Podem ser visualizados com ferramentas de terceiros ou utilizando o PowerShell.
- São usados para fins legítimos e maliciosos:
    - **Uso legítimo**: Identificadores em arquivos baixados da Internet para marcar sua origem.
    - **Uso malicioso**: Hackers podem esconder dados em ADS para evitar detecção.

Para mais informações sobre ADS, é recomendável consultar recursos como os da **MalwareBytes**.

---

### **Conclusão**

O NTFS é um sistema robusto e amplamente utilizado no Windows por suas funcionalidades avançadas, como permissões granulares, journaling e suporte a streams alternativos. Essas características o tornam essencial para o ambiente Windows, oferecendo segurança e flexibilidade que seus predecessores não alcançaram.

## **Perguntas**

1. O que diferencia o NTFS dos sistemas de arquivos FAT16/FAT32 e HPFS?
2. Quais são os benefícios do journaling no NTFS e como ele ajuda a proteger os dados?
3. Liste três permissões que podem ser configuradas no NTFS e explique suas funções.
4. O que são Streams Alternativos de Dados (ADS) e quais são seus usos legítimos e maliciosos?
5. Como verificar o sistema de arquivos de uma unidade no Windows?