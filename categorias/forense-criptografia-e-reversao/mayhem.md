# Mayhem

Sala: [Mayhem](https://tryhackme.com/room/mayhemroom) · Categoria: Challenge

1. Baixe o ZIP da tarefa, verifique seu MD5 e extraia `traffic.pcapng` em um diretório isolado da Kali. Abra a captura no Wireshark ou liste as conversas com `tshark -r traffic.pcapng -q -z conv,tcp`.
2. Encontre as requisições GET para `install.ps1` e `notepad.exe` na porta 1337. Siga o fluxo HTTP do script e observe o download e a execução do binário. Exporte o objeto HTTP do executável apenas para análise estática; `file`, `strings` e os recursos PE ajudam a identificar o agente Demon do Havoc C2.
3. Isole os POSTs HTTP para `/` na porta 80. O primeiro corpo, de registro do agente, começa com o tamanho e o marcador `0xdeadbeef`. Extraia 32 bytes a partir do offset 20 como chave AES-256 e 16 bytes a partir do offset 52 como IV. A carga criptografada começa no offset 68.
4. Decifre a carga com AES em modo CTR: trate o IV como contador inteiro de 128 bits em ordem *big-endian*, cifre cada valor do contador com AES-ECB e aplique XOR do bloco produzido aos bytes da carga. Incremente o contador a cada bloco de 16 bytes. Uma decifração coerente revela nome da máquina, usuário, domínio, IP interno e caminho do agente.
5. Nas respostas HTTP do servidor C2, pule o cabeçalho de 12 bytes e decifre o restante com a mesma chave e IV. Nos POSTs do agente, pule o cabeçalho de 20 bytes. Reinicie o contador no IV original para **cada pacote**. Reordene as mensagens pela sequência da captura.
6. Examine os comandos enviados e suas saídas: `whoami /all` contém o SID do usuário; `ipconfig` contém o IPv6 *link-local* com o sufixo de interface; um comando `echo` imprime uma flag; `net user` revela nome e senha da conta de persistência; comandos `dir` e `type` mostram o caminho do arquivo sensível e a flag contida nele.
7. Preserve exatamente a capitalização, o `%` final do IPv6 e as barras invertidas do caminho Windows ao responder. Elimine o ZIP, o PCAP extraído e os objetos temporários após a análise.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | SID | `S-1...` |
| - | 2 | Endereço IPv6 | `fe8...` |
| - | 3 | Flag 1 | `THM{Hav...}` |
| - | 4 | Credencial | `adm...` |
| - | 5 | Arquivo | `C:\...` |
| - | 6 | Flag 2 | `THM{I_C...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
