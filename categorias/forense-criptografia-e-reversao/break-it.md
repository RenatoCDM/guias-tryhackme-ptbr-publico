# Break it

[Sala na TryHackMe](https://tryhackme.com/room/breakit) · Challenge · bases, cifras e operações de bits

A sala é inteiramente textual; não é preciso iniciar AttackBox nem Lab Machine. Copie cada entrada sem espaços extras e mantenha uma cópia do resultado de cada etapa. No [CyberChef](https://gchq.github.io/CyberChef/), use **From Base32/64/58/85**, **ROT13/47** e **From Hex** conforme o alfabeto e o formato intermediário. Se o resultado ainda parecer codificado, aplique a próxima operação ao resultado, não ao texto original.

## Bases

1. A primeira string usa Base32. Na segunda, decodifique Base64 e depois Base32.
2. Na terceira, aplique Base32 → Base58 → hexadecimal → Base64. Os pares hexadecimais representam bytes.
3. Na quarta, a cadeia passa por Base32, Base85, Base64, Base58, Base85 e duas camadas Base64. Observe o alfabeto de cada estágio antes de escolher a operação.
4. Na string longa da questão *Insane*, a saída passa por Base32 → Base85 → decimal → hexadecimal, depois Base91 e, por fim, Base58 → hexadecimal → Base64 → decimal → hexadecimal. Use o [texto externo vinculado na questão](https://pastebin.com/kKkr9SJL) para evitar truncamento ao copiar.

## Bases e cifras

1. Base32 seguido de ROT13 resolve a primeira entrada.
2. A segunda começa em Base64 e Base85. O texto seguinte revela a chave da cifra de Vigenère; use-a para decifrar o trecho restante.
3. A terceira percorre Base85 → ROT47 → Base64 → Base32 → ROT13.
4. Na entrada longa, use o link da sala e percorra Base32 → Base85 → Base91. O estágio decimal/hexadecimal/Base64 revela a chave; decodifique o texto em Base58 e aplique Vigenère com essa chave.

## Deslocamento de bits

Converta a entrada hexadecimal em bytes antes das operações. Na questão *Moderate*, faça um deslocamento lógico à esquerda, decodifique Base64 e aplique ROT13. Na *Hard*, faça uma rotação à esquerda em blocos de oito bits, decodifique Base58 e aplique ROT13. Na *Insane*, repita a rotação à esquerda três vezes, decodifique Base64, faça dois deslocamentos lógicos à esquerda, decodifique Base85 e finalize com ROT13. O [Hex Workshop](https://www.hexworkshop.com/) permite visualizar os bytes antes e depois das rotações.

Confira o formato pedido pela sala e envie somente o texto final de cada cadeia. As respostas completas não estão reproduzidas aqui.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Bases - Super easy | `eas...` |
| - | 2 | Bases - Easy | `dou...` |
| - | 3 | Bases - Moderate | `bas...` |
| - | 4 | Bases - Hard | `tha...` |
| - | 5 | Bases - Insane | `def...` |
| - | 6 | Base and cipher - Easy | `mak...` |
| - | 7 | Base and cipher - Moderate | `I l...` |
| - | 8 | Base and cipher - Hard | `dec...` |
| - | 9 | Base and cipher - Insane | `you...` |
| - | 10 | Base, cipher, bit shift - Moderate | `shi...` |
| - | 11 | Base, cipher, bit shift - Hard | `shi...` |
| - | 12 | Base, cipher, bit shift - Insane | `God...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referências complementares

- [Análise de Break It](https://blog.dhilipsanjay.in/ctfs/tryhackme/tryhackme/breakit) — sequências de operações por questão.
- [Explicação do autor da sala](https://deskel.github.io/posts/thm/break-it) — fundamentos das bases, cifras e deslocamentos.
