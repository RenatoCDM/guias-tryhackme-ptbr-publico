# Clocky

Sala: [Clocky](https://tryhackme.com/room/clocky) · Categoria: Challenge

## Arquivos expostos e recuperação de conta

### Pergunta 1 - Flag 1

Inicie a Lab Machine e aguarde os serviços. Enumere as portas TCP com `nmap -Pn -sV -p- <IP>` e consulte `curl -s http://<IP>:8000/robots.txt`. A primeira flag está no texto do `robots.txt`; copie-a integralmente e anote as extensões bloqueadas para a próxima busca.

Resposta: `THM{14b...}`

### Pergunta 2 - Flag 2

Enumere arquivos com as extensões `.zip`, `.sql` e `.bak` no site. Baixe `index.zip`, liste seu conteúdo com `unzip -l index.zip` e extraia-o. A segunda flag está no pacote junto de `app.py`; procure `THM{` nos arquivos extraídos e copie a flag correspondente.

Resposta: `THM{1d3...}`

### Pergunta 3 - Flag 3

Leia as rotas de `app.py`. O token de redefinição de senha é `SHA-1` da representação truncada do horário do servidor e do nome do usuário em maiúsculas. Solicite redefinição para a conta administrativa, extraia o cabeçalho HTTP `Date` e gere os 100 candidatos para a fração de segundo. Teste-os em `/password_reset?token=`, defina uma senha temporária e entre no painel. Leia a terceira flag na área administrativa.

Resposta: `THM{ee6...}`

## SSRF, credenciais e root

No painel, teste a função que consulta uma localização por URL. O filtro impede acesso direto a localhost, mas segue redirecionamentos. Sirva um redirecionamento HTTP controlado para uma URL interna e compare as respostas. Para alguns endereços, a representação hexadecimal de `127.0.0.1` contorna o filtro.

### Pergunta 4 - Flag 4

Use o redirecionamento na função de localização para alcançar o serviço interno. Localize e leia `database.sql`; procure a quarta flag no dump e distinga-a da senha de conta que também aparece ali.

Resposta: `THM{350...}`

### Pergunta 5 - Flag 5

Teste a senha obtida em `database.sql` com os usuários identificados no código Flask. Entre por SSH na conta correspondente, confirme `whoami` e leia a quinta flag no diretório pessoal.

Resposta: `THM{e57...}`

### Pergunta 6 - Flag 6

Na conta SSH, examine o `.env` da aplicação para obter as credenciais MySQL. Consulte os usuários e hashes `caching_sha2_password`, converta o hash ao formato Hashcat `7401` e teste uma wordlist local. Use a senha recuperada em `su root`, confirme `id` e leia `/root/flag6.txt`. Encerre a Lab Machine e remova ZIP e hashes temporários.

Resposta: `THM{6ad...}`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
