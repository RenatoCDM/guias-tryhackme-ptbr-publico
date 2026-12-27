# Mnemonic

- Sala: [TryHackMe - Mnemonic](https://tryhackme.com/room/mnemonic)
- Categoria: exploração web e sistemas
- Técnicas: enumeração web e FTP, ZIP e chave SSH protegidos, esteganografia e execução privilegiada.

## Preparação

Inicie somente a Lab Machine e conecte a Kali local à VPN. Use o IP da instância em todos os comandos. Prepare uma pasta temporária para o ZIP, a chave e a imagem; não publique esses artefatos.

### Tarefa 1, pergunta 1 - Iniciar a sala

Leia a introdução e clique em **Check**. Esta pergunta não recebe texto.

Resposta: sem entrada; clique em **Check**.

## Tarefa 2 - Enumerate

### Pergunta 1 - How many open ports?

Varra todas as portas TCP. Conte apenas as linhas marcadas como `open` na saída, sem contar serviços filtrados:

```bash
nmap -Pn -sV -p- <IP>
```

Resposta: `...`

### Pergunta 2 - what is the ssh port number?

Na mesma varredura, identifique a linha cujo serviço é `ssh`. Anote o número da porta TCP antes da barra. Uma varredura apenas das portas comuns pode deixar esse serviço de fora.

Resposta: `1...`

### Pergunta 3 - what is the name of the secret file?

Leia `robots.txt` no HTTP e siga o diretório indicado. Enumere os caminhos e extensões até encontrar o arquivo ZIP de backup; confirme sua existência pelo status HTTP e pelo tipo do arquivo após baixá-lo:

```bash
curl -s http://<IP>/robots.txt
curl -I http://<IP>/webmasters/<CAMINHO>/<ARQUIVO>.zip
file <ARQUIVO>.zip
```

Resposta: `bac...`

## Tarefa 3 - Credentials

### Pergunta 1 - ftp user name?

Converta o ZIP em hash e recupere sua senha com John. Extraia a nota dentro do arquivo: ela identifica a conta do FTP. Confirme o nome tentando um login antes de responder.

```bash
zip2john <ARQUIVO>.zip > zip.hash
john --wordlist=/usr/share/wordlists/rockyou.txt zip.hash
unzip <ARQUIVO>.zip
```

Resposta: `ftp...`

### Pergunta 2 - ftp password?

Teste a conta da nota no serviço FTP. Se a senha não estiver em outra pista da sala, use uma lista de palavras autorizada e valide o resultado com um login real:

```bash
hydra -l <USUARIO_FTP> -P /usr/share/wordlists/rockyou.txt ftp://<IP>
ftp <IP>
```

Resposta: `lov...`

### Pergunta 3 - What is the ssh username?

No FTP, liste também diretórios ocultos e procure as pastas `data-*`. A pasta com conteúdo traz `id_rsa` e uma nota que indica a conta SSH. Baixe os dois arquivos; responda com o usuário identificado na nota.

Resposta: `jam...`

### Pergunta 4 - What is the ssh password?

A chave `id_rsa` está protegida por frase secreta. Converta-a para John, recupere a frase e teste o acesso SSH na porta descoberta na tarefa 2:

```bash
ssh2john id_rsa > ssh.hash
john --wordlist=/usr/share/wordlists/rockyou.txt ssh.hash
chmod 600 id_rsa
ssh -p <PORTA_SSH> -i id_rsa <USUARIO_SSH>@<IP>
```

Resposta: `blu...`

### Pergunta 5 - What is the condor password?

Na conta SSH inicial, inspecione as pistas do diretório pessoal. Um nome em Base64 aponta para uma imagem; há também um arquivo de dados para o programa [Mnemonic](https://github.com/MustafaTanguner/Mnemonic). Decodifique os nomes, use a imagem e os dados no programa, e teste a senha obtida com `ssh -p <PORTA_SSH> condor@<IP>`. A outra pasta em Base64 contém uma flag, não a senha.

```bash
printf '%s' '<NOME_BASE64>' | base64 -d
```

Resposta: `pas...`

## Tarefa 4 - Hack the machine

### Pergunta 1 - user.txt

Decodifique os nomes das duas pastas em Base64 vistas na conta SSH inicial. Uma delas revela diretamente a flag de usuário; copie o texto decodificado completo para a sala.

Resposta: `THM{a5f...}`

### Pergunta 2 - root.txt

Entre como `condor` e execute `sudo -l`. Leia `/bin/examplecode.py`: a opção de saída usa `os.system(input(...))` quando a confirmação é um ponto. Execute o script permitido como root, selecione `0`, confirme com `.` e forneça `cat /root/root.txt` no prompt seguinte.

```bash
sudo /usr/bin/python3 /bin/examplecode.py
```

A pergunta pede o MD5 do **texto interno** da flag lida, sem `THM{` e `}` no cálculo. Monte a resposta final no formato `THM{<MD5>}`:

```bash
printf '%s' '<TEXTO_INTERNO_DA_FLAG>' | md5sum
```

Resposta: `THM{2a4...}`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referência

- [Análise técnica de Mnemonic](https://www.aldeid.com/wiki/TryHackMe-Mnemonic)
