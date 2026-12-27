# Juicy Details

[Sala na TryHackMe](https://tryhackme.com/room/juicydetails) · Challenge · Logs HTTP, FTP e SSH

## Preparação

Baixe o ZIP da sala e extraia `access.log`, `vsftpd.log` e `auth.log` na Kali local. Não é preciso iniciar Lab Machine. Mantenha os três logs lado a lado para correlacionar IP de origem, horário e serviço. Nas perguntas sobre ordem, use a primeira ocorrência no arquivo original, sem classificar alfabeticamente.

## Resolução

### Tarefa 1, pergunta 1 - Are you ready?

Leia a introdução e confirme que os três logs foram extraídos. A pergunta pede a frase curta de prontidão exibida no próprio enunciado; copie-a com pontuação.

Resposta: `I a...`

### Tarefa 2, pergunta 1 - Ferramentas na ordem de ocorrência

No `access.log`, filtre o IP que concentra a atividade suspeita. Leia os campos `User-Agent` e caminhos para reconhecer varredura, força bruta, injeção SQL, requisições manuais e enumeração de diretórios. Registre o primeiro quadro de cada ferramenta e ordene pelos registros do log:

```bash
grep -Ei 'nmap|hydra|sqlmap|curl|feroxbuster' access.log | less
```

Resposta: `nma...`

### Tarefa 2, pergunta 2 - Endpoint de brute force

Filtre as requisições repetidas de autenticação do mesmo IP no `access.log`. O caminho entre o método HTTP e o código de resposta é o endpoint atacado; copie somente o path, sem domínio ou query string.

Resposta: `/re...`

### Tarefa 2, pergunta 3 - Endpoint de SQL injection

Procure o `User-Agent` do sqlmap ou pedidos com `UNION SELECT` no `access.log`. Leia o caminho da requisição que contém o payload de SQL injection, separando-o do parâmetro após `?`.

Resposta: `/re...`

### Tarefa 2, pergunta 4 - Parâmetro da SQL injection

Na mesma URL da pergunta anterior, examine a query string antes do payload codificado. O nome à esquerda do sinal `=` é o parâmetro manipulado. Ele tem apenas um caractere, então a máscara não revela sua letra.

Resposta: `...`

### Tarefa 2, pergunta 5 - Endpoint de recuperação de arquivos

No `access.log`, siga as requisições do invasor após a injeção e filtre caminhos que apontam para a área de arquivos recuperáveis. Copie o path base usado para listar ou baixar os arquivos, sem o nome do arquivo individual.

Resposta: `/...`

### Tarefa 3, pergunta 1 - Seção usada para coletar emails

Compare as requisições repetidas do `access.log` a páginas de conteúdo do site. A seção consultada sistematicamente expõe endereços de e-mail em avaliações; identifique o nome dessa seção, não o endpoint de login.

Resposta: `pro...`

### Tarefa 3, pergunta 2 - Login após brute force

Filtre as respostas do endpoint de login da tarefa 2. Compare códigos e corpos de sucesso e fracasso; encontre a linha específica do login aceito. Copie a expressão e o horário exibidos no formato pedido, inclusive o fuso `+0000`.

Resposta: `Yay...`

### Tarefa 3, pergunta 3 - Informação extraída por SQL injection

Leia o payload `UNION SELECT` até a cláusula `FROM Users`. As colunas selecionadas indicam quais dados de usuário o invasor buscou. Envie os nomes dessas colunas na ordem do comando, separados por vírgula e espaço.

Resposta: `ema...`

### Tarefa 3, pergunta 4 - Arquivos visados

No `access.log`, filtre requisições `.bak` sob o endpoint de arquivos e confirme os downloads em `vsftpd.log`. Anote os dois nomes completos, com extensão, na ordem em que aparecem no ataque.

```bash
grep -E '/ftp/|\\.bak' access.log | less
grep -E 'DOWNLOAD|OK LOGIN' vsftpd.log
```

Resposta: `www...`

### Tarefa 3, pergunta 5 - Serviço e conta para obter arquivos

No `vsftpd.log`, encontre `OK LOGIN` da sessão que baixou os arquivos da pergunta anterior. Leia o serviço e a conta usada; alguns registros abreviam o nome, então confira a forma exigida pela pergunta.

Resposta: `ftp...`

### Tarefa 3, pergunta 6 - Serviço e conta para obter shell

No `auth.log`, filtre `Accepted password` e `session opened` depois dos downloads. Identifique o serviço de acesso remoto e o nome da conta cuja sessão abriu, distinguindo-o do login FTP.

Resposta: `ssh...`

Confirme as respostas uma a uma na sala e remova o ZIP temporário após a análise.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referência complementar

- [Correlação dos três logs](https://chaudhary1337.github.io/p/tryhackme-juicy-details-writeup/).
