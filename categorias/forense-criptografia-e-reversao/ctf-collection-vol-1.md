# CTF collection Vol.1

Guia da sala [CTF collection Vol.1](https://tryhackme.com/room/ctfcollectionvol1). As 21 tarefas são independentes e não exigem AttackBox nem Lab Machine. Baixe apenas os artefatos das tarefas que estiver resolvendo e analise-os na Kali local. As flags costumam usar `THM{...}`; a tarefa de Vigenère especifica outro prefixo. Este guia preserva as técnicas e os pontos de verificação, sem publicar respostas prontas.

| Tarefa | Caminho de resolução |
| --- | --- |
| 1. Author note | Leia a introdução e marque a questão sem resposta. |
| 2. What does the base said? | Decodifique a cadeia fornecida com `printf '%s' '<TEXTO>' \| base64 -d`. |
| 3. Meta meta | Baixe a imagem e procure o campo de proprietário com `exiftool <ARQUIVO>`; `strings` também pode localizar o texto. |
| 4. Mon, are we going to be okay? | Extraia o conteúdo embutido no JPEG com `steghide extract -sf <ARQUIVO>` e senha vazia; leia o texto recuperado. |
| 5. Erm......Magick | Selecione o texto da página e observe o trecho com cor igual ao fundo. |
| 6. QRrrrr | Decodifique a imagem com um leitor QR local, por exemplo `zbarimg <ARQUIVO>`. |
| 7. Reverse it or read it? | Execute `file` e `strings <BINARIO> \| rg 'THM\\{'`; a prova é legível sem executar o programa. |
| 8. Another decoding stuff | A cadeia usa o alfabeto Base58. Decodifique-a e confirme o prefixo e as chaves da flag. |
| 9. Left or right | Teste deslocamentos de César, incluindo o prefixo cifrado. Identifique o deslocamento que transforma as três letras iniciais em `THM`. |
| 10. Make a comment | Inspecione o HTML da descrição da tarefa; texto oculto por CSS pode aparecer no código fonte. |
| 11. Can you fix it? | O arquivo PNG tem a assinatura corrompida. Compare os oito primeiros bytes com `89 50 4E 47 0D 0A 1A 0A`, corrija somente o cabeçalho numa cópia e abra a imagem. |
| 12. Read it | Busque publicações da conta social do TryHackMe e valide a origem da postagem. Diferencie `l` minúsculo, `I` maiúsculo e `1` antes de enviar. |
| 13. Spin my head | O código usa Brainfuck (`+ - < > [ ] .`). Execute-o num interpretador local ou inspecione a saída com um decodificador. |
| 14. An exclusive! | Converta as duas cadeias hexadecimais em bytes e aplique XOR byte a byte; as cadeias têm o mesmo comprimento. |
| 15. Binary walk | Use `binwalk <IMAGEM>` para localizar o ZIP anexado ao JPEG. Extraia e leia o arquivo de texto dentro dele. |
| 16. Darkness | Examine os planos de cor e contraste da imagem. Um visualizador de canais ou `zsteg`/ferramenta equivalente ajuda a revelar texto escuro. |
| 17. A sounding QR | Decodifique o QR, siga o link do áudio e transcreva a fala. A tarefa exige letras maiúsculas dentro das chaves. |
| 18. Dig up the past | Consulte a Wayback Machine para o domínio e data indicados. Inspecione a página arquivada, não apenas a versão atual. |
| 19. Uncrackable! | A cifra é Vigenère. Use o prefixo conhecido `TRYHACKME` para derivar a chave e decifrar o restante; mantenha maiúsculas. |
| 20. Small bases | Converta o inteiro decimal fornecido para hexadecimal e depois os pares hexadecimais para ASCII. |
| 21. Read the packet | Abra o PCAP no Wireshark, filtre HTTP e use **Follow TCP Stream** para ler a conversa completa. |

Para a tarefa 14, uma checagem local que evita erro de alinhamento é:

```python
a = bytes.fromhex('<S1>')
b = bytes.fromhex('<S2>')
assert len(a) == len(b)
print(bytes(x ^ y for x, y in zip(a, b)).decode())
```

Para a tarefa 20, preserve os zeros iniciais dos pares de bytes quando converter o inteiro para hexadecimal. Responda a cada tarefa, confira o estado **Correct Answer** e a barra em 100%. Depois, remova os artefatos baixados para a análise.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Author note | Sem resposta; clique em **Check** |
| 2 | 1 | What does the base said? | `THM{ju5...}` |
| 3 | 1 | Meta meta | `THM{3x1...}` |
| 4 | 1 | Mon, are we going to be okay? | `THM{500...}` |
| 5 | 1 | Erm......Magick | `THM{wh1...}` |
| 6 | 1 | QRrrrr | `THM{qr_...}` |
| 7 | 1 | Reverse it or read it? | `THM{345...}` |
| 8 | 1 | Another decoding stuff | `THM{17_...}` |
| 9 | 1 | Left or right | `THM{hai...}` |
| 10 | 1 | Make a comment | `THM{4lw...}` |
| 11 | 1 | Can you fix it? | `THM{y35...}` |
| 12 | 1 | Read it | `THM{50c...}` |
| 13 | 1 | Spin my head | `THM{0h_...}` |
| 14 | 1 | An exclusive! | `THM{3xc...}` |
| 15 | 1 | Binary walk | `THM{y0u...}` |
| 16 | 1 | Darkness | `THM{7h3...}` |
| 17 | 1 | A sounding QR | `THM{SOU...}` |
| 18 | 1 | Dig up the past | `THM{ch3...}` |
| 19 | 1 | Uncrackable! | `TRY...` |
| 20 | 1 | Small bases | `THM{17_...}` |
| 21 | 1 | Read the packet | `THM{d0_...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
