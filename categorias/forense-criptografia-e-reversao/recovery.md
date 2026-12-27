# Recovery

Sala: [Recovery](https://tryhackme.com/room/recovery) · Categoria: Challenge

## Preparação

Use a Kali local conectada à VPN do TryHackMe. Inicie a Lab Machine e obtenha as credenciais SSH apresentadas no enunciado. O painel de recuperação em `http://IP:1337` mostra uma flag quando cada dano é reparado; atualize-o após cada etapa. Antes de modificar arquivos, faça cópias e registre permissões e conteúdo para poder comparar o resultado.

Se o login imprimir mensagens sem parar ou terminar a sessão, execute comandos SSH sem shell interativo, por exemplo `ssh alex@IP 'id; tail -n 10 ~/.bashrc'`. Não execute o binário suspeito `fixutil` na sua Kali; examine-o com `file`, `strings`, `readelf` e Ghidra.

## Resolução

### Tarefa 1, pergunta 1 - Flag 0

Inspecione o fim de `/home/alex/.bashrc` por SSH remoto. A mensagem repetida vem de um laço acrescentado ao arquivo de inicialização do Bash. Compare-o com `/etc/skel/.bashrc`, salve uma cópia do arquivo alterado e restaure o modelo original no diretório de Alex. Confira o login interativo e atualize o painel da porta 1337; a primeira flag aparece quando o laço deixa de executar.

Resposta: `THM{d8b...}`

### Tarefa 1, pergunta 2 - Flag 1

Investigue por que as sessões ainda são encerradas periodicamente: liste `/etc/cron.d` e leia `/etc/cron.d/evil`. A tarefa executa `/opt/brilliant_script.sh` como root; o script encerra processos `bash`. Preserve a tarefa e uma cópia do script até preparar o acesso privilegiado descrito na próxima pergunta. Depois, substitua a ação maliciosa por um comando inofensivo ou remova a tarefa, verifique que a sessão permanece aberta por mais de um ciclo e atualize o painel.

Resposta: `THM{4c3...}`

### Tarefa 1, pergunta 3 - Flag 2

Antes de desativar o cron, confira as permissões de `/opt/brilliant_script.sh`: ele é gravável pelo usuário inicial, mas executado por root. No laboratório, use essa diferença para conceder temporariamente SUID a `/bin/bash`, espere um ciclo do cron e abra `/bin/bash -p`. Confirme com `id` e restaure o script para uma ação inofensiva; retire também o SUID temporário depois de obter a sessão privilegiada.

Analise `fixutil` e a biblioteca `/lib/x86_64-linux-gnu/liblogging.so` em Ghidra. A rotina maliciosa preservou uma cópia da biblioteca original; compare `oldliblogging.so` e `/tmp/logging.so`, guarde cópias e restaure a versão legítima no nome `liblogging.so`. Confira o carregamento da biblioteca e atualize o painel para obter esta flag.

Resposta: `THM{72f...}`

### Tarefa 1, pergunta 4 - Flag 3

Na função `LogIncorrectAttempt` da biblioteca alterada, identifique a gravação em `/root/.ssh/authorized_keys`. Com a sessão privilegiada, compare o arquivo atual com a chave inserida pela rotina e remova somente a entrada não autorizada, preservando as demais. Verifique as permissões do diretório `.ssh` e do arquivo, então atualize o painel.

Resposta: `THM{70f...}`

### Tarefa 1, pergunta 5 - Flag 4

A mesma função adiciona uma conta local com UID 0. Use `awk -F: '$3==0 {print $1,$3,$4}' /etc/passwd` para distinguir a conta criada de `root`. Inspecione também `/etc/shadow`; remova a conta não autorizada com as ferramentas de administração do sistema e confirme que resta apenas a conta root legítima com UID 0. Atualize o painel para revelar a flag.

Resposta: `THM{b07...}`

### Tarefa 1, pergunta 6 - Flag 5

Em `XOREncryptWebFiles`, observe que o malware grava uma chave em `/opt/.fixutil/backup.txt` e aplica XOR cíclico aos arquivos em `/usr/local/apache2/htdocs/`. Copie os arquivos cifrados e a chave para um diretório de trabalho, sem modificar a cópia original. Aplique novamente o XOR, confira se os resultados formam HTML e outros arquivos esperados, e só então substitua os arquivos do site. Se `backup.txt` tiver várias linhas, teste cada chave e escolha a que produz conteúdo válido.

```python
from pathlib import Path

key = Path('key.txt').read_bytes().strip()
encrypted = Path('index.html.enc').read_bytes()
Path('index.html.restored').write_bytes(
    bytes(byte ^ key[i % len(key)] for i, byte in enumerate(encrypted))
)
```

Confira o site no navegador, atualize o painel de recuperação e anote a última flag. Encerre a Lab Machine e remova as cópias temporárias da Kali quando terminar.

Resposta: `THM{088...}`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
