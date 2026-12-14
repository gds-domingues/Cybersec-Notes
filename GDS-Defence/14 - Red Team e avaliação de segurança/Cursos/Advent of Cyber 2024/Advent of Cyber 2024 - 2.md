---
tipo: curso
notion_id: 1c3b843c69aa811889e3dc58bcacceba
fonte_url: https://app.notion.com/p/1c3b843c69aa811889e3dc58bcacceba
titulo_original: '2'
caminho_original:
- GDS Defence
- Cursos
- Advent of Cyber 2024
- Desafios
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.939Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/pratica
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Advent of Cyber 2024/Desafios/2 1c3b843c69aa811889e3dc58bcacceba.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Advent of Cyber 2024
modulo: Aulas e materiais
---
# Advent of Cyber 2024 - 2

[[14 - Red Team e avaliação de segurança/Cursos/Advent of Cyber 2024/00 - Curso - Advent of Cyber 2024#Aulas e materiais|Advent of Cyber 2024]]

Nome: One man's false positive is another man's potpourri.
Team: Blue

# A História

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730369227263.png)

novamente a época mais maravilhosa do ano, mas também o dia mais estressante para a equipe do Centro de Operações de Segurança (SOC) de Wareville. Apesar dos inúmeros alertas gerados pelas novas regras ruidosas implementadas, os analistas do SOC de Wareville têm processado esses alertas sem parar para garantir a segurança da cidade.

No entanto, os analistas do SOC estão se esgotando com toda a carga de trabalho necessária antes do Natal. Inúmeros casos abertos ainda estão pendentes, e alertas semelhantes continuam sendo disparados repetidamente, levando-os a considerar a possibilidade de falsos positivos em meio a toda essa bagunça.

Agora, ajude a incrível equipe do SOC de Wareville a analisar os alertas para determinar se o boato é verdadeiro—se o Prefeito Malware está realmente instigando o caos na cidade.

## **Positivos Verdadeiros ou Falsos Positivos?**

Em um SOC, eventos de diferentes dispositivos são enviados ao SIEM, que é a fonte única de verdade onde todas as informações e eventos são agregados. Certas regras (regras de Engenharia de Detecção) são definidas para identificar atividades maliciosas ou suspeitas a partir desses eventos. Se um evento ou conjunto de eventos atende às condições de uma regra, ele dispara um alerta. Um analista do SOC então analisa o alerta para identificar se ele é um Positivo Verdadeiro (True Positive - TP) ou um Falso Positivo (False Positive - FP). Um alerta é considerado TP se contiver atividade maliciosa real. Por outro lado, se o alerta for disparado por uma atividade que não é realmente maliciosa, ele é considerado FP. Isso pode parecer muito simples na teoria, mas, na prática, separar TPs de FPs pode ser uma tarefa tediosa. Às vezes, pode ser muito confuso diferenciar entre um atacante e um administrador de sistemas.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730369255180.png)

## **Tomando uma Decisão**

Embora seja confuso diferenciar entre Positivos Verdadeiros (TPs) e Falsos Positivos (FPs), é crucial acertar nessa identificação. Se um TP for erroneamente classificado como um FP, isso pode levar a um impacto significativo devido a um ataque cibernético não detectado. Por outro lado, se um FP for erroneamente classificado como um TP, tempo precioso será gasto analisando um FP, o que pode resultar em menos atenção a um ataque real. Então, como podemos garantir que realizamos esse trabalho crucial de forma eficaz? Podemos usar os seguintes pontos para nos guiar:

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730369772259.png)

**Usando o Superpoder do SOC**

O SOC possui um superpoder. Quando não têm certeza se uma atividade foi realizada por um ator malicioso ou por um usuário legítimo, eles podem simplesmente confirmar com o usuário. Esse privilégio não está disponível para o atacante. Por outro lado, um analista do SOC pode enviar um e-mail ou ligar para a pessoa relevante para obter a confirmação de uma determinada atividade. Em organizações maduras, qualquer mudança que possa disparar um alerta no SOC geralmente exige que Solicitações de Mudança (Change Requests) sejam criadas e aprovadas através do processo de gestão de mudanças de TI. Dependendo do processo, a equipe do SOC pode solicitar que os usuários compartilhem os detalhes da Solicitação de Mudança para confirmação. Certamente, se for uma atividade legítima e aprovada, deve haver uma Solicitação de Mudança aprovada.

