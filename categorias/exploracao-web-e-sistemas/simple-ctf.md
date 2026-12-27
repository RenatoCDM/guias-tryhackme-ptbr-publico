# Simple CTF

- Sala: [TryHackMe — Simple CTF](https://tryhackme.com/room/easyctf)
- Categoria: exploração web e sistemas
- Técnica central: SQL injection no CMS Made Simple e elevação de privilégios via Vim.

## Pergunta 1 - Serviços abaixo da porta 1000

Inicie a Lab Machine e varra todas as portas com `nmap -sC -sV -p- IP`. Conte as linhas em estado `open` cujo número da porta é menor que 1000.

Resposta: `...`

## Pergunta 2 - Serviço na porta mais alta

No mesmo resultado, localize a porta aberta com o maior número. Leia o nome do serviço na coluna `SERVICE`, sem enviar o número da porta.

Resposta: `s...`

## Pergunta 3 - CVE usado

Enumere os caminhos web com `gobuster dir`; em `/simple`, identifique CMS Made Simple e sua versão no rodapé ou na administração. Pesquise o aviso dessa versão no NVD e anote o identificador da injeção SQL cega sem autenticação.

Resposta: `CVE...`

## Pergunta 4 - Tipo de vulnerabilidade

Leia a descrição técnica do aviso e o parâmetro atacado pelo exploit. A falha permite extrair dados do banco por consultas SQL cegas; envie a sigla do tipo de vulnerabilidade pedida pela sala.

Resposta: `s...`

## Pergunta 5 - Senha

Examine o código do exploit antes de executá-lo contra `/simple`. Ele extrai usuário, hash e salt. Identifique o formato combinado e teste a lista de palavras com o modo de hash apropriado; confira a senha resultante.

Resposta: `sec...`

## Pergunta 6 - Serviço para login

Volte à varredura e identifique o serviço de acesso remoto em porta não padrão. Use-o com o usuário e a senha extraídos do CMS, informando explicitamente a porta observada.

Resposta: `s...`

## Pergunta 7 - Flag de usuário

Após o login remoto, confirme a identidade com `id`, localize a prova no diretório pessoal e leia seu conteúdo. Preserve espaços e pontuação ao enviar.

Resposta: `G00...`

## Pergunta 8 - Outro usuário em /home

Na mesma shell, execute `ls -la /home` e anote o nome da outra conta com diretório pessoal. Não confunda o nome do usuário com o diretório do serviço web.

Resposta: `sun...`

## Pergunta 9 - Binário para shell privilegiado

Execute `sudo -l` e leia o binário que o usuário pode iniciar com privilégios. O comando deve ser identificado antes da escalada.

Resposta: `v...`

## Pergunta 10 - Flag de root

Abra o editor permitido por `sudo -l` e execute `:!/bin/sh` para obter uma shell privilegiada. Confirme com `id`, leia a prova em `/root` e encerre a Lab Machine.

Resposta: `W3l...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referências

- [Busca de vulnerabilidades no NVD](https://nvd.nist.gov/vuln/search) — filtre pelo CMS e pela versão identificada.
- [GTFOBins — Vim](https://gtfobins.github.io/gtfobins/vim/)
