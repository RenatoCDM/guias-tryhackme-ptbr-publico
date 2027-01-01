# The Waiting Room

- Sala: [TryHackMe - The Waiting Room](https://tryhackme.com/room/thewaitingroom)
- Categoria: forense, criptografia e engenharia reversa
- Técnicas: análise de email e OneNote, caracteres Unicode de controle, Sysmon, HTTP e RC4.

## Preparação

Inicie somente a **Lab Machine**. Os artefatos ficam em `~/Desktop/artifacts`: `vendor.eml`, `Sysmon-incident.evtx` e `incident.pcap`. Use a Kali local conectada à rede do TryHackMe. Para copiá-los sem executar o anexo, abra um terminal no desktop da Lab Machine e disponibilize apenas essa pasta temporariamente:

```bash
cd ~/Desktop/artifacts
python3 -m http.server 8888 --bind 0.0.0.0
```

Na Kali, substitua o IP pelo mostrado na sala:

```bash
export IP='<IP_DA_LAB>'
mkdir -p waiting-room && cd waiting-room
for name in vendor.eml Sysmon-incident.evtx incident.pcap; do
    curl -fsS "http://$IP:8888/$name" -o "$name"
done
```

Interrompa o servidor temporário com `Ctrl+C` depois da cópia. Para executar o [auxiliar de análise](scripts/the_waiting_room_analyze.py), instale as dependências em um ambiente isolado da Kali:

```bash
python3 -m venv .venv
.venv/bin/pip install one-extract python-evtx
sudo apt install tshark
export ANALYZER='<CAMINHO_PARA>/the_waiting_room_analyze.py'
.venv/bin/python "$ANALYZER" vendor.eml Sysmon-incident.evtx incident.pcap
```

Baixe o auxiliar pelo link ao final deste guia e substitua `<CAMINHO_PARA>` pelo diretório onde o salvou. O auxiliar extrai o anexo para uma pasta temporária, analisa os logs e a captura, e **não executa** o HTA ou o JavaScript. Ele imprime o resultado de cada pergunta para conferência.

## Tarefa 1, pergunta 1 - What is the SHA-256 hash of the embedded attachment that initiated the suspicious activity?

Abra `vendor.eml` como mensagem MIME e extraia seu anexo `Remittance.one`, de tipo `application/onenote`. Use `one-extract --extract-files --output-directory <DIRETORIO> Remittance.one` para separar os objetos embutidos. Identifique com `file` o objeto que começa com `<hta:application` e calcule **seu** SHA-256 com `sha256sum`. O hash do contêiner `.one` é diferente do hash solicitado. O auxiliar faz essa seleção e imprime `Q1 embedded HTA SHA-256`.

Resposta: `e3e...`

## Tarefa 1, pergunta 2 - Which Unicode code point was used to disguise that attachment’s displayed filename?

Inspecione a representação Unicode do nome do objeto HTA armazenado em `Remittance.one`. O nome contém `Remittance_` seguido de um caractere de controle antes de `fdp.hta`. Esse caractere altera a ordem visual do restante do nome; a saída `Q2 original filename` do auxiliar o mostra com escape Unicode, e `Q2 Unicode control` fornece o ponto de código. O evento de execução do HTA no Sysmon confirma o mesmo nome.

Resposta: `U+2...`

## Tarefa 1, pergunta 3 - Which hostname served the downloaded stage?

Leia o HTA extraído como texto. Ele guarda uma lista de strings em hexadecimal e a função `value()` aplica XOR com `57` a cada byte. Decodifique a entrada que começa com `http://` depois dessa transformação. Correlacione a URL com a requisição GET na captura:

```bash
tshark -r incident.pcap -Y 'http.request' -T fields \
  -e http.request.method -e http.host -e http.request.uri
```

Informe somente o hostname, sem porta nem caminho. O auxiliar o imprime em `Q3 hostname`.

Resposta: `por...`

## Tarefa 1, pergunta 4 - What was the process ID of the interpreter that executed the downloaded script?

No `Sysmon-incident.evtx`, filtre eventos Sysmon **ID 1**, de criação de processo. Localize `cscript.exe` com `receipt.js` no campo `CommandLine` e leia `ProcessId` desse mesmo evento. Não use o PID de `mshta.exe`: ele abriu o anexo inicial, enquanto `cscript.exe` interpretou o estágio baixado. O auxiliar correlaciona `Image` e `CommandLine` e imprime `Q4 interpreter PID`.

Resposta: `1...`

## Tarefa 1, pergunta 5 - What encryption key protected the document transferred from the workstation?

No HTA, acompanhe `h=value(9)` e a conversão de `h` de hexadecimal para bytes. Esses bytes alimentam a função de cifra de fluxo usada pelo estágio; a função implementa o algoritmo RC4. Copie a string hexadecimal decodificada, não o índice nem a representação em Base64 do tráfego. O auxiliar imprime `Q5 RC4 key (hex)`.

Resposta: `3c7...`

## Tarefa 1, pergunta 6 - What is the SHA-256 hash of the document transferred from the workstation?

Na captura, localize o POST para `/api/receipt`. O corpo HTTP é JSON; `document` identifica o CSV enviado e `data` contém os bytes cifrados em Base64. Extraia o corpo, decodifique Base64, aplique RC4 com a chave da pergunta anterior e calcule o SHA-256 do CSV reconstruído. Confira o cabeçalho `invoice,vendor,due_date,amount,currency,account,status` antes de usar o hash. O auxiliar realiza essas etapas e imprime `Q6 transferred document SHA-256`.

Resposta: `c19...`

## Arquivos auxiliares

- [the_waiting_room_analyze.py](scripts/the_waiting_room_analyze.py): extrai o anexo OneNote, decodifica o HTA, correlaciona o processo Sysmon e reconstrói o CSV a partir do POST HTTP para calcular as seis respostas.
