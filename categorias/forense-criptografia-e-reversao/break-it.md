# Break it

[Sala na TryHackMe](https://tryhackme.com/room/breakit) · Challenge · bases, cifras e operações de bits

## Preparação

A sala é textual; não é preciso iniciar Lab Machine. Copie cada entrada sem espaços extras e guarde o resultado intermediário de cada operação. No [CyberChef](https://gchq.github.io/CyberChef/), escolha **From Base32/64/58/85**, **ROT13/47** e **From Hex** pelo alfabeto da etapa. Aplique a operação seguinte ao resultado anterior, não à entrada original.

## Resolução

### Pergunta 1 - Bases - Super easy

Cole a primeira string no CyberChef e aplique **From Base32**. Confira que o resultado é texto legível antes de enviá-lo.

Resposta: `eas...`

### Pergunta 2 - Bases - Easy

Aplique **From Base64** à segunda entrada e **From Base32** à saída. Observe o alfabeto intermediário para confirmar que a segunda camada é Base32.

Resposta: `dou...`

### Pergunta 3 - Bases - Moderate

Decodifique a terceira entrada em sequência: Base32, Base58, hexadecimal e Base64. Na etapa hexadecimal, use **From Hex** para tratar cada par como um byte, não como algarismo decimal.

Resposta: `bas...`

### Pergunta 4 - Bases - Hard

A quarta cadeia passa por Base32 → Base85 → Base64 → Base58 → Base85 → Base64 → Base64. Registre o tamanho e os primeiros caracteres após cada etapa; se uma decodificação gerar bytes ilegíveis, volte ao alfabeto da etapa anterior.

Resposta: `tha...`

### Pergunta 5 - Bases - Insane

Copie a entrada integral pelo [texto vinculado na pergunta](https://pastebin.com/kKkr9SJL), evitando truncamento. Siga Base32 → Base85 → decimal → hexadecimal → Base91 → Base58 → hexadecimal → Base64 → decimal → hexadecimal. Nas fases decimal e hexadecimal, converta listas de códigos para bytes antes da próxima base.

Resposta: `def...`

### Pergunta 6 - Base and cipher - Easy

Na primeira entrada desta seção, aplique Base32 e depois ROT13 ao texto resultante. A saída deve ser uma frase legível.

Resposta: `mak...`

### Pergunta 7 - Base and cipher - Moderate

Decodifique a entrada em Base64 e Base85. O resultado intermediário informa a chave da cifra de Vigenère; separe a chave do texto cifrado e use **Vigenère Decode** no restante. Copie a frase decifrada mantendo os espaços.

Resposta: `I l...`

### Pergunta 8 - Base and cipher - Hard

Siga Base85 → ROT47 → Base64 → Base32 → ROT13. Confira se o estágio após ROT47 pertence ao alfabeto Base64 antes de prosseguir.

Resposta: `dec...`

### Pergunta 9 - Base and cipher - Insane

Use o link da própria pergunta para copiar a cadeia inteira. Decodifique Base32 → Base85 → Base91; a etapa decimal/hexadecimal/Base64 fornece a chave de Vigenère. Decodifique o texto em Base58 e aplique a chave encontrada à cifra.

Resposta: `you...`

### Pergunta 10 - Base, cipher, bit shift - Moderate

Converta a entrada hexadecimal para bytes. Faça um deslocamento lógico de **um bit à esquerda**, decodifique o resultado como Base64 e finalize com ROT13. Confira os bytes intermediários em hexadecimal para não deslocar caracteres ASCII em vez de bits.

Resposta: `shi...`

### Pergunta 11 - Base, cipher, bit shift - Hard

Comece pelos bytes da entrada hexadecimal e faça um deslocamento aritmético de **um bit à direita** em blocos de oito bits. Decodifique a saída em Base58 e aplique ROT13. Compare uma amostra de bytes antes e depois da operação no [Hex Workshop](https://www.hexworkshop.com/) se o resultado não for legível.

Resposta: `shi...`

### Pergunta 12 - Base, cipher, bit shift - Insane

Após converter a entrada em bytes, faça três deslocamentos aritméticos de **um bit à esquerda**. Decodifique Base64, faça dois deslocamentos lógicos de um bit à esquerda, decodifique Base85 e finalize com ROT13. Trabalhe em blocos de oito bits para não misturar bytes vizinhos.

Resposta: `God...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os procedimentos estão no próprio texto.

## Referências complementares

- [Análise de Break It](https://blog.dhilipsanjay.in/ctfs/tryhackme/tryhackme/breakit) - sequências de operações por pergunta.
- [Explicação do autor da sala](https://deskel.github.io/posts/thm/break-it) - fundamentos das bases, cifras e deslocamentos.