**Contexto**

Embora pareça que usar o superpoder do SOC torna tudo muito fácil, nem sempre é o caso. Existem situações que podem atuar como "Kryptonita" para o superpoder do SOC:

- Se a organização não tiver um processo de solicitação de mudança implementado.
- A atividade realizada estava fora do escopo da solicitação de mudança ou era diferente da mudança aprovada.
- A atividade disparou um alerta, como copiar arquivos para um determinado local, carregar um arquivo em algum site ou uma tentativa de login fracassada em um sistema.
- Uma ameaça interna realizou uma atividade que não estava autorizada a realizar, intencionalmente ou não.
- Um usuário realizou uma atividade maliciosa após ser alvo de engenharia social por um ator de ameaça.

Em tais cenários, é muito importante que o analista do SOC compreenda o contexto da atividade e tome uma decisão baseada em suas habilidades de análise e conhecimento de segurança. Durante essa análise, o analista pode observar o comportamento anterior do usuário ou a prevalência de um determinado evento ou artefato em toda a organização ou em um departamento específico. Por exemplo, se um usuário da equipe de rede está usando o Wireshark, é provável que outros usuários da mesma equipe também usem o Wireshark. No entanto, a presença do Wireshark em uma máquina pertencente a alguém do RH ou das finanças deve, com razão, levantar suspeitas.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730370031153.png)

**Correlação**

Ao construir o contexto, o analista deve correlacionar diferentes eventos para criar uma história ou uma linha do tempo. A correlação envolve o uso de eventos passados e futuros para recriar a sequência dos acontecimentos. Durante o processo de correlação, é importante registrar certos artefatos importantes que podem ser utilizados para conectar os pontos. Esses artefatos podem incluir endereços IP, nomes de máquinas, nomes de usuários, hashes, caminhos de arquivos, entre outros.

A correlação exige muita criação de hipóteses e a garantia de que as evidências apoiem essas hipóteses. Uma hipótese pode ser, por exemplo, que o usuário baixou malware de um domínio falsificado. As evidências para sustentar essa hipótese podem ser registros de proxy que indiquem que um site foi acessado, o site utilizava um nome de domínio falsificado, e um arquivo específico foi baixado daquele site.

Agora, suponha que desejamos identificar se o malware foi executado por meio de uma vulnerabilidade em um aplicativo ou se o usuário o executou intencionalmente. Para isso, podemos analisar o processo pai do malware e os parâmetros da linha de comando usados para executá-lo. Se o processo pai for o **Windows Explorer**, podemos presumir que o usuário executou o malware intencionalmente (ou foi enganado por engenharia social). Por outro lado, se o processo pai for um navegador da web ou um processador de texto, podemos assumir que o malware não foi executado intencionalmente, mas sim devido a uma vulnerabilidade no referido aplicativo.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730369457912.png)

## **É um TP ou um FP?**

Assim como em todo SOC, os analistas do SOC de Wareville também precisam diferenciar Positivos Verdadeiros (TPs) de Falsos Positivos (FPs). Essa tarefa torna-se especialmente difícil próximo ao Natal, quando os analistas enfrentam fadiga de alertas. Nesses momentos, há altas chances de classificação incorreta de TPs como FPs e vice-versa. Por isso, os analistas apreciam qualquer ajuda que possam receber nesse período crítico. Para piorar a situação, o gabinete do Prefeito enviou aos analistas um alerta informando sobre múltiplos comandos PowerShell codificados sendo executados nos sistemas. Talvez possamos ajudar com isso.

**Detalhes da Conexão**

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730218395891.png)

To help the analysts, we must start the Elastic SIEM in the attached VM by clicking the **Start Machine** button below. The instance takes **5 minutes** to initialise and for the Elastic login page to appear.

Start Machine

