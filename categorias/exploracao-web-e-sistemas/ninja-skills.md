# Ninja Skills

Sala: [Ninja Skills](https://tryhackme.com/room/ninjaskills) · Categoria: Challenge

## Localizar e examinar arquivos

Inicie a Lab Machine e acesse por SSH com as credenciais indicadas na sala. Copie os 12 nomes fornecidos para `nomes.txt`, um por linha. Localize cada nome e guarde os caminhos em `caminhos.txt`:

```bash
while IFS= read -r nome; do find / -type f -name "$nome" 2>/dev/null; done < nomes.txt > caminhos.txt
```

Compare os nomes localizados com a lista original; a ausência de um deles é importante para a pergunta sobre linhas.

### Pergunta 1 - arquivos do grupo `best-group`

Execute `xargs -d '\n' stat -c '%n %G %u %A' < caminhos.txt`, filtre as linhas cujo grupo é `best-group` e ordene alfabeticamente os nomes base. Envie todos os nomes solicitados separados por espaços.

Resposta: `D8B...`

### Pergunta 2 - arquivo que contém um IP

Procure um IPv4 apenas nos arquivos localizados com `xargs -d '\n' grep -nE '([0-9]{1,3}\.){3}[0-9]{1,3}' < caminhos.txt`. Copie o nome base do arquivo indicado pela linha encontrada.

Resposta: `o...`

### Pergunta 3 - arquivo com o SHA-1 indicado

Calcule `sha1sum` para cada caminho de `caminhos.txt` e compare com o hash fornecido na pergunta da sala. Copie o nome base da linha cujo digest é idêntico, sem usar o hash como resposta.

Resposta: `c...`

### Pergunta 4 - arquivo com 230 linhas

Execute `xargs -d '\n' wc -l < caminhos.txt` e procure 230 linhas. Se nenhum dos arquivos encontrados tiver essa contagem, compare `nomes.txt` com os nomes base de `caminhos.txt`: o nome ausente da lista original é a resposta desta instância.

Resposta: `b...`

### Pergunta 5 - proprietário com UID 502

Leia o UID numérico com `stat -c '%n %u'` para cada caminho. Selecione o arquivo cujo dono tem UID `502` e registre apenas seu nome base.

Resposta: `X...`

### Pergunta 6 - executável por todos

Use `stat -c '%n %A'` nos caminhos encontrados e procure `x` na posição de execução de proprietário, grupo e outros. Confirme com `test -x <CAMINHO>` usando uma conta comum, copie o nome base, envie as seis respostas e encerre a Lab Machine.

Resposta: `8...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
