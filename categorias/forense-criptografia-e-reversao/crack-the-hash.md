# Crack the hash

- Sala: [TryHackMe — Crack the hash](https://tryhackme.com/room/crackthehash)
- Categoria: forense, criptografia e reversão
- Técnicas: identificação de hash, wordlist, regras de mutação e sal.

A sala não requer Lab Machine. Copie cada hash para um arquivo de texto separado e identifique os formatos com `hashid -m`. O tamanho do digest ajuda, mas hashes de 32 caracteres podem ser MD5, MD4 ou NTLM; teste o algoritmo sugerido e confirme o candidato recalculando o hash.

## Nível 1

Use `rockyou` com Hashcat ou John para MD5 (`-m 0`), SHA-1 (`-m 100`) e SHA-256 (`-m 1400`). O prefixo `$2y$12$` indica bcrypt (`-m 3200`), cujo custo é muito maior. Observe a dica de comprimento da senha antes de montar um conjunto pequeno de candidatos. Um dos digests de 32 caracteres é MD4 (`-m 900`) e pode exigir regras como `best64.rule` para gerar variações da wordlist.

```sh
hashcat -a 0 -m <MODO> hashes.txt /usr/share/wordlists/rockyou.txt
hashcat -a 0 -m 900 -r /usr/share/hashcat/rules/best64.rule hash-md4.txt /usr/share/wordlists/rockyou.txt
```

## Nível 2

Os formatos são SHA-256 (`-m 1400`), NTLM (`-m 1000`), SHA-512 crypt com sal embutido (`-m 1800`) e SHA-1 com sal separado (`-m 160`). Para o último, grave a entrada como `hash:tryhackme`. Consulte o cabeçalho e o sal presente no próprio enunciado; não remova os caracteres `$` da cadeia SHA-512 crypt. Use `--show` com o mesmo modo para ver candidatos recuperados.

```sh
hashcat -a 0 -m 160 hash-com-sal.txt /usr/share/wordlists/rockyou.txt
hashcat -m 160 --show hash-com-sal.txt
```

Submeta cada texto original, respeitando maiúsculas e números. Na nossa execução, as nove respostas foram aceitas sem máquina de laboratório.

## Referência

- [Identificação de modos e exemplos da sala](https://hackhunt.github.io/tryhackme-writeups/crack-the-hash/)

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Level 1, hash 1 | `ea...` |
| - | 2 | Level 1, hash 2 | `pas...` |
| - | 3 | Level 1, hash 3 | `let...` |
| - | 4 | Level 1, hash 4 | `bl...` |
| - | 5 | Level 1, hash 5 | `Ete...` |
| - | 6 | Level 2, hash 1 | `pau...` |
| - | 7 | Level 2, hash 2 | `n63...` |
| - | 8 | Level 2, hash 3 | `wak...` |
| - | 9 | Level 2, hash 4 | `481...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
