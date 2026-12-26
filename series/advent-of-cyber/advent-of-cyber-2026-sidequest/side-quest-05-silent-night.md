# Side Quest 5 - Silent Night

Guia da sala [SQ5: Silent Night](https://tryhackme.com/room/sq5-silent-night-h2rt6drm). A investigação combina uma imagem de memória do Windows com uma captura de rede. O programa `DepotView.exe` revela o domínio consultado pela vítima, mas a chave necessária para abrir a resposta do servidor fica na DLL `VERSION.dll` carregada pelo programa. O tráfego TLS usa uma chave RSA fraca, cujos fatores podem ser recuperados por Fermat.

Use a AttackBox ou uma máquina Kali conectada à VPN do TryHackMe. A máquina própria é conveniente para manter os arquivos e o histórico dos comandos. A VM Windows da sala fornece as ferramentas e os dois artefatos originais. O script [sq5_recover.py](scripts/sq5_recover.py) automatiza as etapas de reconstrução depois que você extrair o dump do processo e copiar a captura.

## 1. Obter os artefatos da VM

Inicie a Lab Machine e copie o endereço IP mostrado na página. As credenciais RDP aparecem na própria sala. Prepare uma pasta na Kali e conecte-se, compartilhando essa pasta com a VM:

```bash
mkdir -p ~/sq5-silent-night
cd ~/sq5-silent-night
export TARGET='IP_DA_LAB_MACHINE'
xfreerdp /v:"$TARGET" /u:Administrator /cert:tofu \
  /drive:sq5,"$PWD"
```

Na VM, abra o PowerShell. Os arquivos de evidência ficam em `C:\Users\Administrator\Desktop\artifacts`. Copie a captura para a pasta compartilhada:

```powershell
$evidence = 'C:\Users\Administrator\Desktop\artifacts'
Get-ChildItem -LiteralPath $evidence | Select-Object Name,Length
Copy-Item -LiteralPath "$evidence\capture.pcapng" `
    -Destination '\\tsclient\sq5\capture.pcapng'
```

O dump `memory.mem` tem vários gigabytes. Não é preciso transferi-lo inteiro: use o Volatility instalado em `C:\Users\Administrator\Desktop\tools\volatility3-2.28.2` para extrair somente a memória do processo pertinente.

## 2. Identificar o programa e a DLL carregada

Na VM, execute:

```powershell
$vol = 'C:\Users\Administrator\Desktop\tools\volatility3-2.28.2\vol.py'
python $vol -f "$evidence\memory.mem" windows.pslist |
    Select-String 'DepotView.exe'
```

Anote o PID de `DepotView.exe`. Na imagem fornecida, ele foi `8844`, mas confirme o valor no seu resultado. A lista de DLLs mostra uma `VERSION.dll` no diretório do próprio aplicativo, em vez da cópia normal de `C:\Windows\System32`:

```powershell
$pidDepot = 8844  # substitua pelo PID encontrado
python $vol -f "$evidence\memory.mem" windows.dlllist --pid $pidDepot |
    Select-String 'VERSION.dll|DepotView.exe'
```

Extraia o espaço de endereços desse processo. O Volatility grava `pid.<PID>.dmp` no diretório atual. Em seguida, copie o arquivo para a Kali:

```powershell
Set-Location 'C:\Users\Administrator\Desktop\tools'
python $vol -f "$evidence\memory.mem" windows.memmap `
    --pid $pidDepot --dump
Copy-Item -LiteralPath "pid.$pidDepot.dmp" `
    -Destination "\\tsclient\sq5\pid.$pidDepot.dmp"
```

Na Kali, confirme os dois indícios deixados no dump. O ambiente do processo guarda `DEPOT_SESSION`, e a DLL consulta um campo de versão chamado `DepotToken`:

```bash
strings -a -el "pid.$pidDepot.dmp" | grep 'DEPOT_SESSION='
strings -a -el "pid.$pidDepot.dmp" | grep 'DepotToken'
```

O script localiza a imagem PE da `VERSION.dll` dentro do dump. Se quiser acompanhar manualmente, procure a assinatura `MZ` anterior à cadeia UTF-16LE `\StringFileInfo\040904b0\DepotToken`, confirme a assinatura `PE\0\0` no deslocamento indicado pelo cabeçalho e abra a DLL reconstruída em um desmontador. A função `VerQueryValueW` dessa DLL procura `DepotToken`. Quando o campo não existe, lê `DEPOT_SESSION` e aplica XOR a 23 bytes de `.rdata`, repetindo os bytes da sessão como chave. O resultado é a primeira parte da prova.

## 3. Localizar e decifrar a conexão TLS

Na Kali, filtre os nomes SNI da captura:

```bash
tshark -r capture.pcapng -Y tls.handshake.extensions_server_name \
  -T fields -e ip.dst -e tls.handshake.extensions_server_name |
  grep 'silent-night.thm'
```

O domínio também aparece em uma cadeia do executável. A conexão usa TLS 1.2 com `TLS_RSA_WITH_AES_128_GCM_SHA256`. Extraia o certificado do servidor para examinar sua chave pública:

```bash
tshark -r capture.pcapng \
  -Y 'tls.handshake.type==11 && ip.addr==192.168.1.141' \
  -T fields -e tls.handshake.certificate | \
  xxd -r -p | openssl x509 -inform DER -noout -text
```

O certificado apresenta um módulo RSA de 1024 bits cujos fatores primos estão próximos. Para um módulo `n = p × q`, calcule `a = ceil(sqrt(n))` e `b = sqrt(a² - n)`. Quando `b` é inteiro, `p = a - b` e `q = a + b`. Neste caso, a primeira tentativa já produz fatores válidos. Com `e = 65537`, derive `d = e⁻¹ mod ((p-1)(q-1))` e reconstrua a chave privada. Isso permite decifrar o pré-segredo da mensagem `Client Key Exchange`.

O ClientHello e o ServerHello anunciam a extensão TLS `23`, **Extended Master Secret**. Portanto, o segredo mestre é `PRF(pre_master, "extended master secret", SHA256(handshake_messages), 48)`, onde `handshake_messages` concatena as mensagens de handshake até `Client Key Exchange`, sem cabeçalhos dos registros TLS. Gere uma linha `CLIENT_RANDOM` para o `SSLKEYLOGFILE` e peça ao Tshark que decifre o fluxo HTTP. O script executa exatamente essas operações:

```bash
python3 -m pip install cryptography
python3 sq5_recover.py "pid.$pidDepot.dmp" capture.pcapng
```

Copie o [script](scripts/sq5_recover.py) para o diretório de trabalho antes de executá-lo. Ele procura o certificado pelo nome `silent-night.thm`, fatora o módulo, reconstrói o segredo TLS e lê a resposta HTTP. Os arquivos de chave são temporários e não precisam ser copiados para o repositório.

## 4. Abrir o manifesto e formar a prova

Depois da decifração TLS, a requisição é `GET /manifest/latest`. A resposta é JSON com os campos `cipher`, `key`, `encoding` e `sealed`. Eles indicam RC4, a chave chamada `depot token`, e dados codificados em hexadecimal. O `DepotToken` obtido na etapa 2 é a chave RC4: decodifique `sealed` de hex para bytes, aplique RC4 e concatene o texto resultante à primeira parte. O script imprime a prova reconstruída para você inserir na única pergunta da sala.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What is the flag? | `THM{Th3...}` |

## Arquivos auxiliares

- [sq5_recover.py](scripts/sq5_recover.py) - reconstrói a DLL do dump, decifra o fluxo TLS da captura e recupera a prova a partir dos artefatos da sala.

[Voltar ao índice das Side Quests](README.md)
