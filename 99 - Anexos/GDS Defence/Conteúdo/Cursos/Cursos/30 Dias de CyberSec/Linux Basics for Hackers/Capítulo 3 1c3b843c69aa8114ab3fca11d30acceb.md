# Capítulo 3

Tags: Analisando e Gerenciando Redes
Capítulo: 3

### Capítulo 3: Analisando e Gerenciando Redes

Entender redes é crucial para qualquer aspirante a hacker. Na maioria das situações, você estará hackeando algo através de uma rede, e um bom hacker precisa saber como se conectar e interagir com ela. Neste capítulo, veremos algumas ferramentas essenciais do Linux para analisar e gerenciar redes durante suas aventuras de hacking.

### Analisando Redes com o ifconfig

O comando `ifconfig` é uma das ferramentas mais básicas para examinar e interagir com interfaces de rede ativas. Você pode usá-lo para consultar suas conexões de rede ativas simplesmente digitando `ifconfig` no terminal. Experimente, e você verá uma saída semelhante à do **Listing 3-1**.

**Listing 3-1**: Usando o ifconfig para obter informações de rede.

```ruby
kali > ifconfig
eth0  Link encap:Ethernet  HWaddr 00:0c:29:ba:82:0f
      inet addr:192.168.181.131  Bcast:192.168.181.255  Mask:255.255.255.0
lo    Link encap:Local Loopback
      inet addr:127.0.0.1  Mask:255.0.0.0
wlan0 Link encap:Ethernet  HWaddr 00:c0:ca:3f:ee:02
```

O comando `ifconfig` mostra informações úteis sobre as interfaces de rede ativas no sistema. No topo da saída está o nome da primeira interface detectada, `eth0`, que representa a primeira conexão de rede com fio.

### Verificando Dispositivos de Rede Sem Fio com iwconfig

Se você tem um adaptador sem fio, pode usar o comando `iwconfig` para obter informações cruciais para hackear redes sem fio, como o endereço IP do adaptador, o endereço MAC e o modo de operação.

**Listing 3-2**: Usando iwconfig para obter informações sobre adaptadores sem fio.

```mathematica
kali > iwconfig
wlan0  IEEE 802.11bg  ESSID:off/any
       Mode:Managed  Access Point: Not Associated  Tx-Power=20 dBm
```

A saída nos diz que a única interface de rede com extensões sem fio é `wlan0`, e que está no modo gerenciado (Managed), ou seja, conectada a um ponto de acesso (AP).

### Alterando Suas Informações de Rede

Ser capaz de alterar seu endereço IP e outras informações de rede é uma habilidade útil porque ajudará a acessar outras redes, aparecendo como um dispositivo confiável. Isso é feito com o comando `ifconfig`.

**Exemplo**: Para atribuir o endereço IP 192.168.181.115 à interface `eth0`:

```
kali > ifconfig eth0 192.168.181.115
```

### Alterando o Endereço MAC

Você também pode usar `ifconfig` para alterar seu endereço MAC (ou HWaddr). O endereço MAC é globalmente único e é frequentemente usado como medida de segurança para manter hackers fora das redes.

**Exemplo**:

```
kali > ifconfig eth0 down
kali > ifconfig eth0 hw ether 00:11:22:33:44:55
kali > ifconfig eth0 up
```

### Atribuindo Novos Endereços IP do Servidor DHCP

Para solicitar um novo endereço IP de um servidor DHCP, use o comando `dhclient` seguido pela interface à qual deseja atribuir o endereço.

```
kali > dhclient eth0
```