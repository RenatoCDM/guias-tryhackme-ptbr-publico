# Ninja Skills

Sala: [Ninja Skills](https://tryhackme.com/room/ninjaskills) · Categoria: Challenge

## Localizar e examinar arquivos

1. Inicie a Lab Machine e acesse por SSH com as credenciais indicadas na sala. Copie a lista dos 12 nomes para um arquivo, um por linha.
2. Localize cada nome no sistema com `while read -r nome; do find / -name "$nome" 2>/dev/null; done < nomes.txt`. Guarde os caminhos encontrados em `caminhos.txt` e compare os nomes localizados com a lista original.
3. Use `xargs -d '\n' stat -c '%n %G %u %A' < caminhos.txt` para ver grupo, UID e permissões. Ordene alfabeticamente os arquivos pertencentes ao grupo pedido. O UID identifica o proprietário da quinta pergunta; o último caractere `x` da representação de permissões indica execução para todos.
4. Procure um IPv4 nos arquivos localizados com `xargs -d '\n' grep -nE '([0-9]{1,3}\.){3}[0-9]{1,3}' < caminhos.txt`.
5. Calcule `sha1sum` para cada caminho e compare com o hash indicado na pergunta. Para a contagem de linhas, use `xargs -d '\n' wc -l < caminhos.txt`; se nenhum arquivo possuir a quantidade pedida, examine o nome da lista original que não apareceu na busca.
6. Envie as seis respostas na ordem solicitada e encerre a Lab Machine.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Q1 | `D8B...` |
| - | 2 | Q2 | `oi...` |
| - | 3 | Q3 | `c4...` |
| - | 4 | Q4 | `bn...` |
| - | 5 | Q5 | `X1...` |
| - | 6 | Q6 | `8V...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
