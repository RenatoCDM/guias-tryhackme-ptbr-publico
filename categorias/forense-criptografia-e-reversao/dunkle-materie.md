# Dunkle Materie

[Sala na TryHackMe](https://tryhackme.com/room/dunklematerieptxc9) · Challenge · ProcDOT, Procmon, PCAP e ransomware

Inicie a Lab Machine disponibilizada pela sala e abra os arquivos de análise no ProcDOT. Importe o CSV do Procmon e o PCAP; selecione o processo suspeito no **Launcher**. O executável de ransomware imita `explorer.exe` com um erro de grafia e aparece no diretório temporário do usuário de vendas. Registre os dois PIDs gerados, respeitando a ordem exibida na ferramenta.

## Processos, rede e registro

Na segunda instância do executável, siga as conexões HTTP POST. Anote os dois domínios de C2 e resolva cada um para seu IP; a resposta pede pares separados por vírgula, sem espaços. No Wireshark, filtre `http.request.method == "POST"` e use **Follow TCP Stream** para identificar o User-Agent. A resposta de bloqueio em uma das conexões mostra o serviço de segurança em nuvem.

No grafo do ProcDOT, siga a operação em `HKCU\Control Panel\Desktop\Wallpaper`. O valor aponta para um bitmap em `C:\ProgramData`. Anote o nome do arquivo e acompanhe tanto o processo que escreve no registro quanto seu processo pai. **A questão sobre o PID foi atualizada:** writeups antigos indicam o processo filho, mas a plataforma aceitou o PID da instância pai que iniciou a cadeia. Confira a relação no grafo antes de responder. Procure também a gravação em `HKLM\SYSTEM\MountedDevices\DosDevices` para obter a letra de unidade solicitada.

Por fim, pesquise os domínios, IPs e características do executável em fontes de inteligência de ameaças. Confirme o nome da família de ransomware pelo conjunto de IOCs, não apenas pelo título da sala. Encerre a Lab Machine quando terminar. O guia não inclui os valores finais das respostas.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Provide the two PIDs spawned from the malicious executable. (In the order as they appear in the analysis tool) | Pendente |
| 1 | 2 | Provide the full path where the ransomware initially got executed? (Include the full path in your answer) | Pendente |
| 1 | 3 | This ransomware transfers the information about the compromised system and the encryption results to two domains over HTTP POST. What are the two C2 domains? (no space in the answer) | Pendente |
| 1 | 4 | What are the IPs of the malicious domains? (no space in the answer) | Pendente |
| 1 | 5 | Provide the user-agent used to transfer the encrypted data to the C2 channel. | Pendente |
| 1 | 6 | Provide the cloud security service that blocked the malicious domain. | Pendente |
| 1 | 7 | Provide the name of the bitmap that the ransomware set up as a desktop wallpaper. | Pendente |
| 1 | 8 | Find the PID (Process ID) of the process which attempted to change the background wallpaper on the victim's machine. | Pendente |
| 1 | 9 | The ransomware mounted a drive and assigned it the letter. Provide the registry key path to the mounted drive, including the drive letter. | Pendente |
| 1 | 10 | Now you have collected some IOCs from this investigation. Provide the name of the ransomware used in the attack. (external research required) | Pendente |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referências complementares

- [Análise dos artefatos no ProcDOT](https://infophreak.com/tryhackme-dunkle-materie-writeup/).
- [Atribuição da família de ransomware](https://readmedium.com/tryhackme-writeup-dunkle-materie-d87df3c02bea).
