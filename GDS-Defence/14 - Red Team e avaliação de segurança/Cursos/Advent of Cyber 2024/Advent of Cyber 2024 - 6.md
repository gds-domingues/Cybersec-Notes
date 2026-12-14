---
tipo: curso
notion_id: 1c3b843c69aa81008b04c87cce9d3f74
fonte_url: https://app.notion.com/p/1c3b843c69aa81008b04c87cce9d3f74
titulo_original: '6'
caminho_original:
- GDS Defence
- Cursos
- Advent of Cyber 2024
- Desafios
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.942Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/pratica
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Advent of Cyber 2024/Desafios/6 1c3b843c69aa81008b04c87cce9d3f74.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Advent of Cyber 2024
modulo: Aulas e materiais
---
# Advent of Cyber 2024 - 6

[[14 - Red Team e avaliação de segurança/Cursos/Advent of Cyber 2024/00 - Curso - Advent of Cyber 2024#Aulas e materiais|Advent of Cyber 2024]]

Nome: If I can't find a nice malware to use, I'm not going.
Team: Blue

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/63588b5ef586912c7d03c4f0/room-content/63588b5ef586912c7d03c4f0-1730728443161.png)

*O Prefeito Malware tramava, com grande deleite, destruir o SOC-mas e aterrorizar as equipes do SOC. Mas Glitch e McSkidy arruinaram seus planos, ao descobrir segredos que desmascararam o vilão!*

O Prefeito Malware bateu com força na mesa, seus olhos se estreitando enquanto o relatório piscava na tela. Glitch e McSkidy haviam seguido seu rastro. Ele respirou fundo, tentando se acalmar. *"Não importa,"* murmurou, com um sorriso sinistro se formando. *"Eles podem ter me encontrado, mas não me impediram."* Sua confiança vinha do malware que ele havia criado—tão ardiloso e avançado que passaria facilmente despercebido.

Mas antes de liberá-lo para causar estragos nas equipes do SOC e destruir o SOC-mas, havia um último passo. Ele precisava testá-lo em um ambiente controlado.

### **Objetivos de Aprendizado**

- Analisar o comportamento de malware usando ferramentas de sandbox.
- Explorar o uso de regras YARA para detectar padrões maliciosos.
- Aprender sobre diferentes técnicas de evasão de malware.
- Implementar uma técnica de evasão para contornar a detecção de regras YARA.

---

### **Conectando-se à Máquina**

Antes de prosseguir, revise as questões no cartão de conexão exibido abaixo:

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/63588b5ef586912c7d03c4f0/room-content/63588b5ef586912c7d03c4f0-1730728927615.png)

Clique no botão verde **`Start Machine`** abaixo para iniciar a máquina virtual em modo de tela dividida.

Se a **VM** não estiver visível, use o botão azul **`Show Split View`** na parte superior da página. Como alternativa, você pode conectar-se à máquina virtual via Remote Desktop (RDP) usando as credenciais abaixo:

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/63588b5ef586912c7d03c4f0/room-content/be629720b11a294819516c1d4e738c92.png)

| **Username** | administrator |
| --- | --- |
| **Password** | TryH@cKMe9#21 |
| **IP** | MACHINE_IP |

Ele inseriu seu malware em um sandbox para testar,

Que truques ele faria e quais falhas poderia explorar.

Os sandboxes, você vê, são usados pelos sábios,

Defensores inspecionam, mas atacantes revisam!

### **Detectando Sandboxes**

Um sandbox é um ambiente isolado onde códigos (maliciosos) são executados sem afetar nada fora do sistema. Geralmente, diversas ferramentas são instaladas para monitorar, registrar e analisar o comportamento do código.

O Prefeito Malware sabe que, antes de seu malware ser executado, ele precisa verificar se está sendo executado em um ambiente de Sandbox. Caso esteja, o malware não deve continuar com suas atividades maliciosas.

Para isso, ele escolheu uma técnica que verifica se o diretório **`C:\Program Files`** está presente, consultando o caminho no Registro: **`HKLM\\Software\\Microsoft\\Windows\\CurrentVersion`**. Esse valor pode ser confirmado acessando o caminho no Editor do Registro, conforme mostrado abaixo:

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5e8dd9a4a45e18443162feab/room-content/5e8dd9a4a45e18443162feab-1730152060596.png)

Para abrir o **`Editor de Registro do Windows`**, siga os passos:

1. Navegue até o **`Menu Iniciar`** na parte inferior da tela.
2. Selecione **`Executar`**.
3. Digite **`regedit`** e pressione **Enter**.

Esse diretório, frequentemente ausente em sandboxes ou outros ambientes virtualizados, pode indicar que o malware está sendo executado em um sandbox.

---

### **Exemplo no Linguagem C**

Aqui está um exemplo de como isso pode ser implementado em C:

