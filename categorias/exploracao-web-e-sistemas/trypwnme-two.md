# TryPwnMe Two

Sala: [TryPwnMe Two](https://tryhackme.com/room/trypwnmetwo) · Categoria: Challenge · Dificuldade: Hard

## Preparação

Use a **Lab Machine** da sala e a Kali local conectada à VPN. A Task 2 fornece um ZIP com os executáveis e bibliotecas usados pelos quatro serviços. Extraia-o preservando a estrutura de diretórios. Confirme a integridade do arquivo baixado pelo MD5 informado na própria tarefa (`d69d965f7c372efb35c891ee094cbdce` na versão examinada):

```bash
md5sum materials-trypwnmetwo.zip
unzip materials-trypwnmetwo.zip -d lab
find lab -maxdepth 3 -type f
python3 -m venv .venv
source .venv/bin/activate
pip install pwntools
IP='<IP_DA_LAB_MACHINE>'
nmap -sV -p5000-5002,5555 "$IP"
```

Se o nome do download for diferente, ajuste-o no comando `md5sum` e no `unzip`. Os scripts abaixo usam as cópias de `libc.so.6` fornecidas junto com cada binário; não substitua pela libc da Kali.

## Tarefa 1, pergunta 1 - Click to complete the task.

Leia a introdução da sala e marque a pergunta para liberar as demais tarefas.

Resposta: sem entrada; clique em **Check**.

## Tarefa 2, pergunta 1 - I've downloaded the files!

Baixe o ZIP apresentado na tarefa, confira seu MD5 com o valor exibido na sala e extraia os arquivos para seguir a análise.

Resposta: sem entrada; clique em **Check**.

## Tarefa 3, pergunta 1 - What is the content of the file flag.txt on the target? (TryExecMe 2)

Examine `TryExecMe2/tryexecme2` com `objdump` ou `radare2`. O programa cria uma página **RWX** em `0xcafe0000`, recebe o shellcode e rejeita as sequências de bytes `0f 05` (`syscall`), `0f 34` (`sysenter`) e `cd 80` (`int 0x80`) antes de saltar para o código. Como a página também é gravável durante a execução, monte um shellcode que modifique a própria instrução final: coloque `0e 05` no fim e, imediatamente antes, execute `inc byte ptr [rip]` para transformar o primeiro byte em `0f` somente após a inspeção.

O [script de TryExecMe 2](scripts/trypwnmetwo_tryexec.py) constrói o shellcode, verifica que nenhuma sequência proibida está presente e lê `flag.txt` pela shell obtida:

```bash
python3 scripts/trypwnmetwo_tryexec.py "$IP"
```

Resposta: `THM{Try...}`

## Tarefa 4, pergunta 1 - What is the content of the file flag.txt on the target? (Not Specified 2)

Em `NotSpecified2/notspecified2`, a entrada de usuário chega diretamente a `printf`, sem string de formato fixa. Uma sondagem com `%p` mostra o início dos argumentos controlados na posição 6. O binário não é PIE e permite escrita na GOT (RELRO parcial). Use essa escrita em três estágios na **mesma conexão**:

1. Sobrescreva `exit@GOT` com `main` para que o programa retorne ao prompt após processar uma entrada.
2. Leia `printf@GOT` com `%8$s` e o endereço anexado à entrada; subtraia o deslocamento de `printf` da `libc.so.6` incluída no ZIP para calcular a base da biblioteca.
3. Sobrescreva `printf@GOT` com `system`; envie `cat flag.txt` como próxima entrada.

O [script de Not Specified 2](scripts/trypwnmetwo_notspecified.py) automatiza os três estágios e extrai a resposta da saída. Passe o executável original para que ele encontre a libc ao lado:

```bash
python3 scripts/trypwnmetwo_notspecified.py "$IP" \
  --binary lab/materials-trypwnmetwo/NotSpecified2/notspecified2
```

Resposta: `THM{f0r...}`

## Tarefa 5, pergunta 1 - What is the content of the file flag.txt on the target? (Try a Note)

O menu de `TryaNote/tryanote` permite criar, ler, atualizar e excluir entradas. Ao excluir uma entrada, o programa chama `free` mas **mantém o ponteiro** no vetor `chunks`. A leitura posterior usa `puts` nesse ponteiro liberado; a atualização escreve nele. A opção **Win** lê o primeiro `qword` de uma entrada como ponteiro de função e chama esse endereço com o número informado como argumento.

Crie uma entrada de tamanho `0x500` e uma pequena entrada de guarda, depois libere a primeira. Como ela não se une ao bloco superior do heap, o `fd` do *unsorted bin* aparece ao reler seu índice e aponta para `main_arena+0x60`. Subtraia esse deslocamento usando a `libc.so.6` da tarefa, atualize o primeiro `qword` da entrada liberada com o endereço de `system`, e selecione **Win** com o índice dessa entrada e o endereço de `"/bin/sh"` na libc como argumento numérico. Na shell aberta, leia `flag.txt`.

O [script de Try a Note](scripts/trypwnmetwo_tryanote.py) implementa o vazamento e a chamada indireta:

```bash
python3 scripts/trypwnmetwo_tryanote.py "$IP" \
  --binary lab/materials-trypwnmetwo/TryaNote/tryanote
```

Resposta: `THM{l3a...}`

## Tarefa 6, pergunta 1 - What is the content of the file flag.txt on the target? (Slow Server)

Analise `SlowServer/slowserver` com `objdump` ou `radare2`. O método HTTP personalizado `DEBUG` passa o caminho da requisição diretamente como *format string* para `sprintf`; isso permite ler valores da pilha com `%p`. Na versão examinada, `%113$p` vaza `main+0x181e` e `%144$p` oferece uma segunda referência (`base PIE + 0x1964`); `%1$p` mostra o endereço do caminho na pilha. Confirme que a base PIE calculada está alinhada a página e que as duas referências concordam.

O handler de `POST` faz `memcpy` de `0x400` bytes do caminho da requisição para um buffer de apenas `0x10` bytes. O endereço de retorno salvo está 24 bytes após o início da cópia. A própria função `__security_Check` contém gadgets para ajustar os registradores e executar `syscall`. Monte uma cadeia ROP que redirecione o descritor da conexão para stdin, stdout e stderr com `dup2(4, 0/1/2)` e então chame `execve("/bin/sh", 0, 0)`. O script usa o vazamento de pilha para calcular o endereço da string `"/bin/sh"` embutida no mesmo payload; depois lê `/home/ctf/flag.txt` na shell.

```bash
python3 scripts/trypwnmetwo_slowserver.py "$IP"
```

Os índices da format string e os deslocamentos de pilha dependem do binário fornecido nesta versão. Se os vazamentos não coincidirem, confira os valores no executável e na instância atuais antes de ajustar o script.

Resposta: `THM{ab4...}`

## Tarefa 7, pergunta 1 - Click to complete the room!

Depois de validar as quatro flags nas tarefas 3 a 6, marque a conclusão da sala. Confirme o progresso de 100% e encerre a Lab Machine.

Resposta: sem entrada; clique em **Check**.

## Arquivos auxiliares

| Arquivo | Uso |
| --- | --- |
| [trypwnmetwo_tryexec.py](scripts/trypwnmetwo_tryexec.py) | Monta shellcode automodificável que evita os opcodes proibidos antes de sua execução. |
| [trypwnmetwo_notspecified.py](scripts/trypwnmetwo_notspecified.py) | Usa a format string para criar um loop, vazar a libc e executar `cat flag.txt`. |
| [trypwnmetwo_tryanote.py](scripts/trypwnmetwo_tryanote.py) | Explora o use-after-free, calcula a base da libc e chama `system("/bin/sh")`. |
| [trypwnmetwo_slowserver.py](scripts/trypwnmetwo_slowserver.py) | Combina vazamentos por DEBUG e ROP pelo POST para ler a flag da última tarefa. |
