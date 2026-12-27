# Brute It

[Sala na TryHackMe](https://tryhackme.com/room/bruteit) · Challenge · Hydra, chave SSH, John e sudo

## Reconhecimento e painel web

Inicie apenas a Lab Machine e conecte a Kali local à VPN da mesma região. Use `nmap -Pn -sC -sV <IP>` para identificar serviços, versões e distribuição Linux. Enumere diretórios HTTP com uma wordlist pequena; a rota administrativa contém um formulário de login. Veja o código-fonte da página para obter o nome de usuário.

### Pergunta 1 - Iniciar máquina

Confirme no painel da sala que a Lab Machine está ativa e mostrou seu IP. A etapa só requer clicar em **Check**.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 2 - Portas abertas

Conte as linhas com estado `open` no resultado de `nmap -Pn -sC -sV <IP>`. Se o host ocultar portas padrão, amplie para `-p-` antes de registrar a quantidade.

Resposta: `...`

### Pergunta 3 - Versão do SSH

Na linha da porta SSH do Nmap, copie a identificação completa do servidor OpenSSH, incluindo os sufixos de distribuição exibidos.

Resposta: `Ope...`

### Pergunta 4 - Versão do Apache

Na linha HTTP da mesma varredura, anote o número da versão do Apache. Confira também o cabeçalho `Server` com `curl -I http://<IP>/`.

Resposta: `2.4...`

### Pergunta 5 - Distribuição Linux

Use o sufixo de pacote do OpenSSH e do Apache visto no Nmap ou no cabeçalho HTTP para identificar a distribuição do alvo.

Resposta: `Ubu...`

### Pergunta 6 - Diretório oculto

Execute `gobuster dir -u http://<IP>/ -w /usr/share/wordlists/dirb/common.txt` e abra a rota que contém o formulário de administração. Copie a rota relativa com a barra inicial.

Resposta: `/ad...`

Teste a senha desse único usuário no alvo da sala. Substitua `<ROTA_ADMIN>` pela rota descoberta na enumeração, incluindo a barra final. Ajuste os nomes dos campos e a mensagem de falha ao HTML que aparecer no formulário:

```bash
hydra -l <USUARIO> -P /usr/share/wordlists/rockyou.txt <IP> http-post-form '<ROTA_ADMIN>:user=^USER^&pass=^PASS^:Username or password invalid'
```

Entre no painel. Ele contém a flag web e uma chave SSH privada. Salve a chave com as linhas `BEGIN` e `END` intactas; não publique seu conteúdo.

### Pergunta 7 - Credenciais do painel

Extraia o usuário do código-fonte da página administrativa e execute o Hydra acima usando os nomes reais dos campos. Confirme a senha encontrada com login no próprio painel e registre o par no formato pedido pela sala.

Resposta: `adm...`

### Pergunta 10 - Flag web

Após o login no painel, localize a flag exibida na área administrativa e copie seu texto completo. Não confunda essa flag com a chave RSA mostrada na mesma página.

Resposta: `THM{bru...}`

## Chave SSH e usuário

Converta a chave protegida para o formato do John e teste a frase secreta:

```bash
ssh2john id_rsa > id_rsa.hash
john --wordlist=/usr/share/wordlists/rockyou.txt id_rsa.hash
john --show id_rsa.hash
chmod 600 id_rsa
ssh -i id_rsa <USUARIO_SSH>@<IP>
```

O usuário SSH é indicado no painel. Informe a frase encontrada quando o cliente solicitar e leia `user.txt` na conta.

### Pergunta 8 - Frase da chave RSA

Leia `john --show id_rsa.hash` e use a frase retornada no `ssh -i id_rsa <USUARIO_SSH>@<IP>`. A autenticação bem-sucedida valida a resposta.

Resposta: `roc...`

### Pergunta 9 - user.txt

Na sessão SSH da conta indicada pelo painel, confirme `whoami` e execute `cat ~/user.txt`. Copie a flag integral.

Resposta: `THM{a_p...}`

## Escalada

Use `sudo -l` para identificar o comando liberado. Nessa sala, a permissão de leitura do arquivo de senhas permite obter o hash da conta root. Extraia apenas a linha necessária de `/etc/shadow`, identifique o tipo de hash e teste-a com John ou Hashcat. Uma alternativa para ler a flag final é usar diretamente o binário autorizado com sudo, se a regra permitir o caminho completo:

```bash
sudo -l
sudo /bin/cat /etc/shadow
sudo /bin/cat /root/root.txt
```

### Pergunta 11 - Senha de root

Se a pergunta exigir a senha e não o hash, copie apenas a linha de root de `/etc/shadow`, identifique seu formato e teste-a com John ou Hashcat. Confirme a senha candidata pelo resultado da ferramenta; não envie a linha de hash como resposta.

Resposta: `foo...`

### Pergunta 12 - root.txt

Use o comando de leitura autorizado por `sudo -l` para abrir `/root/root.txt` e copie a flag completa. Verifique que o caminho foi lido com o privilégio permitido.

Resposta: `THM{pr1...}`

Envie cada resposta na sala, confirme 100% e encerre a Lab Machine. Apague a chave e os hashes temporários ao concluir.

## Referência complementar

- [Brute It no HackMD](https://hackmd.io/@hydraa/rkQEl9qmZx) — mostra a sequência entre o painel, a chave RSA e a permissão sudo.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