```c
void registryCheck() {
    const char *registryPath = "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion";
    const char *valueName = "ProgramFilesDir";

    // Prepare the command string for reg.exe
    char command[512];
    snprintf(command, sizeof(command), "reg query \"%s\" /v %s", registryPath, valueName);
    // Run the command
    int result = system(command);
    // Check for successful execution
    if (result == 0) {
        printf("Registry query executed successfully.\n");
    } else {
        fprintf(stderr, "Failed to execute registry query.\n");
    }
}
int main() {
    const char *flag = "[REDACTED]";
    registryCheck();
        return 0;

}
```

## **YARA Pode Detectar?**

O Prefeito Malware sabe que McSkidy é um grande fã de regras YARA.

### **O que é YARA?**

YARA é uma ferramenta poderosa para identificar e classificar malwares com base em padrões no código. Analistas criam regras personalizadas para definir características específicas, como strings, cabeçalhos de arquivos ou comportamentos. YARA então escaneia arquivos ou processos para detectar combinações, tornando-se indispensável para a detecção de código malicioso.

Embora cético sobre a capacidade da YARA de detectar seu malware, o Prefeito Malware decide testá-lo. Ele desenvolveu um pequeno script que executa uma regra de detecção YARA sempre que um novo evento é adicionado ao log do monitor do sistema. Essa regra específica detecta qualquer comando que tente acessar o registro.

## Exemplo de Regra YARA

```jsx
rule SANDBOXDETECTED
{
    meta:
        description = "Detects the sandbox by querying the registry key for Program Path"
        author = "TryHackMe"
        date = "2024-10-08"
        version = "1.1"

    strings:

    $cmd= "Software\\Microsoft\\Windows\\CurrentVersion\" /v ProgramFilesDir" nocase

    condition:
        $cmd
}
```

### **Entendendo o Conteúdo**

- Na seção **strings**, definimos variáveis que incluem os valores a serem procurados, como `$cmd`.
- Na seção **condition**, especificamos as condições para a regra ser acionada. Neste caso, a regra será aplicada se qualquer uma das strings especificadas estiver presente.

Para realizar seus testes, o Prefeito Malware criou um script que executa a regra YARA e registra um resultado positivo no arquivo **`C:\Tools\YaraMatches.txt`**.

---

### **Como Testar**

1. Abra o **PowerShell** como administrador.
2. Navegue até o diretório **`C:\Tools`**.
3. Execute o seguinte comando para iniciar o EDR personalizado:

```powershell
PS C:\Tools> .\JingleBells.ps1
No events found in Sysmon log.
Monitoring Sysmon events... Press Ctrl+C to exit.
```

Este script monitorará continuamente os logs de eventos gerados pelo sistema. Ele irá alertá-lo caso detecte qualquer atividade/evento que indique que a chave de registro mencionada está sendo consultada.

1. Execute o malware navegando até **`C:\Tools\Malware`** e clicando duas vezes em **`MerryChristmas.exe`**.

Se o script personalizado funcionar como esperado, você verá um alerta do EDR com uma bandeira incluída, conforme mostrado abaixo. Essa será a resposta para a Questão 1. Você pode encerrar o EDR pressionando **`Ctrl+C`**.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5e8dd9a4a45e18443162feab/room-content/5e8dd9a4a45e18443162feab-1730154020793.png)

### **Nota**

Se o alerta (popup) não aparecer, passe o mouse sobre o item **PowerShell** na barra de tarefas. Isso deve mostrar o alerta que foi gerado.

---

## **Adicionando Mais Técnicas de Evasão**

Parece que YARA conseguiu detectar a técnica de evasão adicionada pelo Prefeito Malware. Sem problemas! Podemos tornar o malware ainda mais furtivo introduzindo **ofuscação**.

```jsx
void registryCheck() {
// Encoded PowerShell command to query the registry
    const char *encodedCommand = "RwBlAHQALQBJAHQAZQBtAFAAcgBvAHAAZQByAHQAeQAgAC0AUABhAHQAaAAgACIASABLAEwATQA6AFwAUwBvAGYAdAB3AGEAcgBlAFwATQBpAGMAcgBvAHMAbwBmAHQAXABXAGkAbgBkAG8AdwBzAFwAQwB1AHIAcgBlAG4AdABWAGUAcgBzAGkAbwBuACIAIAAtAE4AYQBtAGUAIABQAHIAbwBnAHIAYQBtAEYAaQBsAGUAcwBEAGkAcgA=";
    // Prepare the PowerShell execution command
    char command[512];
    snprintf(command, sizeof(command), "powershell -EncodedCommand %s", encodedCommand);

    // Run the command
    int result = system(command);

    // Check for successful execution
    if (result == 0) {
        printf("Registry query executed successfully.\n");
    } else {
        fprintf(stderr, "Failed to execute registry query.\n");
    }
}
```

