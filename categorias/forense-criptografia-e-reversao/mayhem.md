# Mayhem

Sala: [Mayhem](https://tryhackme.com/room/mayhemroom) · Categoria: Challenge

## Preparação e decifragem do C2

Baixe o ZIP, verifique o MD5 informado na sala e extraia `traffic.pcapng` em uma área isolada da Kali. Liste as conversas com `tshark -r traffic.pcapng -q -z conv,tcp`. O HTTP na porta 1337 transfere `install.ps1` e `notepad.exe`; siga o fluxo do script para ver como o executável é iniciado. Exporte o PE somente para análise estática com `file` e `strings`, sem executá-lo.

Nos POSTs para `/` na porta 80, o primeiro corpo de registro do agente começa com tamanho e marcador `0xdeadbeef`. Extraia 32 bytes do offset 20 como chave AES-256, 16 bytes do offset 52 como IV e a carga a partir do offset 68. Decifre com AES-CTR: interprete o IV como contador big-endian de 128 bits, cifre cada contador com AES-ECB, aplique XOR do bloco aos dados e incremente a cada 16 bytes. Uma carga coerente revela host, usuário, domínio, IP interno e caminho do agente.

Nas respostas do servidor, pule o cabeçalho de 12 bytes; nos POSTs seguintes do agente, pule 20 bytes. Reinicie o contador no IV original para **cada pacote** e reordene as mensagens pela captura. Os campos abaixo vêm dos comandos e das saídas desse fluxo decifrado.

## Resolução

### Pergunta 1 - SID

Localize no C2 decifrado a execução de `whoami /all`. Na saída, encontre a linha do usuário atual e copie o SID completo que começa por `S-1-`, sem usar SIDs de grupos ou privilégios.

Resposta: `S-1...`

### Pergunta 2 - Endereço IPv6

No fluxo decifrado, encontre a saída de `ipconfig`. Escolha o endereço IPv6 **link-local** da interface associada ao agente e mantenha o sufixo de interface depois de `%`; não substitua pelo IPv6 global ou pelo endereço do C2.

Resposta: `fe8...`

### Pergunta 3 - Flag 1

Procure o comando `echo` enviado pelo operador do C2 e leia a linha correspondente na resposta do agente. A flag é o texto impresso por esse comando; preserve maiúsculas e pontuação.

Resposta: `THM{Hav...}`

### Pergunta 4 - Credencial

Localize o comando `net user` que cria ou altera a conta de persistência. Na própria linha de comando, identifique usuário e senha, distinguindo-os de opções como `/add`. Envie o par no formato solicitado pela sala.

Resposta: `adm...`

### Pergunta 5 - Arquivo

Siga os comandos `dir` e `type` posteriores à criação da conta. O primeiro revela o diretório, e o segundo mostra qual arquivo sensível foi aberto. Una o caminho completo do arquivo com a letra da unidade e as barras invertidas exatamente como exibidas.

Resposta: `C:\...`

### Pergunta 6 - Flag 2

Abra a resposta decifrada do comando `type` da pergunta anterior. Extraia a flag contida no arquivo sensível, conferindo que ela pertence ao mesmo caminho e não à saída de `echo` da pergunta 3.

Resposta: `THM{I_C...}`

Apague ZIP, PCAP e objetos exportados temporários após a análise.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os procedimentos estão no próprio texto.
