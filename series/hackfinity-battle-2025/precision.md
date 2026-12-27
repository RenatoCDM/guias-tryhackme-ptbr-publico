# Precision - guia de resolução

Sala: [Precision](https://tryhackme.com/room/hfb1precision) · Tipo: Challenge · Dificuldade: Hard

Use a Kali local conectada à VPN do TryHackMe. Inicie apenas a Lab Machine da sala; o serviço fica em `IP_DA_MAQUINA:9004`. Baixe o pacote e o Dockerfile nos links da tarefa. O pacote contém o executável `precision`, `libc.so.6` e `ld-linux-x86-64.so.2`. Mantenha esses três arquivos juntos ao depurar localmente, pois os deslocamentos da libc distribuída são necessários para o exploit. Execute os comandos abaixo na pasta deste guia.

## 1. Analisar as duas escritas

```bash
unzip precision.zip -d precision-files
file precision-files/precision precision-files/libc.so.6
readelf -Wl precision-files/precision | grep -E 'GNU_RELRO|GNU_STACK'
objdump -d -M intel precision-files/precision | sed -n '/<main>:/,/^$/p'
```

`main` mostra o endereço de `stdout`, pede um endereço decimal com `getint()`, grava oito bytes nesse endereço com `fread()` e repete a operação. Ao final, chama `perror("!")`. O executável tem PIE, canário, NX e Full RELRO; sua própria GOT não é um destino útil para a escrita. O vazamento de `stdout` permite calcular a base da libc incluída:

```bash
readelf -Ws precision-files/libc.so.6 | grep '_IO_2_1_stdout_'
# base_libc = endereço_vazado - 0x21a780
```

## Pergunta 1 - What is the flag?

A libc incluída mantém a entrada IFUNC de `mempcpy` na GOT gravável, fora da faixa protegida por GNU_RELRO. Confirme o deslocamento e o símbolo na cópia da sala:

```bash
readelf -r precision-files/libc.so.6 | grep 219040
readelf -Ws precision-files/libc.so.6 | grep 'mempcpy@@'
readelf -Wl precision-files/libc.so.6 | grep -A1 GNU_RELRO
```

A primeira escrita coloca um endereço de código no slot `base_libc + 0x219040`. Esse slot é chamado no caminho de `perror()`. Na libc do pacote, o gadget em `base_libc + 0x10e2ba` inicia `/bin/sh` com `posix_spawn()` quando as condições dos argumentos na pilha são satisfeitas. É possível conferir o candidato com `one_gadget precision-files/libc.so.6` e testá-lo localmente com `socat`, reproduzindo o `CMD` do Dockerfile. A segunda escrita deve ser **válida**: use uma posição ociosa na seção `.bss`, `base_libc + 0x227000`, para que o fluxo chegue à chamada de `perror()` nas condições esperadas. Se a segunda escrita apontar para memória inválida, o erro de `fread()` muda o caminho percorrido pela libc e esse gadget não funciona. O retorno do processo original pode fechar a conexão antes da resposta do shell; o script repete a tentativa automaticamente quando isso ocorre.

O [script de exploração](scripts/precision_void.py) calcula a base a partir do vazamento, envia os dois endereços em decimal e os valores de oito bytes, lê `flag.txt` pelo shell aberto e imprime a saída:

```bash
python3 scripts/precision_void.py IP_DA_MAQUINA
```

Copie a flag mostrada pelo script e envie-a na pergunta da sala. O valor completo fica apenas no repositório privado.

Resposta: `THM{t4k...}`

## Arquivos auxiliares

| Arquivo | Finalidade |
| --- | --- |
| [precision_void.py](scripts/precision_void.py) | Executa as duas escritas no serviço da sala e lê a flag pelo shell. |