### **Explicação do Código**

O código mencionado anteriormente realiza a mesma tarefa: consultar uma chave específica do registro para obter informações sobre os dados do programa (**Program Data**). A diferença é que agora a consulta está codificada em **base64**, e o código utiliza **PowerShell** para executar a consulta.

A string codificada pode ser verificada decodificando-a com uma ferramenta como o [CyberChef](https://gchq.github.io/CyberChef/), conforme mostrado na imagem fornecida.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/66c44fd9733427ea1181ad58/room-content/66c44fd9733427ea1181ad58-1730911341730.png)

## **Atenção ao Floss**

Embora a ofuscação seja útil para evitar detecção, é importante considerar que existem ferramentas capazes de extrair strings ofuscadas de binários maliciosos. Uma dessas ferramentas é o **Floss**, desenvolvido pela Mandiant. Ele funciona de forma semelhante à ferramenta **strings** do Linux, mas é otimizado para análise de malware, tornando-se ideal para revelar detalhes ocultos.

---

### **Experimentando o Floss**

Para utilizar o **Floss**:

1. Abra uma janela do **PowerShell** como administrador.
2. Execute o comando abaixo:

```powershell
PS C:\Tools\FLOSS> floss.exe C:\Tools\Malware\MerryChristmas.exe |Out-file C:\tools\malstrings.txt
```

O comando acima pode levar até dois minutos para ser concluído. Enquanto isso, vamos detalhar o comando:

- **`floss.exe C:\Tools\Malware\MerryChristmas.exe`**: Este comando analisa o binário **`MerryChristmas.exe`** em busca de strings. Se houver variáveis codificadas diretamente no malware, o Floss deve encontrá-las.
- O símbolo **`|`** redireciona a saída do comando à frente dele como entrada para o comando que vem após.
- **`Out-file C:\tools\malstrings.txt`**: Salvamos os resultados do comando em um arquivo chamado **`malstrings.txt`**.

Após a conclusão do comando, abra **`malstrings.txt`**, pressione **`CTRL+F`** e procure pela string **`Mayor Malware`**. Insira a bandeira como resposta para a segunda pergunta. O formato da string será **`THM{}`**.

## **Usando Regras YARA em Logs do Sysmon**

Essas regras YARA estão se tornando um problema para o Prefeito Malware.

Se ele deseja que seu malware seja indetectável, ele precisa pesquisar como as regras YARA podem ser usadas para detê-lo. Por exemplo, sua pesquisa indica que as regras YARA também podem ser usadas para verificar logs do Sysmon em busca de artefatos deixados por malwares! Ele precisará testar isso também.

---

### **Sysmon**

O **Sysmon**, uma ferramenta do pacote Sysinternals da Microsoft, monitora continuamente e registra a atividade do sistema mesmo após reinicializações. Este serviço do Windows fornece dados detalhados sobre:

- Criação de processos.
- Conexões de rede.
- Alterações em arquivos.

Esses dados são extremamente valiosos para rastrear o comportamento de malwares.

---

### **Regras YARA e Logs do Sysmon**

Uma regra YARA pode procurar eventos com **`event id 1: Process created`**. Existem muitas entradas no log do Sysmon. Para facilitar a localização do evento relevante, aplicaremos um filtro personalizado usando o **`EventRecordID`**, visível no log **`YaraMatches.txt`**, localizado em **`C:\Tools`**.

---

### **Verificando o Log do EDR**

Abra uma janela do **PowerShell** e execute o seguinte comando para verificar o conteúdo do arquivo de log do EDR:

Você verá um resultado semelhante ao abaixo:

```powershell
PS C:\Tools> get-content C:\Tools\YaraMatches.txt

Event Time: 10/11/2024 15:06:39
Event ID: 1
Event Record ID: 96517
Command Line: reg  query "HKLM\Software\Microsoft\Windows\CurrentVersion" /v ProgramFilesDir
YARA Result: DetectShutdownTimeQuery C:\Users\Administrator\AppData\Local\Temp\2\tmp8D61.tmp
```

Anote o **`Event Record ID`**. Utilizaremos esse valor para criar um filtro personalizado no **`Visualizador de Eventos do Windows`**.

---

```powershell
PS C:\Tools> get-content C:\Tools\YaraMatches.txt

Event Time: 10/11/2024 15:06:39
Event ID: 1
Event Record ID: 96517
Command Line: reg  query "HKLM\Software\Microsoft\Windows\CurrentVersion" /v ProgramFilesDir
YARA Result: DetectShutdownTimeQuery C:\Users\Administrator\AppData\Local\Temp\2\tmp8D61.tmp
```

### **Filtrando no Visualizador de Eventos**

1. Abra o **Visualizador de Eventos do Windows** clicando no seu ícone na barra de tarefas.
2. No lado esquerdo, navegue até:**`Applications and Services Logs -> Microsoft -> Windows -> Sysmon -> Operational`**.
3. No lado direito, selecione **`Filter Current Log`**.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/66c44fd9733427ea1181ad58/room-content/66c44fd9733427ea1181ad58-1731059911377.png)

