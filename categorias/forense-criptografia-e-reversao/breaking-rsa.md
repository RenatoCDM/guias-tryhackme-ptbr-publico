# Breaking RSA

Sala: [Breaking RSA](https://tryhackme.com/room/breakrsa) · Categoria: Challenge

## Preparação

Inicie a Lab Machine e conecte a Kali local à VPN. Use o IP informado pela sala e mantenha uma cópia da chave pública encontrada durante a enumeração. A falha criptográfica é a escolha de dois fatores primos muito próximos.

## Resolução

### Pergunta 1 - Número de serviços

Enumere todas as portas TCP com `nmap -sC -sV -p- IP` e conte somente os serviços abertos na saída final. Confira se o scan terminou antes de responder.

Resposta: `...`

### Pergunta 2 - Diretório de desenvolvimento

Enumere os caminhos do serviço HTTP com `gobuster dir -u http://IP/ -w /usr/share/wordlists/dirb/common.txt`. Entre no diretório que guarda artefatos de desenvolvimento e confirme que ele contém uma chave pública `id_rsa.pub`; envie apenas o nome do diretório.

Resposta: `dev...`

### Pergunta 3 - Bits da chave

Baixe `id_rsa.pub` do diretório anterior e execute `ssh-keygen -l -f id_rsa.pub`. O primeiro número exibido é o tamanho da chave em bits, distinto do expoente público.

Resposta: `4...`

### Pergunta 4 - Últimos dez dígitos de `n`

Converta a chave para PEM com `ssh-keygen -e -m PEM -f id_rsa.pub > id_rsa_public.pem`, se necessário. Em Python, importe-a com `Crypto.PublicKey.RSA.import_key` e imprima `str(key.n)[-10:]`. O resultado são os dez últimos dígitos decimais do módulo, não sua representação hexadecimal.

Resposta: `122...`

### Pergunta 5 - Fatorar `n`

Use a fatoração de Fermat no módulo `n`: comece em `a = isqrt(n)`, aumente `a` até `a*a - n` ser quadrado perfeito `b*b` e calcule `p=a+b`, `q=a-b`. Confirme `p*q == n` antes de marcar a etapa; não envie os fatores num campo de texto.

Resposta: sem entrada; clique em **Check**.

### Pergunta 6 - Diferença entre fatores

Com os fatores validados na pergunta anterior, execute `abs(p-q)` no mesmo script Python. Envie a diferença decimal, sem sinais nem separadores de milhar.

Resposta: `1...`

### Pergunta 7 - Gerar chave privada

Calcule `phi=(p-1)*(q-1)`, `d=pow(e,-1,phi)` e gere a chave com `RSA.construct((n,e,d,p,q)).export_key()`. Salve-a em PEM, aplique `chmod 600 chave.pem` e confira se `ssh-keygen -y -f chave.pem` produz a chave pública esperada. Esta pergunta só registra que a chave foi gerada.

Resposta: sem entrada; clique em **Check**.

### Pergunta 8 - Flag final

Use a conta indicada pelas pistas do servidor web e conecte com `ssh -i chave.pem USUARIO@IP`. Depois do login, procure o arquivo de flag solicitado pela sala e leia seu conteúdo. Encerre a Lab Machine e apague a chave privada gerada e os downloads temporários ao terminar.

Resposta: `bre...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
