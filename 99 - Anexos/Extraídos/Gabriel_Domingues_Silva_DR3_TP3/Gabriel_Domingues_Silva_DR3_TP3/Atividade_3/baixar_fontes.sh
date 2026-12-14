#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p Originais
for n in btsnoop_hci_samsung_1.log btsnoop_hci_samsung_2.log btsnoop_hci_smartron.log; do
  curl -fL "https://raw.githubusercontent.com/Meshers/pyshark-analyser/master/$n" -o "Originais/$n"
done
curl -fL https://raw.githubusercontent.com/homewsn/bsniffhub/master/examples/lp-justworks.pcap -o Originais/lp-justworks.pcap
editcap -F pcap Originais/btsnoop_hci_samsung_1.log captura_bluetooth.pcap
cp Originais/lp-justworks.pcap ble_referencia.pcap
sha256sum Originais/* captura_bluetooth.pcap ble_referencia.pcap > SHA256SUMS_FONTES