Once the machine is up and running, we can connect to the Elastic SIEM by visiting [https://MACHINE_IP.p.thmlabs.com](https://10-10-250-35.p.thmlabs.com/) in your browser using the following credentials:

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/0cbfa0d0f3a7f16cefa9fddd04b6de8d.png)

| **URL** | https://MACHINE_IP.p.thmlabs.com |
| --- | --- |
| **Username** | elastic |
| **Password** | elastic |

Once we log in, we can click the menu in the top-left corner and go to the **`Discover`** tab to see the events.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730130654839.png)

According to the alert sent by the Mayor's office, the activity occurred on Dec 1st, 2024, between 0900 and 0930. We can set this as our time window by clicking the timeframe settings in the upper-right corner. Note that we need to click the **Absolute** tab and set the exact timeframe we want to view. Lastly, click the **Update** button to apply the changes.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730130936812.png)

After updating the settings, we see 21 events in the mentioned timeframe.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/61306d87a330ed00419e22e7/room-content/61306d87a330ed00419e22e7-1728231315005.png)

In their current form, these events don't look very easily readable. We can use the fields in the left pane to add columns to the results and make them more readable. Hovering on the field name in the left pane will allow adding that field as a column, as shown below.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/61306d87a330ed00419e22e7/room-content/61306d87a330ed00419e22e7-1728121458086.png)

Since we are looking for events related to PowerShell, we would like to know the following details about the logs.

- The hostname where the command was run. We can use the **`host.hostname`** field as a column for that.
- The user who performed the activity. We can add the **`user.name`** field as a column for this information.
- We will add the **`event.category`** field to ensure we are looking at the correct event category.
- To know the actual commands run using PowerShell, we can add the **`process.command_line`** field.
- Finally, to know if the activity succeeded, we will add the **`event.outcome`** field.

Once we have added these fields as columns, we will see the results in a format like this.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/61306d87a330ed00419e22e7/room-content/61306d87a330ed00419e22e7-1728231315014.png)

Interesting! So, it looks like someone ran the same encoded PowerShell command on multiple machines. Another thing to note here is that before each execution of the PowerShell command, we see an authentication event, which was successful.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730132203152.png)

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730369342463.png)

This activity is observed individually on each machine, and the time difference between the login and PowerShell commands looks very precise. Best practices dictate that named accounts are used for any kind of administrator activity so that there is accountability and attribution for each administrative activity performed. The usage of a generic admin account here also seems suspicious. On asking, the analysts informed us that this account is used by two administrators who were not in the office when this activity occurred. Hmmm, something is definitely not right. Are these some of Glitch's shenanigans? Is Christmas in danger? We need to find out who ran these commands.

Let's also add the **`source.ip`** field as a column to find out who ran the PowerShell commands.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730132260949.png)

Since the **`source.ip`** field is only available for the authentication events, we can filter out the process events to see if there is a pattern.  To do that, we can hover over the **`event.category`** field in one of the process events. We will see the option to filter only for this value (+ sign) or filter out the value (- sign), as seen below. Let's filter for authentication events by clicking the plus (+) sign beside it to show only those in the results.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/61306d87a330ed00419e22e7/room-content/61306d87a330ed00419e22e7-1728123886843.png)

As a result, you can see that the output only renders the authentication events. Since the result does not give useful insights, let's remove it for now. You can do this by clicking the **`x`** beside the filter.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730133793388.png)

Since the timeframe we previously used was for the PowerShell events, and the authentication events might have been coming from before that, we will need to expand the search to understand the context and the historical events for this user. Let's see if we have any events from the user from the 29th of November to the 1st of December. Updating the time filter for these days, the results look like this.

**Note: Remember to remove the `event.category` filter before this step.**

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730133980599.png)

Woah, there have been more than 6800 events in these three days, and we see a spike at the end of the logs. However, even though we used the time filter for the day end on the 1st of December, we see no events after successful PowerShell execution. There have also been a lot more authentication events in the previous days than on the 1st of December.

To understand the events further, let's filter for our **`user.name`** with **`service_admin`** and **`source.ip`** with **`10.0.11.11`** to narrow our search.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/61306d87a330ed00419e22e7/room-content/61306d87a330ed00419e22e7-1728233609356.png)

