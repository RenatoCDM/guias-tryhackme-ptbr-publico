# Rabbit Hole

Sala: [Rabbit Hole](https://tryhackme.com/room/rabbitholeqq) · Categoria: Challenge · Dificuldade: Hard

## Preparação

Inicie a Lab Machine, aguarde os serviços subirem e conecte sua Kali à VPN. Substitua `<IP>` pelo endereço da instância. A enumeração encontra SSH na porta 22 e uma aplicação PHP na 80:

```bash
IP='<IP>'
nmap -Pn -sV -p22,80 "$IP"
curl -s "http://$IP/" | head -40
```

A aplicação oferece cadastro e login. O texto da sala avisa que as tentativas de autenticação são monitoradas; a página inicial também mostra uma tabela de horários de login. Cadastre um usuário de teste e confira que, após autenticar, seu nome participa da consulta que preenche essa tabela. É uma **injeção SQL de segunda ordem**: o valor entra no banco pelo cadastro e se torna SQL quando a página autenticada o reutiliza.

Para verificar a posição refletida, registre um nome como `" UNION SELECT 1,"proof" -- -`, entre com a senha escolhida e observe `proof` na tabela. A primeira coluna do `UNION` precisa ser numérica; a segunda é exibida em células de no máximo 16 caracteres.

## Tarefa 1, pergunta 1 - What is the flag?

Consulte `information_schema.processlist` por meio desse segundo campo. A rotina de login automático do administrador executa uma consulta com sua senha em texto claro dentro de `md5('...')`. O processo é rápido, então repita o carregamento da página até capturar a consulta. O [auxiliar](scripts/rabbit_processlist.py) registra a conta de teste, cria a sessão e consulta continuamente a tabela; oito cláusulas `UNION ALL` leem segmentos sucessivos de 16 caracteres do campo `info` e recompõem a senha da consulta observada:

```bash
python3 scripts/rabbit_processlist.py "$IP" --seconds 300
```

O auxiliar usa a biblioteca `requests` do Python. Na Kali, instale-a com `sudo apt install python3-requests` caso não esteja disponível.

Se nada aparecer no primeiro ciclo, execute novamente: a rotina ocorre periodicamente. Confirme que o resultado contém `SELECT * from users` e `password=md5('...')`; não confunda o valor com hashes armazenados de outras contas. Use a senha extraída para entrar pelo SSH como `admin`, confirme a identidade e leia a flag no diretório inicial:

```bash
ssh admin@"$IP"
id
cat ~/flag.txt
```

Resposta: `THM{thi...}`

Encerre a Lab Machine após validar a resposta.

## Arquivos auxiliares

| Arquivo | Uso |
| --- | --- |
| [rabbit_processlist.py](scripts/rabbit_processlist.py) | Explora a injeção armazenada, fragmenta a consulta em células de 16 caracteres e extrai a senha do login monitorado. |
