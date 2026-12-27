# Crack the hash

- Sala: [TryHackMe - Crack the hash](https://tryhackme.com/room/crackthehash)
- Categoria: forense, criptografia e reversão
- Técnicas: identificação de hash, wordlist, regras de mutação e sal.

## Preparação

A sala não requer Lab Machine. Copie cada digest para um arquivo de texto separado e identifique formatos prováveis com `hashid -m`. Um digest de 32 caracteres pode ser MD5, MD4 ou NTLM; o comprimento sozinho não prova o algoritmo. Para cada candidato, use `hashcat --show` com o mesmo modo e, se possível, recalcule o hash da senha obtida.

## Resolução

### Tarefa 1, pergunta 1 - Level 1, hash 1

O primeiro digest do nível tem 32 caracteres hexadecimais e usa MD5. Salve-o em `hash1.txt` e teste `hashcat -a 0 -m 0 hash1.txt /usr/share/wordlists/rockyou.txt`. Leia a senha com `hashcat -m 0 --show hash1.txt`.

Resposta: `e...`

### Tarefa 1, pergunta 2 - Level 1, hash 2

O segundo digest tem 40 caracteres hexadecimais, compatíveis com SHA-1. Use `hashcat -a 0 -m 100 hash2.txt /usr/share/wordlists/rockyou.txt` e confirme com `hashcat -m 100 --show hash2.txt`. Preserve a capitalização da senha recuperada.

Resposta: `pas...`

### Tarefa 1, pergunta 3 - Level 1, hash 3

O terceiro digest tem 64 caracteres hexadecimais e usa SHA-256. Teste a wordlist com `hashcat -a 0 -m 1400 hash3.txt /usr/share/wordlists/rockyou.txt` e extraia o texto claro com `--show` no modo 1400.

Resposta: `let...`

### Tarefa 1, pergunta 4 - Level 1, hash 4

O prefixo `$2y$12$` do quarto hash identifica bcrypt com custo 12. Use `hashcat -a 0 -m 3200 hash4.txt /usr/share/wordlists/rockyou.txt`. Observe a dica de comprimento na sala e reduza o conjunto de candidatos se necessário; bcrypt é muito mais lento que MD5 ou SHA-1.

Resposta: `b...`

### Tarefa 1, pergunta 5 - Level 1, hash 5

O último digest de 32 caracteres deste nível é MD4, não MD5. Teste `hashcat -m 900` com `rockyou.txt`; se não encontrar a senha, aplique as variações de `best64.rule`: `hashcat -a 0 -m 900 -r /usr/share/hashcat/rules/best64.rule hash5.txt /usr/share/wordlists/rockyou.txt`. Confira o resultado com `--show`.

Resposta: `Ete...`

### Tarefa 2, pergunta 1 - Level 2, hash 1

O primeiro hash do segundo nível usa SHA-256 sem sal separado. Salve-o em `hash6.txt` e execute `hashcat -a 0 -m 1400 hash6.txt /usr/share/wordlists/rockyou.txt`. A resposta é o texto claro recuperado, não o digest.

Resposta: `pau...`

### Tarefa 2, pergunta 2 - Level 2, hash 2

O segundo digest tem 32 caracteres, mas foi gerado por NTLM. Use `hashcat -a 0 -m 1000 hash7.txt /usr/share/wordlists/rockyou.txt` e confirme o texto claro com `hashcat -m 1000 --show hash7.txt`.

Resposta: `n63...`

### Tarefa 2, pergunta 3 - Level 2, hash 3

O terceiro hash começa com `$6$` e contém sal e parâmetros no próprio texto: é SHA-512 crypt. Preserve a cadeia inteira, inclusive os símbolos `$`, e execute `hashcat -a 0 -m 1800 hash8.txt /usr/share/wordlists/rockyou.txt`. Leia a senha com `--show`.

Resposta: `wak...`

### Tarefa 2, pergunta 4 - Level 2, hash 4

O último hash é SHA-1 com sal separado. Grave a entrada no formato `hash:tryhackme` mostrado pelo enunciado e use `hashcat -a 0 -m 160 hash-com-sal.txt /usr/share/wordlists/rockyou.txt`. Confirme a senha com `hashcat -m 160 --show hash-com-sal.txt`.

Resposta: `481...`

Submeta os nove textos claros, respeitando maiúsculas e números.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referência

- [Identificação de modos e exemplos da sala](https://hackhunt.github.io/tryhackme-writeups/crack-the-hash/).