Uh-oh! It looks like all these events have been coming from the same user and the same IP address. We definitely need to investigate further. This also does not explain the spike. Let's filter for authentication events first by clicking the plus (+) button beside it.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730134648151.png)

Moreover, let's filter out the Source IP here to see if we can find the IP address that caused the spike. This can be done by clicking the minus (-) button beside it.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730134648084.png)

After applying the filters, the expected result will be similar to the image below.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730134858251.png)

Scrolling down, we see many events for failed logins. We also see that the IP address for the spike (ending in **.255.1**) differs from the one we saw for the events continuously coming in the previous days (10.0.11.11). The analysts have previously investigated this and found that a script with expired credentials was causing this issue. However, that script was updated with a fresh set of credentials. Anyhow, this might just be another script. Let's find out.

Let's remove the **`source IP`** filter so we can focus on authentication events close to the spike. After applying the new filter, we see that the failed logins stopped a little while after the successful login from the new IP.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730135308423.png)

Our suspicions are rising. It seems that someone tried a brute-force attack on December 1st, as shown by the same filters applied above.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730135585773.png)

The results also showed that they succeeded with the brute-force attempt because of the successful authentication attempt and quickly ran some PowerShell commands on the affected machines. Once the PowerShell commands were run, we didn't see any further login attempts. This looks like a TP, and there needs to be an escalation so that McSkidy can help us respond to this incident.

## **Christmas in Danger?**

The alarms have gone off, and McSkidy has been called to help take this incident further. The analysts have briefed McSkidy about the incident. McSkidy observed that nobody had actually looked at what the PowerShell command contained. Since the command was encoded, it needs to be decoded. McSkidy changed the filters with **`event.category: process`** to take a deeper look at the PowerShell commands.

We can see the PowerShell command in the **`process.command_line`** field.

**`C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe -EncodedCommand SQBuAHMAdABhAGwAbAAtAFcAaQBuAGQAbwB3AHMAVQBwAGQAYQB0AGUAIAAtAEEAYwBjAGUAcAB0AEEAbABsACAALQBBAHUAdABvAFIAZQBiAG8AbwB0AA==`**

McSkidy knows that Encoded PowerShell commands are generally Base64 Encoded and can be decoded using tools such as [CyberChef](https://gchq.github.io/CyberChef/). Since the command might contain some sensitive information and, therefore, must not be submitted on a public portal, McSkidy spins up her own instance of CyberChef hosted locally. McSkidy started by pasting the encoded part of the command in the Input pane in CyberChef.

Since it is a Base64 encoded command, McSkidy used two recipes, named **`FromBase64`** and **`Decode text`** from the left pane. Note that McSkidy configured the **Decode text** to **UTF-16LE (1200)** since it is the encoding used by PowerShell for Base64.

The result provided a sigh of relief to McSkidy, who had feared that the Christmas had been ruined. Someone had come in to help McSkidy and the team secure their defences, but who?

## **Villain or Hero?**

McSkidy further analysed the secret hero and came to a startling revelation. The credentials for the script in the machines that ran the Windows updates were outdated. Someone brute-forced the systems and fixed the credentials after successfully logging in. This was evident from the fact that each executed PowerShell command was preceded by a successful login from the same Source IP, causing failed logins over the past few days. And what's even more startling? It was Glitch who accessed **ADM-01** and fixed the credentials after McSkidy confirmed who owned the IP address.

This meant that the people of Wareville had misunderstood Glitch, who was just trying to help shore up the defences. But if Glitch was the one helping the defences, who was trying to sabotage it? Was it the Mayor who informed the SOC about these 'suspicious' PowerShell commands? Just like alerts aren't always what they seem in a SOC, so was the case here at Wareville with people. As hard as it was to differentiate between a TP and an FP, so was the case with the Mayor and Glitch. However, McSkidy can perhaps use the evidence-based deduction skills learned in a SOC to make this difference easier for the people of Wareville.

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/5dbea226085ab6182a2ee0f7-1730136203704.png)
