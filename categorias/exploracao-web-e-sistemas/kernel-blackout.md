# Kernel Blackout - guia de resolução

Sala: [Kernel Blackout](https://tryhackme.com/room/kernelblackout) · Tipo: Challenge / Network · Dificuldade: Hard

Este procedimento foi reproduzido com a Kali local, a rede da sala e as duas máquinas do laboratório: **MalwareDev** para compilar o driver e **Target** para validar a prova. A AttackBox não é necessária. Na instância testada, MalwareDev era `10.200.150.20`, Target era `10.200.150.10` e ambas executavam Windows na compilação `17763.1821`. Confira os endereços e a compilação na sua sessão antes de executar os comandos.

## 1. Confirmar o processo e a rede

Inicie a Lab Network da sala e conecte a Kali com o perfil VPN fornecido por ela. Verifique a rota para as máquinas e consulte o estado inicial no serviço do Target:

```bash
sudo openvpn --config <PERFIL_DA_SALA>.ovpn
ip route get 10.200.150.10
curl -sS http://10.200.150.10:8000/api/processes | python3 -m json.tool
```

Na execução testada, a resposta inicial indicava `has_implant=true`: o processo `implant.exe` ainda aparecia. Se a subnet da sua Lab Network for diferente, troque os dois IPs neste guia pelos que a sala mostrar. Mantenha os testes dentro dessa rede.

## 2. Conferir os campos de `_EPROCESS`

O objetivo é retirar apenas `implant.exe` da lista encadeada de processos do Windows. No console WinDbg apresentado pela sala, consulte a estrutura do kernel:

```text
dt nt!_EPROCESS ActiveProcessLinks ImageFileName
```

Na compilação `17763.1821`, os campos apareceram nos deslocamentos `0x2e8` (`ActiveProcessLinks`) e `0x450` (`ImageFileName`). Eles estão nas constantes do [código auxiliar](scripts/kernel-blackout/blackout.c). **Verifique os deslocamentos na sua compilação antes de compilar**; se forem diferentes, ajuste ambas as constantes. O primeiro campo encadeia os objetos de processo; o segundo permite identificar o nome curto `implant.exe` sem alterar outros processos.

O driver parte de `PsInitialSystemProcess`, percorre a lista até encontrar o nome exato e religa os nós anterior e seguinte. O limite de 2.048 iterações evita um percurso indefinido caso a lista esteja inconsistente. O arquivo C completo está no repositório; ele não depende de senha, token ou flag da execução anterior.

## 3. Compilar no MalwareDev

O MalwareDev da sala já tem Visual Studio 2022 BuildTools e WDK `10.0.19041.0`. Copie [blackout.c](scripts/kernel-blackout/blackout.c) e [build.cmd](scripts/kernel-blackout/build.cmd) para `C:\Users\Administrator\Desktop` do MalwareDev. A conta `Administrator` e sua senha são informadas pela sala. Na Kali, abra o compartilhamento administrativo SMB e informe a senha no prompt, sem gravá-la na linha de comando:

```bash
cd categorias/exploracao-web-e-sistemas/scripts/kernel-blackout
smbclient //10.200.150.20/C$ -U Administrator \
  -D Users/Administrator/Desktop \
  -c 'put blackout.c; put build.cmd'
```

Execute a compilação no MalwareDev com o cliente WMI do Impacket, informando novamente a senha quando solicitada:

```bash
impacket-wmiexec Administrator@10.200.150.20 \
  'cmd.exe /c C:\Users\Administrator\Desktop\build.cmd'
```

Recupere o `.sys` no mesmo diretório local da Kali:

```bash
smbclient //10.200.150.20/C$ -U Administrator \
  -D Users/Administrator/Desktop \
  -c 'get blackout.sys'
```

O `build.cmd` inicializa o ambiente de compilação x64 e liga o binário como driver nativo usando `ntoskrnl.lib`. Se o caminho da instalação do Visual Studio ou a versão do WDK diferirem, corrija esses caminhos no script antes de executá-lo. Na Kali, confirme que o arquivo retornado é um PE de 64 bits:

```bash
file blackout.sys
```

**Detalhe importante da carga:** o `kdmapper` usado pela sala chama `DriverEntry` com `DriverObject` nulo. O código auxiliar não acessa esse ponteiro e não registra `DriverUnload`. Uma versão anterior que gravava `DriverObject->DriverUnload` causou bugcheck `0x3B` no MalwareDev. Se você modificar o driver, preserve esse cuidado; uma falha de upload acompanhada de reinicialização pode indicar crash do kernel, não problema de rede.

## 4. Testar no MalwareDev e carregar no Target

A partir da Kali, valide primeiro o driver no MalwareDev. O endpoint recebe o campo multipart `file`:

```bash
curl -sS -F 'file=@blackout.sys' \
  http://10.200.150.20:8000/api/upload | python3 -m json.tool
curl -sS http://10.200.150.20:8000/api/processes | python3 -m json.tool
```

O estado esperado é `has_implant=false`. A mensagem retornada no MalwareDev não é a flag da pergunta. Com o teste local aprovado, envie o **mesmo** arquivo ao Target:

```bash
curl -sS -F 'file=@blackout.sys' \
  http://10.200.150.10:8000/api/upload | python3 -m json.tool
curl -sS http://10.200.150.10:8000/api/processes | python3 -m json.tool
```

O primeiro retorno confirma o arquivo recebido. No segundo, procure `has_implant=false` e leia o campo `message`: nele está a flag para **“What's the flag?”**. Apenas o Target entregou essa flag na execução validada. Se `has_implant` continuar `true`, confirme o nome do processo, os deslocamentos de `_EPROCESS`, a compilação x64 e se o upload foi direcionado ao Target.

Ao terminar, encerre a VPN e remova o `.sys` temporário da Kali e os arquivos copiados ao Desktop do MalwareDev. Se a interface oferecer a opção de encerrar a Lab Network, use-a; caso contrário, deixe-a expirar. Preserve os dois arquivos auxiliares do repositório para reproduzir o procedimento.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What's the flag? | `THM{H1D...}` |

## Arquivos auxiliares

- [blackout.c](scripts/kernel-blackout/blackout.c) - percorre `_EPROCESS`, encontra `implant.exe` e o remove da lista de processos, respeitando o `DriverObject` nulo do carregador da sala.
- [build.cmd](scripts/kernel-blackout/build.cmd) - inicializa o compilador x64 do MalwareDev e gera `blackout.sys` com o WDK instalado.

## Referência

- [Sala Kernel Blackout no TryHackMe](https://tryhackme.com/room/kernelblackout) - escopo, máquinas, console WinDbg e pergunta da prova.
