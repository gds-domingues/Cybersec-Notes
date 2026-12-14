# Detection

Tags: Exploitation
Página: 2

**Detecção e Exploração de Vulnerabilidades de Injeção de Comando OS**

O processo de detecção de vulnerabilidades básicas de injeção de comando OS é o mesmo utilizado para explorá-las. Tentamos anexar nosso comando por meio de vários métodos de injeção. Se a saída do comando muda do resultado usual pretendido, conseguimos explorar a vulnerabilidade com sucesso. Isso pode não ser verdade para vulnerabilidades de injeção de comando mais avançadas, pois podemos usar métodos variados de fuzzing ou revisões de código para identificar potenciais vulnerabilidades de injeção de comando. Gradualmente, podemos construir nosso payload até alcançar a injeção de comando. Este módulo se concentrará em injeções de comando básicas, onde controlamos a entrada do usuário que está sendo usada diretamente em uma execução de comando do sistema sem qualquer sanitização.

### Detecção de Injeção de Comando

Para demonstrar isso, usaremos o exercício encontrado ao final desta seção.

**Exemplo Básico:**

Quando visitamos a aplicação web no exercício abaixo, vemos uma ferramenta de verificação de host que aparentemente nos pede um IP para verificar se está ativo ou não:

Podemos tentar inserir o IP localhost 127.0.0.1 para testar a funcionalidade, e como esperado, ela retorna a saída do comando `ping`, informando que o localhost está realmente ativo:

Embora não tenhamos acesso ao código fonte da aplicação web, podemos supor com confiança que o IP que inserimos está sendo utilizado em um comando `ping`, pois a saída que recebemos sugere isso. Como o resultado mostra um único pacote transmitido no comando `ping`, o comando usado pode ser o seguinte:

```bash
ping -c 1 OUR_INPUT
```

Se nossa entrada não for sanitizada e escapada antes de ser usada com o comando `ping`, podemos ser capazes de injetar outro comando arbitrário. Vamos tentar verificar se a aplicação web é vulnerável à injeção de comando OS.

### Métodos de Injeção de Comando

Para injetar um comando adicional ao comando pretendido, podemos usar qualquer um dos seguintes operadores:

| **Operador de Injeção** | **Caractere de Injeção** | **Caractere URL-Codificado** | **Comando Executado** |
| --- | --- | --- | --- |
| **Ponto e Vírgula** | `;` | `%3b` | Ambos |
| **Nova Linha** | `\n` | `%0a` | Ambos |
| **Fundo** | `&` | `%26` | Ambos (geralmente a segunda saída é exibida primeiro) |
| **Pipe** | ` | ` | `%7c` |
| **AND** | `&&` | `%26%26` | Ambos (somente se o primeiro comando tiver sucesso) |
| **OR** | ` |  | ` |
| **Sub-Shell** | ``` | `%60%60` | Ambos (somente em Linux) |
| **Sub-Shell** | `$()` | `%24%28%29` | Ambos (somente em Linux) |

Podemos usar qualquer um desses operadores para injetar um comando adicional para que ambos ou apenas um dos comandos seja executado. Escrevemos nossa entrada esperada (por exemplo, um IP), em seguida, usamos qualquer um dos operadores acima e então escrevemos nosso novo comando.

**Dica:** Além dos operadores acima, existem alguns operadores exclusivos do Unix que funcionam em Linux e macOS, mas não funcionam no Windows, como envolver nosso comando injetado com crases duplas (``) ou com um operador de sub-shell (`$()`).

Em geral, para injeções básicas de comando, todos esses operadores podem ser usados para injeções de comando, independentemente da linguagem da aplicação web, framework ou servidor de back-end. Portanto, se estamos injetando em uma aplicação web PHP em um servidor Linux, ou uma aplicação .Net em um servidor Windows, ou uma aplicação NodeJS em um servidor macOS, nossas injeções devem funcionar independentemente.

**Nota:** A única exceção pode ser o ponto e vírgula `;`, que não funcionará se o comando estiver sendo executado com o Prompt de Comando do Windows (CMD), mas ainda funcionará se estiver sendo executado com o PowerShell do Windows.

Na próxima seção, tentaremos usar um dos operadores de injeção acima para explorar o exercício de verificação de host.