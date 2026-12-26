# The Last Trial

[Abrir a sala no TryHackMe](https://tryhackme.com/room/thelasttrial)

Esta etapa investiga a instalação de um aplicativo malicioso no macOS de Lucas. A Lab Machine é uma estação Linux com a imagem APFS em `/home/ubuntu/Lucas_Disk.img`. Toda a análise abaixo é feita sobre a imagem, sem executar o aplicativo suspeito.

## Montar a imagem

Abra o Terminal da Lab Machine e monte o volume de dados indicado pela sala:

```bash
sudo apfs-fuse -v 4 /home/ubuntu/Lucas_Disk.img /home/ubuntu/mac_mount
```

Os arquivos do sistema aparecem sob `/home/ubuntu/mac_mount/root`. Use `sudo` nas consultas, pois várias entradas do perfil do usuário não são legíveis pela conta `ubuntu`.

## 1. Localizar o site do download

O Safari mantém um histórico de transferências no perfil do usuário. Extraia apenas os campos de caminho, URL e horário:

```bash
sudo plistutil -p \
  /home/ubuntu/mac_mount/root/Users/lucasrivera/Library/Safari/Downloads.plist \
  | grep -E 'DownloadEntry(URL|Path|Date)'
```

`DownloadEntryURL` aponta para o site e o caminho do pacote. Separe o domínio desse valor.

## 2. Identificar o pacote baixado

No resultado da mesma consulta, `DownloadEntryPath` identifica o nome salvo em `Downloads`. Use o nome do arquivo, incluindo a extensão.

## 3. Obter a hora de instalação

O registro de instalações do macOS permite distinguir a hora do download da hora em que o pacote foi instalado:

```bash
sudo plistutil -p \
  /home/ubuntu/mac_mount/root/Library/Receipts/InstallHistory.plist \
  | grep -A12 -B5 DevelopAI
```

Encontre a entrada cujo `displayName` corresponde ao instalador e leia o campo `date`. O horário está em UTC (`+0000`); use o formato `AAAA-MM-DD HH:MM:SS` solicitado pela sala.

## 4. Identificar a primeira permissão TCC

O banco TCC do usuário registra as solicitações de acesso a pastas protegidas. Copie o banco para uma área gravável antes da consulta:

```bash
sudo cp \
  '/home/ubuntu/mac_mount/root/Users/lucasrivera/Library/Application Support/com.apple.TCC/TCC.db' \
  /tmp/lucas-tcc.db

sudo sqlite3 /tmp/lucas-tcc.db \
  "select service,client,last_modified from access where lower(client) like '%develop%' order by last_modified;"
```

O `client` do aplicativo suspeito possui entradas para Desktop, Downloads e Documents. A primeira linha na ordem de `last_modified` é a permissão pedida inicialmente. Informe o identificador completo do campo `service`.

## 5. Localizar o destino de exfiltração

Procure o aplicativo instalado e os arquivos de inicialização associados:

```bash
sudo find \
  /home/ubuntu/mac_mount/root/Applications \
  /home/ubuntu/mac_mount/root/Users/lucasrivera/Library \
  -iname '*develop*' -print
PERSIST_PLIST=$(sudo find /home/ubuntu/mac_mount/root/Users/lucasrivera/Library \
  -name 'com.developai.agent.plist' -print -quit)
PERSIST_DIR=$(dirname "$PERSIST_PLIST")
printf 'Diretório de persistência: %s\n' "$PERSIST_DIR"
```

O script `DevelopAI.sh` define uma variável com a URL remota e depois usa `curl -X POST` para enviar um arquivo compactado. Leia somente as linhas necessárias:

```bash
sudo grep -En 'https?://|curl' \
  "$PERSIST_DIR/DevelopAI.sh"
```

A resposta é o valor completo da variável de destino, incluindo o esquema `http://` e a porta.

## 6. Confirmar a persistência

O mesmo diretório do usuário contém `com.developai.agent.plist` e o script `DevelopAI.sh`. Leia o plist para confirmar o comando disparado pelo mecanismo de inicialização; se abriu outro terminal, repita a busca do arquivo antes:

```bash
PERSIST_PLIST=$(sudo find /home/ubuntu/mac_mount/root/Users/lucasrivera/Library \
  -name 'com.developai.agent.plist' -print -quit)
sudo plistutil -p "$PERSIST_PLIST"
basename "$(dirname "$PERSIST_PLIST")"
```

O local do plist e sua referência ao script identificam o tipo de persistência. Não confunda esse mecanismo do perfil do usuário com um serviço de sistema em `LaunchDaemons`.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What was the website from which the user downloaded the malicious application's installer? | `dev...` |
| 1 | 2 | What is the name of the malicious application's installer? | `Dev...` |
| 1 | 3 | When was the malicious application installed in the system? | `202...` |
| 1 | 4 | Which TCC permission did the application request first? | `kTC...` |
| 1 | 5 | What is the full C2 URL to which the application exfiltrated data? | `htt...` |
| 1 | 6 | Which persistence mechanism did the application use? | `Lau...` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar à série Honeynet Collapse](README.md)
