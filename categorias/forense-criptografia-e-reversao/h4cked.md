# h4cked

[Sala na TryHackMe](https://tryhackme.com/room/h4cked) · Challenge · PCAP, FTP, shell reverso e escalada Linux

## Preparação

Baixe a captura da tarefa 1 e abra-a no Wireshark da Kali. Responda primeiro às perguntas sobre o incidente histórico; só depois inicie a Lab Machine para a flag final. A credencial FTP da máquina atual pode diferir da senha observada na captura.

## Resolução

### Pergunta 1 - Serviço alvo

Filtre a captura por `ftp` e observe o protocolo das tentativas repetidas de login, a porta de destino e os comandos `USER`/`PASS`. Envie o nome do serviço atacado, não o número da porta.

Resposta: `F...`

### Pergunta 2 - Ferramenta de força bruta

Examine a frequência das tentativas `USER`/`PASS` e a sequência de senhas candidatas. Identifique a ferramenta de automação de logins indicada pelo padrão de força bruta e pela pista da própria pergunta; confirme o nome usado no relatório do incidente.

Resposta: `Hyd...`

### Pergunta 3 - Nome de usuário

Liste as requisições `USER` do FTP e correlacione cada uma com a resposta de autenticação. O usuário da sessão que termina em login aceito é o pedido; descarte nomes testados sem sucesso.

```bash
tshark -r Capture.pcapng \
  -Y 'ftp.request.command == "USER" || ftp.request.command == "PASS"' \
  -T fields -e frame.number -e ftp.request.command -e ftp.request.arg
```

Resposta: `jen...`

### Pergunta 4 - Senha no PCAP

No mesmo fluxo TCP da autenticação aceita, leia o `PASS` imediatamente posterior ao `USER` da pergunta 3. Esta é a senha vista na captura histórica, que pode não funcionar na VM atual.

Resposta: `pas...`

### Pergunta 5 - Diretório FTP após o login

Use **Follow → TCP Stream** na sessão FTP aceita e encontre `PWD` após o login. A resposta do servidor informa o diretório de trabalho; copie o caminho absoluto, com barras.

Resposta: `/va...`

### Pergunta 6 - Nome do backdoor

Continue o fluxo FTP até o comando `STOR` que envia um arquivo para o diretório publicado. O argumento de `STOR` é o nome do backdoor, com extensão.

Resposta: `she...`

### Pergunta 7 - URL do backdoor

Siga o fluxo `ftp-data` da transferência anterior e exporte o conteúdo PHP para análise, sem executá-lo. Um comentário no arquivo identifica a página de origem do shell reverso; copie a URL completa.

Resposta: `htt...`

### Pergunta 8 - Comando após o shell reverso

Localize a conexão TCP de retorno provocada pelo arquivo PHP e use **Follow TCP Stream**. Após a abertura do shell, anote o primeiro comando manual enviado pelo invasor, antes da consulta de hostname.

Resposta: `who...`

### Pergunta 9 - Hostname

No mesmo fluxo do shell, encontre a execução de `hostname` e leia sua saída imediata. Envie o nome da máquina mostrado no PCAP, não o endereço IP.

Resposta: `w...`

### Pergunta 10 - Comando para abrir TTY

Procure no fluxo reverso o comando Python que importa `pty` e invoca `spawn` para criar um Bash interativo. Copie a linha completa com aspas e parênteses exatamente como transmitida.

Resposta: `pyt...`

### Pergunta 11 - Comando para obter shell root

Após o TTY, siga os comandos de mudança de usuário e `sudo` até o primeiro shell de root. Envie o comando que efetivamente abre esse shell, não a verificação posterior com `id`.

Resposta: `sud...`

### Pergunta 12 - Projeto no GitHub

No fluxo do shell de root, localize `git clone` e extraia o nome final do repositório indicado pela URL. Confira o nome no projeto público, sem copiar o endereço inteiro.

Resposta: `Rep...`

### Pergunta 13 - Tipo do backdoor

Leia a descrição e o código do projeto identificado na pergunta 12. Classifique o mecanismo de persistência que ele instala no sistema; a resposta é o tipo de ferramenta, não o nome do projeto.

Resposta: `roo...`

### Pergunta 14 - flag.txt

Inicie a Lab Machine e conecte a Kali à VPN. Descubra a **senha atual** apenas da conta FTP identificada no PCAP, por exemplo `hydra -l <USUARIO_DO_PCAP> -P /usr/share/wordlists/rockyou.txt IP ftp`. Entre por FTP, envie um shell reverso PHP para o diretório publicado e abra `nc -lvnp <PORTA>` na Kali antes de visitar o arquivo pelo HTTP. No shell, confirme `id`, estabilize com Python se necessário, troque para a conta FTP usando a senha atual e examine `sudo -l`. Use a elevação permitida pelo laboratório, leia `flag.txt` no diretório do projeto sob `/root` e envie o conteúdo.

Resposta: `ebc...`

Encerre a Lab Machine após confirmar a conclusão da sala.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referência complementar

- [Sequência do PCAP e do acesso Linux](https://www.aldeid.com/wiki/TryHackMe-h4cked).
