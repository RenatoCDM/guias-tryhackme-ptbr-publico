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

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 2 | 1 | instalar Haiti | Sem resposta; clique em **Check** |
| 2 | 2 | tipo do hash longo | `RIP...` |
| 2 | 3 | código Hashcat para Keccak-256 | `178...` |
| 2 | 4 | código John para Keccak-256 | `raw...` |
| 3 | 1 | comando de busca RockYou | Sem resposta; clique em **Check** |
| 3 | 2 | opção para acervo local | `...` |
| 3 | 3 | instalar RockYou | Sem resposta; clique em **Check** |
| 3 | 4 | caminho após descompressão | `/us...` |
| 3 | 5 | primeira lista de usuários | `Com...` |
| 4 | 1 | preparar configuração John | Sem resposta; clique em **Check** |
| 4 | 2 | criar regra de dois dígitos | Sem resposta; clique em **Check** |
| 4 | 3 | senha SHA1 | `moo...` |
| 5 | 1 | preparar lista de cães | Sem resposta; clique em **Check** |
| 5 | 2 | gerar lista no Mentalist | Sem resposta; clique em **Check** |
| 5 | 3 | senha MD5 da lista de cães | `mOl...` |
| 5 | 4 | preparar CeWL | Sem resposta; clique em **Check** |
| 5 | 5 | última palavra da lista example.org | `inf...` |
| 5 | 6 | gerar PINs | Sem resposta; clique em **Check** |
| 5 | 7 | gerar letras minúsculas | Sem resposta; clique em **Check** |
| 5 | 8 | combinar listas | Sem resposta; clique em **Check** |
| 5 | 9 | senha MD5 da lista combinada | `155...` |
| 6 | 1 | Advice 1 | `Zac...` |
| 6 | 2 | Advice 2 | `Ang...` |
| 6 | 3 | Advice 3 | `Tl@...` |
| 6 | 4 | Advice 4 | `Dav...` |
| 6 | 5 | Advice 5 | `uoy...` |
| 6 | 6 | Advice 6 | `+17...` |
| 6 | 7 | Advice 7 | `!@#...` |
| 6 | 8 | Advice 8 | `hac...` |
| 6 | 9 | Advice 9 | `kak...` |
| 7 | 1 | agradecimento | Sem resposta; clique em **Check** |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
