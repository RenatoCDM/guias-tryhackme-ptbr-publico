# Simple CTF

- Sala: [TryHackMe — Simple CTF](https://tryhackme.com/room/easyctf)
- Categoria: exploração web e sistemas
- Técnica central: SQL injection no CMS Made Simple e elevação de privilégios via Vim.

## Reconhecimento

Inicie a máquina da sala e faça uma varredura de serviços. Anote a porta não padrão do SSH, além de FTP e HTTP. Enumere os diretórios web com `gobuster dir` ou ferramenta equivalente. O caminho `/simple` expõe o CMS Made Simple; confira sua versão no rodapé e nas páginas de administração.

## Acesso inicial

A versão instalada está associada a uma SQL injection cega sem autenticação. Pesquise os avisos da versão do CMS, anote a CVE para a pergunta e estude o código do exploit antes de executá-lo na instalação. Ele permite extrair o nome de usuário, o hash e o salt. Quebre o hash usando um modo de hash com salt compatível; confirme o formato usado pelo exploit em vez de tratar a sequência como MD5 puro.

Use as credenciais recuperadas no SSH, passando a porta encontrada na enumeração. A prova do usuário fica no diretório pessoal.

## Elevação de privilégios

Execute `sudo -l`. O usuário pode abrir o Vim com privilégios; dentro do editor, `:!/bin/sh` inicia um shell com esses privilégios. Confirme a identidade com `id` e leia a prova em `/root`.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Serviços abaixo da porta 1000 | `...` |
| - | 2 | Serviço na porta mais alta | `s...` |
| - | 3 | CVE usado | `CVE...` |
| - | 4 | Tipo de vulnerabilidade | `sq...` |
| - | 5 | Senha | `sec...` |
| - | 6 | Serviço para login | `s...` |
| - | 7 | Flag de usuário | `G00...` |
| - | 8 | Outro usuário em /home | `sun...` |
| - | 9 | Binário para shell privilegiado | `v...` |
| - | 10 | Flag de root | `W3l...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referências

- [Busca de vulnerabilidades no NVD](https://nvd.nist.gov/vuln/search) — filtre pelo CMS e pela versão identificada.
- [GTFOBins — Vim](https://gtfobins.github.io/gtfobins/vim/)
- [Walkthrough de apoio](https://cipherssecurity.com/tryhackme-simple-ctf-walkthrough/)
