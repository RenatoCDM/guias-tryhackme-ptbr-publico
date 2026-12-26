# Breaking RSA

Sala: [Breaking RSA](https://tryhackme.com/room/breakrsa) · Categoria: Challenge

## Chave pública e fatoração

1. Inicie a Lab Machine, conecte a Kali local à VPN e enumere as portas TCP com `nmap -sC -sV -p- IP`. Há SSH e HTTP.
2. Enumere diretórios do servidor web com `gobuster dir -u http://IP/ -w /usr/share/wordlists/dirb/common.txt`. No diretório oculto, baixe a chave pública `id_rsa.pub` e leia quaisquer pistas de uso da conta SSH.
3. Confira o tamanho da chave com `ssh-keygen -l -f id_rsa.pub`. Converta a chave, se necessário, com `ssh-keygen -e -m PEM -f id_rsa.pub`. Em Python, importe-a com `Crypto.PublicKey.RSA.import_key(...)` e imprima `key.n` e `key.e`.
4. A falha está na escolha de primos muito próximos. Use fatoração de Fermat: parta de `a = isqrt(n)`, aumente `a` até `a*a-n` ser quadrado perfeito `b*b`, então calcule `p=a+b` e `q=a-b`. Confira `p*q == n` e `abs(p-q)`.
5. Com `e = 65537`, calcule `phi=(p-1)*(q-1)` e `d=pow(e,-1,phi)`. Gere a chave privada com `RSA.construct((n,e,d,p,q)).export_key()`, salve em arquivo PEM e aplique `chmod 600`.
6. Conecte-se por SSH usando a conta indicada nas pistas e `ssh -i chave.pem USUARIO@IP`. Leia a flag solicitada e encerre a Lab Machine. Apague a chave privada gerada e os downloads temporários ao terminar.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Número de serviços | `...` |
| - | 2 | Diretório de desenvolvimento | `dev...` |
| - | 3 | Bits da chave | `40...` |
| - | 4 | Últimos dez dígitos de `n` | `122...` |
| - | 5 | Fatorar `n` | Sem resposta; clique em **Check** |
| - | 6 | Diferença entre fatores | `15...` |
| - | 7 | Gerar chave privada | Sem resposta; clique em **Check** |
| - | 8 | Flag final | `bre...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
