# Ponte TCP por pipe nomeado SMB (modelo para laboratório)

O pivô Windows escuta em um pipe nomeado SMB. Para cada conexão TCP, o cliente
local abre dois handles autenticados no compartilhamento `IPC$` e oferece um
encaminhamento TCP local ou um servidor SOCKS5. O pivô resolve os destinos e
aceita apenas endereços IPv4 dentro do CIDR informado ao iniciar. O cliente
escuta somente em `127.0.0.1`.

## Preparar e enviar

Use uma sessão administrativa SMB autorizada e um cache Kerberos CIFS válido.
Execute os comandos abaixo a partir do diretório `scripts/`. Se o pivô só puder
ser alcançado por outro proxy, execute os comandos Python de envio e cliente
sob a configuração `proxychains4` desse proxy.

```bash
export KRB5CCNAME='<CIFS_CCACHE>'
python3 sq10_pipe_bridge_upload.py \
  --parent-ip '<PIVOT_IP>' --parent-name '<PIVOT_DNS_NAME>' \
  --username '<USER>' --domain '<AUTH_DOMAIN>' \
  --source sq10_pipe_bridge_parent.ps1 \
  --remote-path 'Temp\bridge.ps1'
```

No pivô, inicie o script enviado em uma sessão PowerShell elevada. Anote o PID
retornado por `Start-Process`.

```powershell
$bridge = Start-Process -FilePath powershell.exe `
  -ArgumentList '-NoProfile -ExecutionPolicy Bypass -File C:\Windows\Temp\bridge.ps1 -PipeName LABBRIDGE -AllowedCidr <TARGET_CIDR>' `
  -WindowStyle Hidden -PassThru
$bridge.Id
```

Inicie o servidor SOCKS5 local. Se necessário, execute este comando pela cadeia
de proxies que alcança o pivô.

```bash
export KRB5CCNAME='<CIFS_CCACHE>'
python3 sq10_pipe_bridge_kali.py \
  --parent-ip '<PIVOT_IP>' --parent-name '<PIVOT_DNS_NAME>' \
  --username '<USER>' --domain '<AUTH_DOMAIN>' --pipe-name LABBRIDGE \
  --socks <LOCAL_SOCKS_PORT>
```

O cliente também aceita `--listen <LOCAL_PORT> --target <TARGET_HOST>
--port <TARGET_PORT>` para encaminhar uma porta TCP fixa. Um programa que use
o servidor SOCKS pode apontar para esta configuração:

```text
strict_chain
proxy_dns
[ProxyList]
socks5 127.0.0.1 <LOCAL_SOCKS_PORT>
```

## Limpeza

Encerre o cliente Python local. No pivô, confirme que o PID anotado ainda
pertence ao script da ponte, encerre o processo e remova o arquivo enviado:

```powershell
$pidToStop = <SAVED_PID>
$process = Get-CimInstance Win32_Process -Filter "ProcessId=$pidToStop"
if ($process.CommandLine -like '*C:\Windows\Temp\bridge.ps1*') {
  Stop-Process -Id $pidToStop -Force
}
Remove-Item -LiteralPath 'C:\Windows\Temp\bridge.ps1' -Force
```