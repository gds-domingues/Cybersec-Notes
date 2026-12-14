# Instalando o Nmap

Capítulo: 2
Parte: 1
Tópico: Introdução ao Nmap

### **Pré-requisitos**

O Nmap é compatível com os principais sistemas operacionais, incluindo Linux, macOS e Windows. Certifique-se de ter permissões administrativas, pois alguns escaneamentos requerem acesso privilegiado.

### **Instalação no Linux**

Na maioria das distribuições Linux, o Nmap pode ser instalado diretamente do gerenciador de pacotes:

```bash
# Debian/Ubuntu
sudo apt update && sudo apt install nmap -y

# Fedora/CentOS/RHEL
sudo dnf install nmap
```

### **Instalação no macOS**

O Nmap pode ser instalado via o **Homebrew**:

```bash
brew install nmap
```

### **Instalação no Windows**

1. Acesse o site oficial: [https://nmap.org](https://nmap.org/).
2. Baixe o instalador correspondente ao Windows.
3. Siga o assistente de instalação e adicione o Nmap ao PATH para facilitar o uso no terminal.

### **Verificando a instalação**

Depois de instalar, abra o terminal e execute:

```bash
nmap --version
```

Você verá a versão instalada e informações adicionais.