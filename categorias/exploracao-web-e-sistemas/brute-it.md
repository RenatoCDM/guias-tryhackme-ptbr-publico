# Brute It

[Sala na TryHackMe](https://tryhackme.com/room/bruteit) · Challenge · Hydra, chave SSH, John e sudo

## Reconhecimento e painel web

Inicie apenas a Lab Machine e conecte a Kali local à VPN da mesma região. Use `nmap -Pn -sC -sV <IP>` para identificar serviços, versões e distribuição Linux. Enumere diretórios HTTP com uma wordlist pequena; a rota administrativa contém um formulário de login. Veja o código-fonte da página para obter o nome de usuário.

Teste a senha desse único usuário no alvo da sala. Substitua `<ROTA_ADMIN>` pela rota descoberta na enumeração, incluindo a barra final. Ajuste os nomes dos campos e a mensagem de falha ao HTML que aparecer no formulário:

```bash
hydra -l <USUARIO> -P /usr/share/wordlists/rockyou.txt <IP> http-post-form '<ROTA_ADMIN>:user=^USER^&pass=^PASS^:Username or password invalid'
```

Entre no painel. Ele contém a flag web e uma chave SSH privada. Salve a chave com as linhas `BEGIN` e `END` intactas; não publique seu conteúdo.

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

## Escalada

Use `sudo -l` para identificar o comando liberado. Nessa sala, a permissão de leitura do arquivo de senhas permite obter o hash da conta root. Extraia apenas a linha necessária de `/etc/shadow`, identifique o tipo de hash e teste-a com John ou Hashcat. Uma alternativa para ler a flag final é usar diretamente o binário autorizado com sudo, se a regra permitir o caminho completo:

```bash
sudo -l
sudo /bin/cat /etc/shadow
sudo /bin/cat /root/root.txt
```

Envie cada resposta na sala, confirme 100% e encerre a Lab Machine. Apague a chave e os hashes temporários ao concluir.

## Referência complementar

- [Brute It no HackMD](https://hackmd.io/@hydraa/rkQEl9qmZx) — mostra a sequência entre o painel, a chave RSA e a permissão sudo.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Iniciar máquina | Sem resposta; clique em **Check** |
| - | 2 | Portas abertas | `...` |
| - | 3 | Versão do SSH | `Ope...` |
| - | 4 | Versão do Apache | `2.4...` |
| - | 5 | Distribuição Linux | `Ubu...` |
| - | 6 | Diretório oculto | `/ad...` |
| - | 7 | Credenciais do painel | `adm...` |
| - | 8 | Frase da chave RSA | `roc...` |
| - | 9 | user.txt | `THM{a_p...}` |
| - | 10 | Flag web | `THM{bru...}` |
| - | 11 | Senha de root | `foo...` |
| - | 12 | root.txt | `THM{pr1...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
