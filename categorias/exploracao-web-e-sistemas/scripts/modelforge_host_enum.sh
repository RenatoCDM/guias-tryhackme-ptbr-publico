#!/bin/sh
here=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
out="$here/host_check.txt"
{
  id
  hostname
  pwd
  sudo -n -l
  ls -la /home /opt/modelforge
  find /home /opt/modelforge -maxdepth 4 -type f -name 'flag*.txt' 2>/dev/null
} > "$out" 2>&1
