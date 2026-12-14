# Back End Servers

Tags: Back End Components
Página: 11

Um servidor back-end é o hardware e o sistema operacional nos bastidores que hospeda todas as aplicações necessárias para executar o aplicativo da web. É o sistema real que executa todos os processos e realiza todas as tarefas que compõem o aplicativo da web inteiro. O servidor back-end se encaixaria na camada de acesso a dados.

**Software**
O servidor back-end contém os outros 3 componentes do back-end:

- Servidor Web
- Banco de Dados
- Framework de Desenvolvimento

Outros componentes de software no servidor back-end podem incluir hipervisores, containers e WAFs.

Existem muitas combinações populares de "stacks" para servidores back-end, que contêm um conjunto específico de componentes back-end. Alguns exemplos comuns incluem:

| **Combinations** | **Components** |
| --- | --- |
| [LAMP](https://en.wikipedia.org/wiki/LAMP_(software_bundle)) | `Linux`, `Apache`, `MySQL`, and `PHP`. |
| [WAMP](https://en.wikipedia.org/wiki/LAMP_(software_bundle)#WAMP) | `Windows`, `Apache`, `MySQL`, and `PHP`. |
| [WINS](https://en.wikipedia.org/wiki/Solution_stack) | `Windows`, `IIS`, `.NET`, and `SQL Server` |
| [MAMP](https://en.wikipedia.org/wiki/MAMP) | `macOS`, `Apache`, `MySQL`, and `PHP`. |
| [XAMPP](https://en.wikipedia.org/wiki/XAMPP) | Cross-Platform, `Apache`, `MySQL`, and `PHP/PERL`. |

Podemos encontrar uma lista abrangente de Pilhas de Soluções Web neste [artigo](https://en.wikipedia.org/wiki/Solution_stack).

**Hardware**
O servidor back-end contém todo o hardware necessário. As capacidades de potência e desempenho desse hardware determinam o quão estável e responsivo será o aplicativo da web. Como discutido anteriormente na seção de Arquitetura, muitas arquiteturas, especialmente para aplicativos da web enormes, são projetadas para distribuir sua carga em muitos servidores back-end que trabalham coletivamente para realizar as mesmas tarefas e entregar o aplicativo da web ao usuário final. Os aplicativos da web não precisam ser executados diretamente em um único servidor back-end, mas podem utilizar centros de dados e serviços de hospedagem em nuvem que fornecem hosts virtuais para o aplicativo da web.