### **Configurando o Filtro XML**

1. Na janela que aparecer, clique na aba **XML**.
2. Marque a caixa **`Edit query manually`** e confirme clicando em **`Yes`**.
3. Copie o seguinte filtro na caixa de entrada para aplicar o filtro personalizado.

```jsx
<QueryList>
  <Query Id="0" Path="Microsoft-Windows-Sysmon/Operational">
    <Select Path="Microsoft-Windows-Sysmon/Operational">
      *[System[(EventRecordID="INSERT_EVENT_record_ID_HERE")]]
    </Select>
  </Query>
</QueryList>

```

Substitua o valor de **`EventRecordID`** pelo que você anotou anteriormente. Aplique o filtro clicando em **`OK`**. Agora você verá o evento relacionado ao malware. Clique no evento e depois na aba **`Details`**. Você deverá obter o seguinte resultado:

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/66c44fd9733427ea1181ad58/room-content/66c44fd9733427ea1181ad58-1730105846377.png)

Vamos analisar os dados de **`EventData`** que são relevantes para nós:

- A chave **`ParentImage`** nos mostra qual processo pai gerou o processo **`cmd.exe`** para executar a verificação do registro. Podemos ver que foi nosso malware localizado em **`C:\Tools\Malware\MerryChristmas.exe`**.
- As chaves **`ParentProcessId`** e **`ProcessId`** são valiosas para pesquisas adicionais. Podemos usá-las para verificar outros logs em busca de eventos relacionados.
- A chave **`User`** pode nos ajudar a determinar quais privilégios foram usados para executar o comando **`cmd.exe`**. O malware pode ter criado uma conta oculta e usado essa conta para executar comandos.
- A chave **`CommandLine`** mostra em detalhes qual comando foi executado, ajudando a identificar as ações do malware.
- A chave **`UtcTime`** é essencial para criar um intervalo de tempo das operações do malware. Esse intervalo pode ajudar a direcionar seus esforços de busca por ameaças.

---

## **Nunca Vou Desistir**

*Seu malware, ao que parecia, não estava pronto para entrar em ação."Há observadores, scanners e regras em profusão!Se eu não for cuidadoso, eles acabarão com minha diversão!"*

O Prefeito Malware recostou-se, batendo os dedos pensativamente na mesa. Toda essa pesquisa revelou uma verdade perturbadora: seu malware, por mais astuto que fosse, ainda não estava preparado para o mundo real. Havia muitas ferramentas e olhos vigilantes—analistas armados com regras YARA, Sysmon e uma série de técnicas de detecção que poderiam expor sua criação antes mesmo de ela se espalhar.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/63588b5ef586912c7d03c4f0/room-content/63588b5ef586912c7d03c4f0-1730728611995.png)

le cerrou o punho, um brilho determinado em seus olhos. *"Só mais um pouco de ajustes,"* murmurou ele. Estudaria, adaptaria e evoluiria seu malware até que fosse realmente indetectável. Quando o momento chegasse, ele o liberaria sobre as equipes do **SOC** desprevenidas, atacando quando menos esperassem.

Mas, por enquanto, ele esperaria. Observando. Planejando. E aperfeiçoando sua arte nas sombras.

## Perguntas

- **Qual é a bandeira exibida na janela popup após o EDR detectar o malware?**
- **Qual é a bandeira encontrada no documento `malstrings.txt` após executar o `floss.exe` e abrir o arquivo em um editor de texto?**

### Resolução

1. **Bandeira exibida no popup do EDR**
    
    Após rodar o malware **`MerryChristmas.exe`**, o EDR deve detectar o evento no **Sysmon** e exibir um popup contendo a bandeira no formato **`THM{}`**. Confirme a bandeira exibida na notificação do EDR.
    
    > Dica: Se o popup não aparecer, passe o mouse sobre o ícone do PowerShell na barra de tarefas para verificá-lo.
    > 
2. **Bandeira no arquivo `malstrings.txt`**
    
    Após executar o comando:
    
    ```powershell
    floss.exe C:\Tools\Malware\MerryChristmas.exe | Out-file C:\tools\malstrings.txt
    ```
    
    Abra o arquivo **`malstrings.txt`** em um editor de texto. Use **CTRL+F** para pesquisar por strings importantes (como **Mayor Malware**) e encontre a bandeira no formato **`THM{}`**.
    
    > Dica: Caso não encontre a bandeira diretamente, confira todas as strings detectadas pelo Floss.
    >
