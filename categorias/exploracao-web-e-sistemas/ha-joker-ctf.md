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

## Conferência das perguntas

### Pergunta 1 - Enumerar serviços

Execute `nmap -Pn -sT -sV -p- <IP>` e confira os serviços identificados; esta etapa só pede confirmação.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 2 - Versão do Apache

Leia a versão do Apache no Nmap e compare-a ao cabeçalho `Server` da página HTTP.

Resposta: `2.4...`

### Pergunta 3 - Porta sem autenticação

Compare as duas portas HTTP com `curl -I`; registre a que permite abrir a página sem credenciais.

Resposta: `8...`

### Pergunta 4 - Arquivo secreto

Na porta aberta, enumere arquivos comuns com `gobuster` e abra o texto de segredo encontrado. Copie o nome do arquivo, com extensão.

Resposta: `sec...`

### Pergunta 5 - Arquivo com informação do backend

No mesmo servidor, localize a página PHP que mostra módulos e configuração do backend. Copie o nome do arquivo.

Resposta: `php...`

### Pergunta 6 - Usuário no diálogo

Leia a conversa no arquivo de segredo. Anote a conta citada pelos interlocutores e use-a na tentativa de Basic Auth.

Resposta: `jok...`

### Pergunta 7 - Porta com Basic Authentication

Consulte o cabeçalho da outra porta HTTP e confirme `WWW-Authenticate: Basic`. Copie seu número de porta.

Resposta: `8...`

### Pergunta 8 - Senha do Basic Authentication

Execute Hydra para somente a conta do diálogo na porta Basic Auth e valide a senha entrando na página protegida.

Resposta: `han...`

### Pergunta 9 - Diretório de administração

Com o Basic Auth, enumere os diretórios do CMS e abra a rota do painel de administração. Copie o caminho relativo.

Resposta: `/ad...`

### Pergunta 10 - Arquivo de backup

Amplie a enumeração para `.zip` e baixe o arquivo de backup identificado na área protegida. Copie seu nome, com extensão.

Resposta: `bac...`

### Pergunta 11 - Senha do ZIP

Execute `zip2john` e `john` conforme os comandos acima. Valide a frase encontrada abrindo o ZIP.

Resposta: `han...`

### Pergunta 12 - Super Duper User

No SQL extraído do ZIP, localize a tabela de usuários do Joomla e copie o login da conta com privilégios máximos, não o nome de exibição.

Resposta: `adm...`

### Pergunta 13 - Senha do Super Duper User

Extraia o hash bcrypt dessa conta, teste-o com John e valide a senha no painel Joomla.

Resposta: `abc...`

### Pergunta 14 - Dono da shell

Após executar um comando pelo template PHP, rode `id` e copie o nome do usuário efetivo da shell web.

Resposta: `www...`

### Pergunta 15 - Grupo adicional

Na mesma saída `id`, identifique o grupo extra que permite gerenciar contêineres.

Resposta: `l...`

### Pergunta 16 - Criar shell TTY

Execute `python3 -c 'import pty; pty.spawn("/bin/bash")'` e confirme que a shell aceita comandos interativos.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 17 - Pesquisa sobre LXD

Confira os grupos de `id` e a documentação do LXD para entender a montagem de diretórios do host em contêiner privilegiado.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 18 - Pesquisar LXD e verificar imagens disponíveis

Execute `lxc image list` e anote uma imagem existente antes de criar o contêiner.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 19 - Montar raiz no contêiner

Crie um contêiner privilegiado com a raiz do host mapeada em `/mnt` e confirme que `/mnt/root` contém os arquivos do host.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 20 - Arquivo em /root

Liste `/mnt/root` dentro do contêiner e copie somente o nome do arquivo pedido, com sua extensão.

Resposta: `fin...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
