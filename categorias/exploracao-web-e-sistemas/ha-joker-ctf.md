# HA Joker CTF

[Sala na TryHackMe](https://tryhackme.com/room/jokerctf) · Challenge · Web, Joomla e LXD

## Enumeração

Inicie apenas a Lab Machine e conecte a Kali local à VPN da mesma região. Faça um levantamento de serviços e versões:

```bash
IP=<IP_DA_SALA>
nmap -Pn -sT -sV -p- "$IP"
```

Há duas portas HTTP. Compare o cabeçalho `Server` e as respostas sem credenciais. Na porta que aceita acesso anônimo, enumere os arquivos com uma wordlist e leia a conversa do arquivo de segredo; anote o usuário mencionado. Examine também a página de informação do PHP. A outra porta usa **HTTP Basic Authentication**.

## Autenticação e backup

Teste senhas apenas para o usuário identificado no arquivo de segredo e no alvo da sala. O Hydra aceita esse esquema com `http-get` e a porta explícita:

```bash
hydra -l <USUARIO> -P /usr/share/wordlists/rockyou.txt -s <PORTA> "$IP" http-get /
```

Após autenticar, enumere diretórios e extensões de arquivo no CMS, inclusive `.zip`. O diretório administrativo e um backup compactado são os próximos achados. Baixe o ZIP com HTTP Basic Auth. Extraia o hash e teste uma wordlist:

```bash
zip2john <ARQUIVO_ZIP_ENCONTRADO> > backup.hash
john --wordlist=/usr/share/wordlists/rockyou.txt backup.hash
```

No SQL extraído, encontre a tabela de usuários do Joomla e a entrada de administrador. Separe o nome de login do nome de exibição. O campo da senha é bcrypt; grave apenas o hash em arquivo e use `john` para testá-lo com a wordlist. As senhas devem ser obtidas na sua execução; não há credenciais completas neste guia.

## Acesso e LXD

Entre no painel administrativo do Joomla e obtenha execução de comandos por um template PHP controlado no laboratório. Identifique o usuário e os grupos com `id`; um grupo permite gerenciar contêineres LXD. Para estabilizar o shell, use `python3 -c 'import pty; pty.spawn("/bin/bash")'` e ajuste o terminal.

Verifique imagens disponíveis com `lxc image list`. Se houver uma imagem apropriada, crie um contêiner privilegiado e mapeie a raiz do host para `/mnt` dentro dele. Confirme o conteúdo de `/mnt/root` e informe **apenas o nome** do arquivo pedido pela última pergunta. Essa etapa demonstra que a permissão de controle do LXD permite ler o sistema de arquivos do host; não confunda a raiz do contêiner com a raiz do host.

Envie as respostas individualmente na sala e encerre a Lab Machine após a confirmação de 100%.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | 1 - Enumerar serviços | Sem resposta; clique em **Check** |
| - | 2 | 2 - Versão do Apache | `2.4...` |
| - | 3 | 3 - Porta sem autenticação | `...` |
| - | 4 | 4 - Arquivo secreto | `sec...` |
| - | 5 | 5 - Arquivo com informação do backend | `php...` |
| - | 6 | 6 - Usuário no diálogo | `jok...` |
| - | 7 | 7 - Porta com Basic Authentication | `80...` |
| - | 8 | 8 - Senha do Basic Authentication | `han...` |
| - | 9 | 9 - Diretório de administração | `/ad...` |
| - | 10 | 10 - Arquivo de backup | `bac...` |
| - | 11 | 11 - Senha do ZIP | `han...` |
| - | 12 | 12 - Super Duper User | `adm...` |
| - | 13 | 13 - Senha do Super Duper User | `abc...` |
| - | 14 | 14 - Dono da shell | `www...` |
| - | 15 | 15 - Grupo adicional | `l...` |
| - | 16 | 16 - Criar shell TTY | Sem resposta; clique em **Check** |
| - | 17 | 17 - Pesquisa sobre LXD | Sem resposta; clique em **Check** |
| - | 18 | 18 - Pesquisar LXD e verificar imagens disponíveis | Sem resposta; clique em **Check** |
| - | 19 | 19 - Montar raiz no contêiner | Sem resposta; clique em **Check** |
| - | 20 | 20 - Arquivo em /root | `fin...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
