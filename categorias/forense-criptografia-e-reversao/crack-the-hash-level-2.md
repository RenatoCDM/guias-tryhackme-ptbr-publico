# Crack The Hash Level 2

Guia da sala [Crack The Hash Level 2](https://tryhackme.com/room/crackthehashlevel2). As tarefas 1 a 5 ensinam identificação de hashes e criação de listas; a tarefa 6 apresenta nove senhas a recuperar. Use John the Ripper, Hashcat e Python na Kali local. Inicie apenas a Lab Machine para ler o **Password Advisor** no IP da sala. O guia não publica as senhas recuperadas.

## Tarefas de preparação

- **Hash identification:** compare comprimento e sintaxe dos hashes com a saída do Haiti. Um hash de 320 bits leva a um algoritmo menos comum que SHA-256. O exemplo de Keccak-256 pede os códigos de Hashcat e John, não o texto do hash.
- **Wordlists:** em `wordlistctl`, a opção `-l` usa arquivos locais. Liste a categoria de senhas, descomprima RockYou e anote o caminho completo produzido para a pergunta da sala; `wordlistctl list -g usernames` mostra os nomes da outra categoria.
- **Rules:** crie uma regra local de John para acrescentar dois dígitos a cada entrada da lista `10k-most-common.txt`. Teste os candidatos com `john --wordlist=<LISTA> --rules=<REGRA> --stdout` antes de atacar o SHA-1 da tarefa.
- **Custom wordlists:** a mutação de raças de cães alterna maiúsculas e troca `s` por `$`. Para o exemplo de CeWL, a palavra solicitada é a última do arquivo gerado, não a última palavra exibida no terminal. O TTPassGen demonstra a combinação de PINs e letras, mas a lista completa ultrapassa 1 GB; gere candidatos em fluxo ou use uma busca direcionada ao formato do hash.

## Nove conselhos do Password Advisor

Abra `http://<IP>/advice/1.html` até `/advice/9.html` para entender o contexto antes de escolher o algoritmo e a lista. Confirme cada candidato calculando o hash localmente ou com `john --show` antes de submetê-lo.

| Conselho | Tipo e origem dos candidatos | Transformação |
| --- | --- | --- |
| 1 | MD5; lista de nomes masculinos em inglês | Inicial maiúscula, quatro dígitos e um símbolo ao final. |
| 2 | MD5; lista de nomes femininos em inglês | Inicial maiúscula, dois dígitos e um símbolo ao final. |
| 3 | MD5; cidades do México | Remova espaços e aplique substituições leet, como `a` por `@` e `o` por `0`. |
| 4 | SHA-1; nome completo do personagem da página | Teste todas as combinações de maiúsculas e minúsculas. |
| 5 | MD5; letra de música da cantora citada | Inverta a frase candidata, preservando espaços e maiúsculas. |
| 6 | MD5; número telefônico de Sint Maarten | Prefixo internacional `+1721`, seguido dos sete dígitos locais. |
| 7 | SHA3-512; dicionário RockYou | Teste a lista sem mutação; diferencie SHA3-512 de SHA-512. |
| 8 | BLAKE2b-512; palavras da página indicada pelo conselho | Repita cada palavra duas a cinco vezes e compare o digest. |
| 9 | SHA-512 crypt (`$6$`); RockYou | Forneça o hash completo, incluindo o sal, a John ou Hashcat. |

Exemplos de comandos, substituindo o caminho e o hash da tarefa:

```bash
printf '%s\n' '<HASH>' > hash.txt
john --format=raw-md5 --wordlist=<LISTA> --rules=<REGRA> hash.txt
john --show --format=raw-md5 hash.txt
hashcat -m 17600 -a 0 hash.txt /usr/share/wordlists/rockyou.txt
```

Para conferir um candidato com Python sem uma ferramenta de cracking:

```python
import hashlib
print(hashlib.md5('<CANDIDATO>'.encode()).hexdigest())
print(hashlib.sha1('<CANDIDATO>'.encode()).hexdigest())
print(hashlib.sha3_512('<CANDIDATO>'.encode()).hexdigest())
```

Na tarefa 5, uma lista com dez mil PINs e mais de dezoito mil sufixos cria mais de 180 milhões de combinações. Antes de escrever esse arquivo inteiro, examine a máscara pedida e gere somente candidatos compatíveis. Responda às sete tarefas, confirme **Correct Answer** em todas as questões e encerre a Lab Machine após a conclusão em 100%.

## Perguntas por tarefa### Tarefa 2, pergunta 1 - instalar Haiti

Instale ou confirme Haiti na Kali com `haiti --help`; leia as instruções da sala. A pergunta apenas confirma a preparação.

Resposta: sem entrada; clique em **Check**.

### Tarefa 2, pergunta 2 - tipo do hash longo

Copie o hash de 320 bits do enunciado e rode `haiti <HASH>`. Compare comprimento e assinatura com os algoritmos sugeridos; registre o nome completo.

Resposta: `RIP...`

### Tarefa 2, pergunta 3 - código Hashcat para Keccak-256

Consulte o exemplo Keccak-256 em `hashcat --help` e leia o número do modo na mesma linha.

Resposta: `178...`

### Tarefa 2, pergunta 4 - código John para Keccak-256

Consulte `john --list=formats` e localize o nome de formato para Keccak-256, sem usar o modo numérico de Hashcat.

Resposta: `raw...`

### Tarefa 3, pergunta 1 - comando de busca RockYou

Pesquise RockYou com `wordlistctl search rockyou` e confirme que a ferramenta lista a coleção. Depois clique em Check.

Resposta: sem entrada; clique em **Check**.

### Tarefa 3, pergunta 2 - opção para acervo local

Em `wordlistctl`, consulte `--help` e identifique a opção que limita a busca ao acervo local. O valor tem dois caracteres.

Resposta: `-...`

### Tarefa 3, pergunta 3 - instalar RockYou

Instale a lista RockYou conforme as instruções de `wordlistctl` e descomprima o arquivo na categoria de senhas. A etapa só pede Check.

Resposta: sem entrada; clique em **Check**.

### Tarefa 3, pergunta 4 - caminho após descompressão

Após a descompressão, use `find /usr/share/wordlists -iname "rockyou.txt"` e copie o caminho absoluto retornado.

Resposta: `/us...`

### Tarefa 3, pergunta 5 - primeira lista de usuários

Rode `wordlistctl list -g usernames`. Leia o primeiro nome na listagem da categoria de usernames.

Resposta: `Com...`

### Tarefa 4, pergunta 1 - preparar configuração John

Crie uma cópia local da configuração de regras do John e confirme com `john --list=rules` que ela pode ser carregada. Marque Check.

Resposta: sem entrada; clique em **Check**.

### Tarefa 4, pergunta 2 - criar regra de dois dígitos

Adicione uma regra que anexa dois dígitos a cada palavra e teste-a com `john --wordlist=10k-most-common.txt --rules=<REGRA> --stdout`; confira o formato das saídas e marque Check.

Resposta: sem entrada; clique em **Check**.

### Tarefa 4, pergunta 3 - senha SHA1

Salve o SHA-1 fornecido e rode John com a lista de 10 mil senhas e a regra dos dois dígitos. Use `john --show` e recalcule SHA-1 do candidato para confirmar.

Resposta: `moo...`

### Tarefa 5, pergunta 1 - preparar lista de cães

Obtenha a lista de raças de cães indicada pela sala e normalize apenas como o enunciado pede. Marque a preparação em Check.

Resposta: sem entrada; clique em **Check**.

### Tarefa 5, pergunta 2 - gerar lista no Mentalist

No Mentalist, importe a lista e configure alternância de maiúsculas e substituição `s` por `$`. Exporte amostra e confirme as mutações antes de Check.

Resposta: sem entrada; clique em **Check**.

### Tarefa 5, pergunta 3 - senha MD5 da lista de cães

Use a lista mutada contra o MD5 da tarefa com `john --format=raw-md5` ou Hashcat. Recalcule MD5 da senha recuperada para validar.

Resposta: `mOl...`

### Tarefa 5, pergunta 4 - preparar CeWL

Instale ou confirme CeWL e verifique `cewl --help` antes de marcar Check.

Resposta: sem entrada; clique em **Check**.

### Tarefa 5, pergunta 5 - última palavra da lista example.org

Gere a lista a partir da página indicada e leia a última linha do **arquivo salvo** com `tail -n 1 <LISTA>`; não use a última linha do terminal.

Resposta: `inf...`

### Tarefa 5, pergunta 6 - gerar PINs

Use TTPassGen para produzir PINs de quatro dígitos, preservando zeros iniciais; confirme a quantidade esperada e marque Check.

Resposta: sem entrada; clique em **Check**.

### Tarefa 5, pergunta 7 - gerar letras minúsculas

Gere a lista de letras minúsculas no tamanho solicitado pela tarefa. Inspecione primeiras e últimas entradas antes de Check.

Resposta: sem entrada; clique em **Check**.

### Tarefa 5, pergunta 8 - combinar listas

Combine PINs e sufixos no formato do exemplo. Como o produto cartesiano pode ultrapassar 1 GB, teste em fluxo ou restrinja os candidatos com a máscara do hash; marque Check após validar a combinação.

Resposta: sem entrada; clique em **Check**.

### Tarefa 5, pergunta 9 - senha MD5 da lista combinada

Rode a lista combinada contra o MD5 da tarefa. Recalcule `hashlib.md5(candidato.encode()).hexdigest()` para confirmar a senha antes de enviar.

Resposta: `155...`

### Tarefa 6, pergunta 1 - Advice 1

Abra `/advice/1.html`. Para o MD5, gere nomes masculinos com inicial maiúscula, quatro dígitos e um símbolo final. Compare cada digest ao hash da página.

Resposta: `Zac...`

### Tarefa 6, pergunta 2 - Advice 2

Abra `/advice/2.html`. Use nomes femininos em inglês com inicial maiúscula, dois dígitos e símbolo final; valide o candidato por MD5.

Resposta: `Ang...`

### Tarefa 6, pergunta 3 - Advice 3

Abra `/advice/3.html`. Gere nomes de cidades mexicanas sem espaços e aplique as trocas leet indicadas, como `a→@` e `o→0`; compare MD5.

Resposta: `Tl@...`

### Tarefa 6, pergunta 4 - Advice 4

Abra `/advice/4.html`. Extraia o nome completo do personagem citado e teste combinações de caixa; `itertools.product` sobre letras ajuda a calcular SHA-1 de cada variante.

Resposta: `Dav...`

### Tarefa 6, pergunta 5 - Advice 5

Abra `/advice/5.html`. Ache a frase da música referida, preserve espaços e caixa, inverta seus caracteres e compare o MD5.

Resposta: `uoy...`

### Tarefa 6, pergunta 6 - Advice 6

Abra `/advice/6.html`. Use o prefixo de Sint Maarten `+1721` e gere os sete dígitos locais conforme a pista. Compare o MD5 da cadeia com o sinal de mais.

Resposta: `+17...`

### Tarefa 6, pergunta 7 - Advice 7

Abra `/advice/7.html`. Use RockYou sem mutações contra SHA3-512; selecione SHA3-512, não SHA-512, e confira o digest com `hashlib.sha3_512`.

Resposta: `!@#...`

### Tarefa 6, pergunta 8 - Advice 8

Abra `/advice/8.html`. Colete palavras da página apontada, repita cada candidata de duas a cinco vezes e compare com BLAKE2b-512 via `hashlib.blake2b`.

Resposta: `hac...`

### Tarefa 6, pergunta 9 - Advice 9

Abra `/advice/9.html`. Salve o hash `$6$` completo, inclusive sal, e use John ou Hashcat com RockYou. Confirme o candidato com `john --show`.

Resposta: `kak...`

### Tarefa 7, pergunta 1 - agradecimento

Leia a mensagem de encerramento após completar as tarefas e clique em Check; não há entrada textual.

Resposta: sem entrada; clique em **Check**.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.