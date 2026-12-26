# Poster

[Sala na TryHackMe](https://tryhackme.com/room/poster) · Challenge · PostgreSQL, Metasploit e credenciais reutilizadas

## Serviço de banco de dados

Inicie apenas a Lab Machine e use a Kali local conectada à VPN da TryHackMe. Varra o IP com `nmap -Pn -sC -sV -p- <IP>`; identifique o RDBMS exposto e sua porta. No `msfconsole`, pesquise módulos PostgreSQL por função, em vez de escolher pelo índice de uma lista que muda entre versões:

```text
search postgres
use <MODULO_DE_LOGIN_ENCONTRADO>
set RHOSTS <IP_DA_SALA>
run
```

Anote o par de credenciais aceito. Com ele, pesquise os módulos PostgreSQL por finalidade e escolha o de execução SQL para rodar `select version()`; escolha o de extração de hashes e conte apenas as linhas de usuários retornadas; por fim, escolha o de leitura de arquivos para consultar `/etc/passwd` com a conta autenticada. Copie os caminhos completos exibidos pelo `search` para as perguntas da sala.

## Execução e usuários locais

Procure o módulo de exploração cujo nome descreve `COPY FROM PROGRAM` e configure `RHOSTS`, credenciais e `LHOST` para o IP da interface VPN da Kali. Se o módulo falhar ao criar tabela temporária, altere a opção `TABLENAME` para um nome ainda não existente e execute novamente.

O shell inicial é da conta PostgreSQL. Faça `id`, examine `/home`, leia os arquivos de configuração web em `/var/www/html` e confira se alguma senha de banco foi reutilizada por um usuário local. A flag de usuário está protegida pela conta dona do arquivo; use `su` com a credencial obtida para lê-la. Depois confira `sudo -l` nessa conta e, se a regra permitir, leia `/root/root.txt`.

Envie os caminhos completos dos módulos sem abreviar, confirme 100% na sala e encerre a Lab Machine.

## Referência complementar

- [Análise de Poster no aldeid](https://www.aldeid.com/wiki/TryHackMe-Poster) — detalha a enumeração PostgreSQL e o pivô para o usuário local.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | SGBD instalado | `pos...` |
| - | 2 | Porta do SGBD | `54...` |
| - | 3 | Introdução aos módulos Metasploit | Sem resposta; clique em **Check** |
| - | 4 | Módulo de enumeração de credenciais | `aux...` |
| - | 5 | Credenciais encontradas | `pos...` |
| - | 6 | Módulo de execução SQL | `aux...` |
| - | 7 | Versão PostgreSQL | `9.5...` |
| - | 8 | Módulo de dump de hashes | `aux...` |
| - | 9 | Quantidade de hashes | `...` |
| - | 10 | Módulo de leitura de arquivos | `aux...` |
| - | 11 | Módulo de execução de comandos | `exp...` |
| - | 12 | user.txt | `THM{pos...}` |
| - | 13 | root.txt | `THM{c0n...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
