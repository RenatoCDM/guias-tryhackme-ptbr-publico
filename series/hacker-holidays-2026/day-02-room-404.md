# Dia 2 - Room 404

Guia da sala [Room 404](https://tryhackme.com/room/hh-room404-804573bf). O portal do resort expõe o diretório `.git` na raiz do servidor Web. O histórico e os arquivos do repositório de implantação revelam a prova.

## 1. Verificar o portal

Entre na sala, inicie a Lab Machine e use sua Kali conectada à VPN. Copie o IP da instância e confirme a aplicação na porta 8080:

```bash
export TARGET=10.x.x.x
ip route get "$TARGET"
curl -I "http://$TARGET:8080/"
curl "http://$TARGET:8080/.git/HEAD"
```

Se a última resposta for uma referência como `ref: refs/heads/main`, o servidor está expondo metadados Git. Confira também `/.git/refs/heads/main` para identificar o commit. Essa exposição pode entregar arquivos que não deveriam estar no site publicado.

## 2. Recuperar e revisar o repositório

Em um diretório de trabalho isolado, use `git-dumper` para baixar os objetos e reconstruir os arquivos. Se necessário, instale a ferramenta em um ambiente virtual Python:

```bash
mkdir -p ~/hacker-holidays/room-404
cd ~/hacker-holidays/room-404
python3 -m venv .venv
. .venv/bin/activate
python -m pip install git-dumper
git-dumper "http://$TARGET:8080/.git/" repo
find repo -maxdepth 2 -type f
```

No teste, o repositório continha `index.html`, `app.js` e `README.md`. Leia o README e examine o código. A anotação de *staging* no README inclui a prova, apesar do aviso para removê-la antes da implantação:

```bash
cat repo/README.md
grep -RIn 'THM{' repo --exclude-dir=.git
```

Envie a flag encontrada na pergunta única e confirme 100% de progresso. Encerre a Lab Machine.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What is the flag? | `THM{byt...}` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice Hacker Holidays 2026](README.md)
