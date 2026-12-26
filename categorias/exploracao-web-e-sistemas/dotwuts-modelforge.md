# Dotwut's ModelForge

Guia da sala [Dotwut's ModelForge](https://tryhackme.com/room/dotwutsmodelforge). O caminho passa por desserialização insegura de modelos, execução de hooks no host e abuso de uma regra `sudo` para `rsync`. Use a Kali local conectada à VPN; inicie apenas a Lab Machine.

## 1. Reconhecimento da aplicação

Abra `http://<IP>/` e inspecione o HTML, inclusive o comentário no fim do documento. Ele informa as versões do scanner e da aplicação. `robots.txt` e `openapi.json` mostram as rotas e o formato do upload. A publicação aceita artefatos serializados em Python e declara que os verifica com `picklescan` antes de carregar.

```bash
curl -s http://<IP>/robots.txt
curl -s http://<IP>/openapi.json
curl -s http://<IP>/ | tail -25
```

Compare a versão indicada no HTML com a [falha de confusão de extensão do PickleScan](https://github.com/advisories/GHSA-jgw4-cr84-mqxg): uma carga *pickle* comum nomeada com extensão de modelo PyTorch pode passar pela verificação e ser desserializada. O problema foi corrigido em versões posteriores do scanner.

## 2. Execução no contêiner

Crie uma classe cujo `__reduce__` devolva uma função e seus argumentos. Para provar execução, use primeiro um comando inofensivo como `id`. Salve a serialização com extensão `.bin` e envie pelo painel ou por `POST /api/models/upload` com campo multipart `file`. A resposta `scan: clean` junto de `loaded_type` confirma que o arquivo foi aceito e carregado.

O campo `loaded_type` pode ajudar a observar a saída de um comando sem depender de uma conexão de volta: faça a função de desserialização criar uma instância de classe dinâmica cujo nome seja a saída do comando. A resposta informa o nome da classe. Use esse método para localizar a primeira prova no contêiner, sem publicar seu valor no guia.

```python
class Probe:
    def __reduce__(self):
        expr = "type(__import__('os').popen('id').read().strip(), (object,), {})()"
        return eval, (expr,)
```

Teste a carga somente no alvo da sala. O nome do arquivo enviado precisa usar a extensão que reproduz a falha; um `.pkl` malicioso é detectado pelo scanner.

## 3. Saída do contêiner

Leia as notas no diretório do registro. Elas explicam que um serviço de validação no host executa scripts colocados no diretório de hooks compartilhado. Crie ali um script executável que grave `id`, `hostname` e uma busca controlada por provas em um arquivo no mesmo diretório. Leia a saída de volta pelo acesso ao contêiner. A mudança de usuário e os caminhos encontrados distinguem o host do contêiner.

```sh
#!/bin/sh
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
id > "$here/host_check.txt"
```

Uma segunda execução do hook pode ler a prova acessível ao usuário de serviço no host. Valide a resposta antes de avançar.

## 4. Escalada para root

No hook, execute `sudo -n -l`. A regra disponível permite copiar, como root, uma árvore `etc/` do registro compartilhado para `/etc/` com `rsync -rlptD`. Prepare nessa árvore um arquivo em `sudoers.d` com permissão `0440` que conceda ao usuário de serviço o comando necessário. Execute o `rsync` usando **exatamente** a sintaxe autorizada na regra, confira `sudo -n -l` novamente e leia a prova final com `sudo -n`.

O problema é a combinação de um diretório gravável pelo usuário menos privilegiado com uma cópia privilegiada para `/etc/`. Finalize a sala após validar as três provas e encerre a Lab Machine.

[Voltar ao índice](README.md)

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Pergunta não registrada na ficha | Pendente |
| 2 | 1 | What is flag 1? | Pendente |
| 3 | 1 | What is flag 2? | Pendente |
| 4 | 1 | What is flag 3? | Pendente |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
