# Clocky

Sala: [Clocky](https://tryhackme.com/room/clocky) · Categoria: Challenge

## Arquivos expostos e recuperação de conta

1. Inicie a Lab Machine e aguarde alguns minutos pelos serviços. Enumere as portas TCP; o site em `8000` publica um `robots.txt` com a primeira flag e pistas sobre extensões de arquivos bloqueadas para indexação.
2. Enumere arquivos com as extensões `.zip`, `.sql` e `.bak`. Baixe `index.zip`; nele estão a segunda flag e o código Flask em `app.py`.
3. Leia as rotas do código. O token de redefinição de senha é `SHA-1` de uma representação truncada do horário do servidor e do nome do usuário em maiúsculas. Solicite redefinição para a conta administrativa, extraia o cabeçalho HTTP `Date` e gere os 100 candidatos para a fração de segundo. Teste-os em `/password_reset?token=` e defina uma senha temporária para entrar no painel. A terceira flag aparece no acesso administrativo.

## SSRF, credenciais e root

4. No painel, teste a função que consulta uma localização por URL. O filtro impede acesso direto a localhost, mas segue redirecionamentos. Sirva um redirecionamento HTTP controlado para uma URL interna e compare as respostas. Para alguns endereços, a representação hexadecimal de `127.0.0.1` contorna o filtro.
5. Localize e leia `database.sql` no serviço interno. O dump contém a quarta flag e uma senha que pode ser testada com os usuários identificados no código. Entre por SSH na conta correspondente e leia a quinta flag em seu diretório.
6. Na conta SSH, examine o `.env` da aplicação para obter as credenciais MySQL. Consulte os usuários e os hashes `caching_sha2_password`. Converta o hash ao formato Hashcat `7401`, teste uma wordlist local e use a senha recuperada para `su root`. Leia a sexta flag em `/root/flag6.txt`.
7. Encerre a Lab Machine e remova o ZIP e hashes temporários.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Flag 1 | `THM{14b...}` |
| - | 2 | Flag 2 | `THM{1d3...}` |
| - | 3 | Flag 3 | `THM{ee6...}` |
| - | 4 | Flag 4 | `THM{350...}` |
| - | 5 | Flag 5 | `THM{e57...}` |
| - | 6 | Flag 6 | `THM{6ad...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
