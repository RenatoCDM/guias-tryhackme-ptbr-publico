# Dunkle Materie

[Sala na TryHackMe](https://tryhackme.com/room/dunklematerieptxc9) · Challenge · ProcDOT, Procmon, PCAP e ransomware

## Preparação

Inicie a Lab Machine e abra o ProcDOT. Importe o CSV do Procmon e o PCAP fornecidos pela sala, habilitando processos, arquivos, registro e conexões de rede no grafo. Compare os registros do Procmon com os pacotes no Wireshark; preserve a ordem cronológica dos eventos. O executável suspeito imita um processo do Explorer, com grafia alterada, e aparece no diretório temporário do usuário de vendas.

## Resolução

### Tarefa 1, pergunta 1 - Provide the two PIDs spawned from the malicious executable. (In the order as they appear in the analysis tool)

Selecione o executável suspeito em **Launcher** no ProcDOT. Expanda o nó de criação de processos e anote os PIDs das duas instâncias exibidas, na ordem em que a ferramenta as apresenta. Confirme a relação de pai e filho nos eventos `Process Create` do CSV antes de enviar a dupla separada por vírgula.

Resposta: `864...`

### Tarefa 1, pergunta 2 - Provide the full path where the ransomware initially got executed? (Include the full path in your answer)

No CSV do Procmon, filtre o primeiro `Process Create` do executável identificado pelo PID e leia a coluna `Path`. Use a primeira execução, não a cópia subsequente em outro diretório, e copie o caminho completo com a unidade de disco.

Resposta: `C:\...`

### Tarefa 1, pergunta 3 - This ransomware transfers the information about the compromised system and the encryption results to two domains over HTTP POST. What are the two C2 domains? (no space in the answer)

No ProcDOT, siga as arestas de rede das duas instâncias até as requisições HTTP POST. No Wireshark, filtre `http.request.method == "POST"` e leia o cabeçalho `Host` de cada fluxo. Compare os dois nomes com as consultas DNS do PCAP e envie-os na ordem observada, separados por vírgula e sem espaço.

Resposta: `moj...`

### Tarefa 1, pergunta 4 - What are the IPs of the malicious domains? (no space in the answer)

Para cada domínio da pergunta anterior, encontre a resposta DNS correspondente no PCAP e confirme o endereço `ip.dst` da conexão HTTP POST. Faça a associação domínio → IP pelo tráfego capturado, pois uma resolução DNS atual pode ter mudado. Envie os dois IPs na mesma ordem dos domínios, separados por vírgula.

Resposta: `146...`

### Tarefa 1, pergunta 5 - Provide the user-agent used to transfer the encrypted data to the C2 channel.

Escolha uma das requisições POST de exfiltração no Wireshark e use **Follow TCP Stream**. Leia o cabeçalho `User-Agent` na requisição, preservando versão, barras e pontuação exatamente como aparecem no pacote.

Resposta: `Fir...`

### Tarefa 1, pergunta 6 - Provide the cloud security service that blocked the malicious domain.

No fluxo HTTP para um dos domínios, examine a resposta de bloqueio em vez de apenas o pedido. A página ou os cabeçalhos da resposta identificam o serviço de segurança em nuvem que impediu a conexão; anote o nome da marca.

Resposta: `Cis...`

### Tarefa 1, pergunta 7 - Provide the name of the bitmap that the ransomware set up as a desktop wallpaper.

No ProcDOT ou Procmon, filtre a gravação em `HKCU\Control Panel\Desktop\Wallpaper`. Leia o caminho do bitmap no valor escrito e extraia somente o nome final do arquivo, com extensão `.bmp`.

Resposta: `ley...`

### Tarefa 1, pergunta 8 - Find the PID (Process ID) of the process which attempted to change the background wallpaper on the victim's machine.

Abra o evento de alteração de `Wallpaper` e acompanhe no grafo a cadeia de processos que iniciou essa mudança. Compare o PID do processo que iniciou a operação com o do processo filho que apenas gravou o valor. Para esta pergunta, anote o PID da instância pai que dispara a tentativa de mudança.

Resposta: `7...`

### Tarefa 1, pergunta 9 - The ransomware mounted a drive and assigned it the letter. Provide the registry key path to the mounted drive, including the drive letter.

Filtre eventos de registro sob `HKLM\SYSTEM\MountedDevices` e localize a criação ou atualização de `DosDevices` durante a execução do ransomware. Copie o caminho completo da chave ou valor, incluindo a letra de unidade e os dois-pontos, como mostrado no Procmon.

Resposta: `HKL...`

### Tarefa 1, pergunta 10 - Now you have collected some IOCs from this investigation. Provide the name of the ransomware used in the attack. (external research required)

Reúna os domínios, IPs, nome do executável, bitmap e padrão de comunicação encontrados nas perguntas anteriores. Pesquise esse conjunto de IOCs em fontes de inteligência de ameaças e compare a família descrita com o comportamento do PCAP e do Procmon. Use o nome da família, não o título da sala.

Resposta: `Bla...`

Encerre a Lab Machine após confirmar as dez respostas.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os filtros estão no próprio texto.

## Referências complementares

- [Análise dos artefatos no ProcDOT](https://infophreak.com/tryhackme-dunkle-materie-writeup/).
- [Atribuição da família de ransomware](https://readmedium.com/tryhackme-writeup-dunkle-materie-d87df3c02bea).
