# CTF collection Vol.1

Guia da sala [CTF collection Vol.1](https://tryhackme.com/room/ctfcollectionvol1). As 21 tarefas são independentes e podem ser resolvidas na Kali local com os artefatos fornecidos. Baixe apenas o material da tarefa ativa. As flags geralmente usam `THM{...}`; a tarefa de Vigenère especifica outro prefixo.

### Tarefa 1, pergunta 1 - Author note

Leia a introdução e marque a questão sem resposta.

Resposta: sem entrada; clique em **Check**.

### Tarefa 2, pergunta 1 - What does the base said?

Decodifique a cadeia fornecida com `printf '%s' '<TEXTO>' | base64 -d`.

Resposta: `THM{ju5...}`

### Tarefa 3, pergunta 1 - Meta meta

Baixe a imagem e procure o campo de proprietário com `exiftool <ARQUIVO>`; `strings` também pode localizar o texto.

Resposta: `THM{3x1...}`

### Tarefa 4, pergunta 1 - Mon, are we going to be okay?

Extraia o conteúdo embutido no JPEG com `steghide extract -sf <ARQUIVO>` e senha vazia; leia o texto recuperado.

Resposta: `THM{500...}`

### Tarefa 5, pergunta 1 - Erm......Magick

Selecione o texto da página e observe o trecho com cor igual ao fundo.

Resposta: `THM{wh1...}`

### Tarefa 6, pergunta 1 - QRrrrr

Decodifique a imagem com um leitor QR local, por exemplo `zbarimg <ARQUIVO>`.

Resposta: `THM{qr_...}`

### Tarefa 7, pergunta 1 - Reverse it or read it?

Execute `file` e `strings <BINARIO> | rg 'THM\\{'`; a prova é legível sem executar o programa.

Resposta: `THM{345...}`

### Tarefa 8, pergunta 1 - Another decoding stuff

A cadeia usa o alfabeto Base58. Decodifique-a e confirme o prefixo e as chaves da flag.

Resposta: `THM{17_...}`

### Tarefa 9, pergunta 1 - Left or right

Teste deslocamentos de César, incluindo o prefixo cifrado. Identifique o deslocamento que transforma as três letras iniciais em `THM`.

Resposta: `THM{hai...}`

### Tarefa 10, pergunta 1 - Make a comment

Inspecione o HTML da descrição da tarefa; texto oculto por CSS pode aparecer no código fonte.

Resposta: `THM{4lw...}`

### Tarefa 11, pergunta 1 - Can you fix it?

O arquivo PNG tem a assinatura corrompida. Compare os oito primeiros bytes com `89 50 4E 47 0D 0A 1A 0A`, corrija somente o cabeçalho numa cópia e abra a imagem.

Resposta: `THM{y35...}`

### Tarefa 12, pergunta 1 - Read it

Busque publicações da conta social do TryHackMe e valide a origem da postagem. Diferencie `l` minúsculo, `I` maiúsculo e `1` antes de enviar.

Resposta: `THM{50c...}`

### Tarefa 13, pergunta 1 - Spin my head

O código usa Brainfuck (`+ - < > [ ] .`). Execute-o num interpretador local ou inspecione a saída com um decodificador.

Resposta: `THM{0h_...}`

### Tarefa 14, pergunta 1 - An exclusive!

Converta as duas cadeias hexadecimais em bytes e aplique XOR byte a byte; as cadeias têm o mesmo comprimento.

Converta com `bytes.fromhex`, confira comprimentos iguais e gere `bytes(x ^ y for x, y in zip(a, b)).decode()`. A saída deve conter a flag legível.

Resposta: `THM{3xc...}`

### Tarefa 15, pergunta 1 - Binary walk

Use `binwalk <IMAGEM>` para localizar o ZIP anexado ao JPEG. Extraia e leia o arquivo de texto dentro dele.

Resposta: `THM{y0u...}`

### Tarefa 16, pergunta 1 - Darkness

Examine os planos de cor e contraste da imagem. Um visualizador de canais ou `zsteg`/ferramenta equivalente ajuda a revelar texto escuro.

Resposta: `THM{7h3...}`

### Tarefa 17, pergunta 1 - A sounding QR

Decodifique o QR, siga o link do áudio e transcreva a fala. A tarefa exige letras maiúsculas dentro das chaves.

Resposta: `THM{SOU...}`

### Tarefa 18, pergunta 1 - Dig up the past

Consulte a Wayback Machine para o domínio e data indicados. Inspecione a página arquivada, não apenas a versão atual.

Resposta: `THM{ch3...}`

### Tarefa 19, pergunta 1 - Uncrackable!

A cifra é Vigenère. Use o prefixo conhecido `TRYHACKME` para derivar a chave e decifrar o restante; mantenha maiúsculas.

Resposta: `TRY...`

### Tarefa 20, pergunta 1 - Small bases

Converta o inteiro decimal fornecido para hexadecimal e depois os pares hexadecimais para ASCII.

Ao converter o inteiro decimal, preserve zeros iniciais dos pares de bytes hexadecimais antes de decodificar ASCII.

Resposta: `THM{17_...}`

### Tarefa 21, pergunta 1 - Read the packet

Abra o PCAP no Wireshark, filtre HTTP e use **Follow TCP Stream** para ler a conversa completa.

Resposta: `THM{d0_...}`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.