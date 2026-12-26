# Lost in RAMslation

[Abrir a sala no TryHackMe](https://tryhackme.com/room/lostinramslation)

A terceira sala fornece um dump de memória do servidor `SRV-DMZ-GW`. Inicie a Lab Machine e conecte-se por SSH com a conta `analyst` e a senha informadas na tarefa. Uma Kali local conectada à VPN ou a AttackBox servem para abrir a sessão; a análise ocorre **na máquina da sala**, onde o dump de aproximadamente 2 GB e o Volatility 3 já estão disponíveis.

```bash
ssh analyst@<IP_DA_LAB_MACHINE>
ls -lh /home/ubuntu/SRV-DMZ-GW-evidence.mem
ls -lh /home/ubuntu/out
```

A pasta `/home/ubuntu/out` guarda saídas de plugins já calculadas. Isso economiza tempo, mas você também pode repetir a análise com o Volatility:

```bash
sudo python3 /home/ubuntu/volatility3/vol.py \
  -f /home/ubuntu/SRV-DMZ-GW-evidence.mem windows.pstree
```

## 1. Encontrar a carga executada primeiro

Comece pela árvore de processos. A cadeia suspeita nasce em `PSEXESVC.exe`, passa por `cmd.exe` e chega a `rundll32.exe`. A linha de comando desse último aponta para uma DLL colocada em `C:\Windows\Tasks`, em vez de uma DLL do sistema. A coluna de caminho na árvore confirma onde está o arquivo invocado.

```bash
grep -n -A 12 -B 3 'PSEXESVC' /home/ubuntu/out/pstree.txt
grep -n 'rundll32' /home/ubuntu/out/cmdline.txt
```

## 2. Identificar o PID do executor

Na mesma árvore, leia o PID de `rundll32.exe`. Não use o PID de seu pai `cmd.exe` nem o do arquivo iniciado depois da DLL.

```bash
grep -n 'rundll32.exe' /home/ubuntu/out/pslist.txt /home/ubuntu/out/pstree.txt
```

## 3. Recuperar a linha de comando inicial

O plugin `windows.cmdline` preservou a chamada completa ao `rundll32.exe`, inclusive a DLL e o ponto de entrada após a vírgula. Leia a linha correspondente e transcreva todo o comando, preservando a ordem de seus componentes.

```bash
grep -n 'MicrosoftUpdate.dll' /home/ubuntu/out/cmdline.txt
```

## 4. Seguir a cadeia até o processo injetado

Continue seguindo os filhos no `pstree.txt`: `rundll32.exe` inicia um arquivo que se apresenta como atualização do Windows; este inicia outro suposto programa de segurança, que por sua vez abre um aplicativo comum. É esse aplicativo o alvo da pergunta, pois a memória dele contém regiões de código injetado. O `cmd.exe` e o PowerShell posteriores são filhos da sessão maliciosa, mas não o alvo da injeção perguntada aqui.

```bash
grep -n -A 12 'rundll32.exe' /home/ubuntu/out/pstree.txt
```

## 5. Ler os cinco primeiros bytes da carga

Procure o PID do processo da etapa anterior em `malfind.txt`. Há mais de uma região com permissão `PAGE_EXECUTE_READWRITE`. A região maior contém o código da carga Meterpreter; leia a primeira linha do hexdump e una **os cinco primeiros bytes**, sem espaços nem prefixo `0x`.

```bash
grep -n -A 35 '<PROCESSO_FINAL>' /home/ubuntu/out/malfind.txt
```

## 6. Identificar o destino do movimento lateral

Examine o `netscan.txt` e filtre conexões estabelecidas para a porta remota `3389`. A porta local `3389` representa conexões **recebidas** pelo servidor e não responde à pergunta. A conexão feita por `powershell.exe` tem a porta `3389` no lado remoto; o IP remoto é o alvo do movimento lateral.

```bash
grep -E 'ESTABLISHED.*3389|3389.*ESTABLISHED' /home/ubuntu/out/netscan.txt
```

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What is the absolute path to the initial malicious file executed on this host? | `C:\...` |
| 1 | 2 | Which process ID (PID) was assigned to the process used to execute the initial payload? | `29...` |
| 1 | 3 | What was the full command line used by the attacker to launch initial execution on this host? | `run...` |
| 1 | 4 | The attack launched various processes. What is the name of the final process in the chain? | `not...` |
| 1 | 5 | What are the first five bytes (in hex) of the Meterpreter shellcode injected into it? | `fc4...` |
| 1 | 6 | Which is the IP address that the hosts perform a lateral movement using port 3389? | `172...` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.
