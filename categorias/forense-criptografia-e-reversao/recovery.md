# Recovery

Sala: [Recovery](https://tryhackme.com/room/recovery) · Categoria: Challenge

## Objetivo

Recuperar o servidor comprometido, remover persistência e restaurar os arquivos do site. Use a Kali local conectada à VPN do TryHackMe.

## Roteiro de investigação

1. Entre por SSH com as credenciais fornecidas na tarefa. Se o shell interativo imprimir mensagens sem parar ou encerrar a sessão, execute comandos remotos diretamente: `ssh alex@IP 'id; tail -n 10 ~/.bashrc'`.
2. Examine `~/.bashrc` e compare com `/etc/skel/.bashrc`. Faça cópia do arquivo alterado e restaure o modelo original. Confirme que o login interativo voltou a funcionar.
3. Investigue a expulsão periódica: `ls -la /etc/cron.d /opt` e `cat /etc/cron.d/evil`. O cron executa `/opt/brilliant_script.sh` como root; o script mata processos `bash`. Documente os artefatos antes de removê-los.
4. A permissão de escrita no script executado pelo cron permite obter um processo com privilégios de root no laboratório. Use esse acesso para parar a tarefa maliciosa e remover o script. Verifique que a sessão continua estável por mais de um ciclo do cron.
5. Analise `fixutil`, `/bin/admin` e a biblioteca `liblogging.so` com `file`, `strings`, `readelf` e, se necessário, Ghidra. O fluxo malicioso altera a biblioteca, cria persistência por chave SSH e conta local, e aplica XOR aos arquivos web.
6. Verifique a conta de UID 0 não autorizada no `/etc/passwd`, o `authorized_keys` de root e a cópia original `oldliblogging.so`. Remova o acesso indevido e restaure a biblioteca legítima, preservando cópias para comparação.
7. Localize `/opt/.fixutil/backup.txt`. A chave salva ali é repetida byte a byte no XOR dos arquivos em `/usr/local/apache2/htdocs/`. Faça backup dos arquivos cifrados e aplique o mesmo XOR a cada byte para recuperar o conteúdo. Inspecione os arquivos resultantes antes de substituir os originais.
8. Confirme o site pelo navegador e cheque os indicadores de cada etapa na sala.

Exemplo de reversão do XOR em uma cópia local:

```python
from pathlib import Path

key = Path('key.txt').read_bytes().strip()
encrypted = Path('index.html.enc').read_bytes()
Path('index.html.restored').write_bytes(
    bytes(byte ^ key[i % len(key)] for i, byte in enumerate(encrypted))
)
```

## Validação desta execução

As seis respostas foram aceitas e a sala marcou 100%. A restauração do servidor não foi reexecutada nesta sessão; o roteiro técnico foi conferido com a [análise de BITFRAGMENT](https://bitfragment.com/posts/tryhackme-recovery-room/). Por isso, confirme cada caminho e permissão no seu laboratório antes de alterar arquivos. As flags não estão reproduzidas aqui.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Flag 0 | Pendente |
| 1 | 2 | Flag 1 | Pendente |
| 1 | 3 | Flag 2 | Pendente |
| 1 | 4 | Flag 3 | Pendente |
| 1 | 5 | Flag 4 | Pendente |
| 1 | 6 | Flag 5 | Pendente |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
