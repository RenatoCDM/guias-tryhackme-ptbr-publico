# Phantom Fob

Guia da sala [Phantom Fob](https://tryhackme.com/room/phantomfob), um Challenge Medium sobre engenharia reversa de mensagens CAN e falsificação de um comando protegido por código variável. Use a **Lab Machine** e a Kali local conectada à VPN. A AttackBox não é necessária.

## Preparação

Inicie a Lab Machine e substitua `MACHINE_IP` pelo endereço exibido na sala. Identifique os serviços com `nmap -Pn -sT -p- MACHINE_IP`. Na instância analisada, a interface do veículo estava em `8080/tcp` e o acesso ao barramento em `29536/tcp`. Abra `http://MACHINE_IP:8080` para ver portas, imobilizador e botões do chaveiro. A página mostra o estado interpretado do carro; os quadros CAN brutos vêm do outro serviço.

A saudação `< hi >` em `29536/tcp` identifica o protocolo [socketcand](https://github.com/linux-can/socketcand/blob/master/doc/protocol.md). Conecte, envie `< open can0 >` e depois `< rawmode >`. Se o barramento `can0` for recusado, teste `vcan0`. A ferramenta auxiliar abaixo faz a conexão e coleta os quadros. Os valores de ID e de comando do exemplo pertencem à instância observada; identifique os da sua execução antes de forjar.

```bash
python3 scripts/phantom_fob_probe.py MACHINE_IP --press-seq LOCK,HORN,IMMOB_DISARM,LOCK
```

Compare os IDs que aparecem imediatamente após cada acionamento. Ignore os quadros periódicos do painel. Na instância analisada, o quadro do chaveiro apareceu apenas nos acionamentos, no ID `5A4`. Filtre esse ID para enxergar a mudança entre comandos:

```bash
python3 scripts/phantom_fob_probe.py MACHINE_IP --press-seq LOCK,HORN,IMMOB_DISARM,LOCK --only-id 5A4
```

## Tarefa 1, pergunta 1 - What is the flag?

Separe os oito bytes dos quadros do chaveiro. No laboratório analisado, o byte 0 indicava o comando, o byte 2 era um contador que crescia a cada acionamento, e o byte 6 autenticava a mensagem. Os bytes 4 e 7 formavam uma base variável que precisava vir de um quadro recente; os bytes 1, 3 e 5 permaneceram fixos. Para descobrir essas posições na sua instância, capture os quatro comandos disponíveis e compare vários quadros do mesmo botão com quadros de botões diferentes.

Dois quadros próximos mostraram a relação do autenticador, ainda com a mesma base:

```text
HORN          17 dc 16 cc 08 ef 58 1d
IMMOB_DISARM  8c dc 17 cc 08 ef ce 1d
```

Em ambos, `segredo = (autenticador - contador - comando) mod 256` resulta em `0x2b`. Assim, para um comando novo, calcule `autenticador = (novo_contador + novo_comando + segredo) mod 256` e copie os demais bytes de um quadro legítimo recém-observado. O código muda ao longo do tempo: capturar e reenviar o quadro antigo não resolve a tarefa.

O botão **Unlock** não existe na interface. O script [phantom_fob_forge.py](scripts/phantom_fob_forge.py) aciona **Immobiliser: Disarm**, captura seu quadro, calcula uma mensagem válida para cada opcode ainda desconhecido e consulta `/events` até a porta aparecer desbloqueada e a flag surgir. Preencha os parâmetros com os valores obtidos na sua captura; os do exemplo abaixo são da instância analisada:

```bash
python3 scripts/phantom_fob_forge.py MACHINE_IP \
  --can-id 5A4 --disarm-code 0x8c --horn-code 0x17 \
  --lock-code 0xb3 --arm-code 0x7a --sweep
```

Se a posição dos bytes for diferente, informe também `--command-index`, `--counter-index` e `--auth-index`, numerados de 0 a 7. Para inspecionar antes de tentar todos os opcodes, use `--test-horn` com o código de HORN da sua instância. O script imprime a flag quando `/events` mostra `locked: false`; confirme o mesmo estado no painel web, copie a flag e envie-a na única pergunta da sala. Encerre a Lab Machine ao terminar.

Resposta: `THM{C4r...}`

## Arquivos auxiliares

- [phantom_fob_probe.py](scripts/phantom_fob_probe.py) - captura e filtra quadros socketcand enquanto aciona os botões disponíveis.
- [phantom_fob_forge.py](scripts/phantom_fob_forge.py) - calcula quadros atuais para novos comandos, testa os opcodes e lê a flag liberada pelo painel.

[Voltar ao índice de forense, criptografia e engenharia reversa](README.md)
