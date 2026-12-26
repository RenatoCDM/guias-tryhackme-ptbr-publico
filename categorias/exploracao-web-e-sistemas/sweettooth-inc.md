# Sweettooth Inc.

Sala: [Sweettooth Inc.](https://tryhackme.com/room/sweettoothinc) · Categoria: Challenge

## Da telemetria ao acesso SSH

1. Inicie somente a Lab Machine e conecte a Kali local à VPN. Enumere todos os serviços com `nmap -sC -sV -p- IP`. A base InfluxDB aparece na porta 8086; o SSH do alvo usa 2222.
2. Consulte `http://IP:8086/debug/requests` para descobrir um usuário da base. Examine também `/debug/vars` para outro nome de usuário presente na aplicação.
3. A versão vulnerável do InfluxDB aceita um JWT `HS256` assinado com segredo vazio (CVE-2019-20933). Gere um token com o usuário encontrado e uma expiração futura; envie `Authorization: Bearer TOKEN` ao endpoint `/query`, passando `db` e `q` na query string. Confirme o acesso com `SHOW DATABASES`.
4. Na base `tanks`, consulte `SHOW MEASUREMENTS` e `SELECT * FROM water_tank` para localizar a leitura no timestamp pedido. Na base `mixer`, use `SELECT MAX(motor_rpm) FROM mixer_stats`. Na base `creds`, consulte `SELECT * FROM ssh` para recuperar usuário e senha de SSH.
5. Entre com `ssh -p 2222 USUARIO@IP` e leia `~/user.txt`. Não coloque a senha em histórico persistente.

## Docker e o host

6. No contêiner, confira `id`, `ps aux` e as permissões de `/var/run/docker.sock`. O socket está acessível ao usuário, e um processo `socat` o expõe localmente na porta 8080. Abra um túnel SSH: `ssh -p 2222 -L 18080:127.0.0.1:8080 USUARIO@IP`.
7. Da Kali, faça uma requisição HTTP para `http://127.0.0.1:18080/containers/json`. Use a API Docker (`POST /containers/NOME/exec` e `POST /exec/ID/start`) ou um cliente Docker apontado para o túnel para executar `cat /root/root.txt` no contêiner como root.
8. A VM concede ao contêiner acesso ao dispositivo de bloco do host. Com root no contêiner, liste discos com `fdisk -l`, monte a partição Linux em um diretório temporário e leia a segunda flag em `root/root.txt` da árvore montada. Desmonte a partição e encerre a Lab Machine.

## Validação desta execução

As consultas e as três flags foram obtidas diretamente da VM e aceitas pelo TryHackMe. A sala marcou 100%; o modal informou **0 pontos ganhos**. A Kali local foi usada, sem AttackBox. Os passos também podem ser comparados com as análises de [MarCorei7](https://marcorei7.wordpress.com/2021/08/04/172-sweettooth-inc/) e [Online Blog Zone](https://onlineblogzone.com/tryhackme-sweettooth-inc-writeup/). Este guia omite flags, usuários e senhas completos.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Start the machine and wait 5 minutes for it to startup. | Pendente |
| 2 | 1 | Do a TCP portscan. What is the name of the database software running on one of these ports? | Pendente |
| 3 | 1 | What is the database user you find? | Pendente |
| 3 | 2 | What was the temperature of the water tank at 1621346400 (UTC Unix Timestamp)? | Pendente |
| 3 | 3 | What is the highest rpm the motor of the mixer reached? | Pendente |
| 3 | 4 | What username do you find in one of the databases? | Pendente |
| 3 | 5 | user.txt | Pendente |
| 4 | 1 | /root/root.txt | Pendente |
| 5 | 1 | The second /root/root.txt | Pendente |
| 6 | 1 | This is a room by ripcurlz and ms.geeky. We hope you enjoyed it :) | Pendente |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
