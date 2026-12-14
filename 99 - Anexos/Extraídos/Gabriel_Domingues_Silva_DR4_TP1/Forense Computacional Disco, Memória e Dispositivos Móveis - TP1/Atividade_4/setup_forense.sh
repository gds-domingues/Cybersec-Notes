#!/usr/bin/env bash
# setup_forense.sh — preparação controlada de estação Kali Linux.
# Uso: sudo bash setup_forense.sh
# Executar apenas em VM/estação autorizada, sem evidências originais conectadas.
set -Eeuo pipefail
umask 077

FORENSIC_USER="analista"
VOL_DIR="/opt/volatility3"
LOG_DIR="/var/log/setup-forense"
LOG_FILE="${LOG_DIR}/setup-$(date +%Y%m%d-%H%M%S).log"

log() { printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S%z')" "$*"; }
fatal() { log "ERRO: $*"; exit 1; }
trap 'rc=$?; log "Falha na linha ${LINENO}, codigo ${rc}"; exit "$rc"' ERR

[[ $EUID -eq 0 ]] || fatal "Execute com sudo."
[[ -f /etc/os-release ]] || fatal "Nao foi possivel identificar o sistema."
# shellcheck disable=SC1091
source /etc/os-release
[[ ${ID:-} == kali ]] || fatal "Este script foi preparado para Kali Linux."

install -d -m 0700 "$LOG_DIR"
touch "$LOG_FILE"
chmod 0600 "$LOG_FILE"
exec > >(tee -a "$LOG_FILE") 2>&1
log "Inicio da preparacao: ${PRETTY_NAME:-Kali Linux}"

# Evita executar o instalador em um sistema com midias removiveis conectadas.
log "ATENCAO: confirme que nenhuma evidencia original esta conectada."

log "Atualizando indices APT."
apt-get update

# Pacotes fundamentais sao obrigatorios; Autopsy e opcional conforme o repositorio.
BASE_PACKAGES=(sleuthkit foremost binwalk git python3 python3-venv python3-pip)
for pkg in "${BASE_PACKAGES[@]}"; do
    candidate=$(apt-cache policy "$pkg" | awk '/Candidate:/ {print $2; exit}')
    [[ -n $candidate && $candidate != '(none)' ]] || fatal "Pacote indisponivel: $pkg"
done
apt-get install -y "${BASE_PACKAGES[@]}"

candidate=$(apt-cache policy autopsy | awk '/Candidate:/ {print $2; exit}')
if [[ -n $candidate && $candidate != '(none)' ]]; then
    log "Instalando Autopsy disponivel no APT; validar edicao e versao."
    apt-get install -y autopsy
else
    log "Autopsy indisponivel no repositorio; instalacao manual deve seguir a documentacao oficial."
fi

log "Instalando Volatility 3 a partir do repositorio oficial."
if [[ ! -d "$VOL_DIR/.git" ]]; then
    [[ ! -e "$VOL_DIR" ]] || fatal "Destino $VOL_DIR existe sem repositorio Git."
    git clone --depth 1 https://github.com/volatilityfoundation/volatility3.git "$VOL_DIR"
else
    log "Repositorio existente preservado; nenhum git pull automatico."
fi
if [[ ! -x "$VOL_DIR/.venv/bin/python" ]]; then
    python3 -m venv "$VOL_DIR/.venv"
fi
"$VOL_DIR/.venv/bin/python" -m pip install "$VOL_DIR"
"$VOL_DIR/.venv/bin/python" "$VOL_DIR/vol.py" --help >/dev/null
cat > /usr/local/bin/volatility3 <<'EOF'
#!/usr/bin/env bash
exec /opt/volatility3/.venv/bin/python /opt/volatility3/vol.py "$@"
EOF
chmod 0755 /usr/local/bin/volatility3

log "Desativando swap ativo."
swapoff -a
# Edicao persistente e propositalmente manual para evitar alterar unidades
# de sistema nao previstas. Verificar fstab, systemd e zram apos reinicio.
if swapon --noheadings --show | grep -q .; then
    fatal "Ainda existe swap ativo; verificar configuracao."
fi
log "Swap desativado nesta sessao; persistencia requer validacao."

if ! id "$FORENSIC_USER" >/dev/null 2>&1; then
    useradd -m -s /bin/bash "$FORENSIC_USER"
    log "Usuario criado; defina senha manualmente: passwd $FORENSIC_USER"
else
    log "Usuario existente preservado."
fi
home=$(getent passwd "$FORENSIC_USER" | cut -d: -f6)
[[ -n $home && -d $home ]] || fatal "Home do usuario nao encontrada."
group=$(id -gn "$FORENSIC_USER")
for subdir in casos evidencias relatorios; do
    install -d -o "$FORENSIC_USER" -g "$group" -m 0700 "$home/$subdir"
done

# Evita sobrescrever configuracoes existentes do Thunar/Xfce.
xfce_dir="$home/.config/xfce4/xfconf/xfce-perchannel-xml"
install -d -o "$FORENSIC_USER" -g "$group" -m 0700 "$xfce_dir"
xfce_file="$xfce_dir/thunar-volman.xml"
if [[ ! -e $xfce_file ]]; then
    cat > "$xfce_file" <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<channel name="thunar-volman" version="1.0">
  <property name="automount-drives" type="bool" value="false"/>
  <property name="automount-media" type="bool" value="false"/>
  <property name="autobrowse" type="bool" value="false"/>
</channel>
EOF
    chown "$FORENSIC_USER:$group" "$xfce_file"
    chmod 0600 "$xfce_file"
else
    log "Configuracao Xfce existente preservada: revisar automount manualmente."
fi

versions="$LOG_DIR/versoes-$(date +%Y%m%d-%H%M%S).txt"
{
    echo '=== SISTEMA ==='; cat /etc/os-release
    echo '=== KERNEL ==='; uname -r
    echo '=== PACOTES ==='
    for pkg in autopsy sleuthkit foremost binwalk; do
        dpkg-query -W "$pkg" 2>/dev/null || echo "$pkg: nao instalado"
    done
    echo '=== VOLATILITY ==='
    "$VOL_DIR/.venv/bin/python" -m pip show volatility3
    echo '=== COMMIT VOLATILITY ==='
    git -C "$VOL_DIR" rev-parse HEAD
    echo '=== DIRETORIOS ==='
    stat -c '%A %U:%G %n' "$home/casos" "$home/evidencias" "$home/relatorios"
    echo '=== SWAP ==='
    swapon --show
} > "$versions"
chmod 0600 "$versions"

log "Preparacao concluida. Log: $LOG_FILE"
log "Inventario: $versions"
log "PENDENCIAS: validar automount e swap persistente, definir senha, reiniciar e testar bloqueio de escrita."
log "Nao conectar dispositivos originais sem medidas de preservacao adequadas."
