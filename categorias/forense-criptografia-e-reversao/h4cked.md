# h4cked

[Sala na TryHackMe](https://tryhackme.com/room/h4cked) · Challenge · PCAP, FTP, shell reverso e escalada Linux

## Reconstruir o ataque pelo PCAP

Baixe a captura da Task 1 e abra-a no Wireshark local. Use o filtro `ftp` para localizar as tentativas repetidas de autenticação. As mensagens `USER`, `PASS` e as respostas do servidor permitem separar as falhas do login aceito. A ferramenta de força bruta é reconhecida pelo padrão de tentativas e pela pista da pergunta.

Depois de localizar a sessão aceita, use **Follow → TCP Stream** para acompanhar os comandos FTP. Procure `PWD` para o diretório de trabalho e `STOR` para o nome do arquivo enviado. O conteúdo transferido pode ser visto em `ftp-data`; nele aparece um comentário com a URL de origem do shell PHP.

Continue pelos fluxos TCP da conexão reversa. A sequência de comandos mostra o primeiro comando manual, o hostname, a criação de um TTY, a elevação de privilégios e o repositório Git clonado. O nome do projeto e seu propósito também podem ser conferidos no repositório indicado pelo tráfego.

Uma forma de localizar eventos relevantes pela Kali, se `tshark` estiver instalado, é:

```bash
tshark -r Capture.pcapng -Y 'ftp.request.command == "USER" || ftp.request.command == "PASS" || ftp.request.command == "PWD" || ftp.request.command == "STOR"' -T fields -e frame.number -e ftp.request.command -e ftp.request.arg
```

Não publique a senha capturada: use-a apenas para responder à sala e para entender a sequência do incidente.

## Reproduzir a cadeia na Lab Machine

Inicie a Lab Machine somente quando a captura já tiver sido analisada. Conecte a Kali local à VPN da mesma região. A senha FTP da máquina atual foi alterada em relação à captura; teste uma wordlist somente contra a conta identificada no PCAP:

```bash
IP=<IP_DA_SALA>
hydra -l <USUARIO_DO_PCAP> -P /usr/share/wordlists/rockyou.txt "$IP" ftp
```

Entre por FTP com a credencial descoberta. Prepare um shell reverso PHP para o IP **da interface VPN da Kali** e uma porta escolhida por você. Envie o arquivo ao diretório publicado pelo servidor web; depois, crie um listener local e acesse o arquivo pelo navegador para iniciar a conexão.

```bash
nc -lvnp <PORTA>
```

No shell recebido, confirme a identidade com `id`. O comando enviado pelo invasor no PCAP é uma pergunta da sala: leia-o no fluxo TCP reconstituído antes de responder. Se necessário, crie um TTY com Python. Troque para a conta FTP usando a senha atual, verifique `sudo -l` e execute apenas a elevação permitida pela configuração do laboratório. Leia `flag.txt` no diretório do projeto sob `/root` e envie o valor encontrado na última pergunta. Encerre a Lab Machine após a confirmação de 100%.

## Referência complementar

- [Análise de h4cked no aldeid](https://www.aldeid.com/wiki/TryHackMe-h4cked) — sequência do PCAP e do acesso Linux.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Serviço alvo | `F...` |
| - | 2 | Ferramenta de força bruta | `Hyd...` |
| - | 3 | Nome de usuário | `jen...` |
| - | 4 | Senha no PCAP | `pas...` |
| - | 5 | Diretório FTP após o login | `/va...` |
| - | 6 | Nome do backdoor | `she...` |
| - | 7 | URL do backdoor | `htt...` |
| - | 8 | Comando após o shell reverso | `who...` |
| - | 9 | Hostname | `wi...` |
| - | 10 | Comando para abrir TTY | `pyt...` |
| - | 11 | Comando para obter shell root | `sud...` |
| - | 12 | Projeto no GitHub | `Rep...` |
| - | 13 | Tipo do backdoor | `roo...` |
| - | 14 | flag.txt | `ebc...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
