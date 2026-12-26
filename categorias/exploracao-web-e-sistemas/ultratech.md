# UltraTech

- Sala: [TryHackMe — UltraTech](https://tryhackme.com/room/ultratech1)
- Categoria: exploração web e sistemas
- Técnicas: enumeração, injeção de comandos em API, SQLite, hash e grupo Docker.

Inicie somente a Lab Machine e use a Kali local conectada à VPN. Varra todas as portas TCP com `nmap -sC -sV -p- <IP>`; investigue também os serviços em portas não padrão. Identifique o software da API REST pelo banner e pelo JavaScript servido ao navegador, registrando a resposta antes de contar as rotas realmente chamadas pela interface.

Teste os parâmetros da rota de diagnóstico da API com entradas simples e observe a saída. A construção insegura de um comando do sistema permite injeção por substituição de comando. Use-a para listar arquivos e ler o banco SQLite deixado no servidor. O banco contém hashes de usuários; identifique o formato e recupere a senha com uma wordlist. Entre por SSH na conta correspondente.

No shell, `id` revela associação ao grupo `docker`. Liste as imagens locais com `docker images` e monte `/` do host dentro de um contêiner temporário, preferencialmente só para leitura:

```sh
docker run --rm -v /:/mnt:ro <IMAGEM_LOCAL> cat /mnt/root/.ssh/id_rsa
```

A pergunta final pede apenas o prefixo da chave, não a chave completa. Não copie a chave para o guia ou para outros sistemas. Encerre a Lab Machine após confirmar 100%.

Nesta rodada, as respostas foram aceitas na sala; a cadeia técnica foi conferida com o [relato de UltraTech](https://benheater.com/tryhackme-ultratech/), sem reexecutar cada etapa de exploração.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Software na porta 8081 | `Nod...` |
| - | 2 | Outra porta não padrão | `313...` |
| - | 3 | Software nessa porta | `Apa...` |
| - | 4 | Distribuição GNU/Linux | `Ubu...` |
| - | 5 | Número de rotas da API usadas pela aplicação web | `...` |
| - | 6 | Arquivo do banco de dados | `ute...` |
| - | 7 | Hash da senha do primeiro usuário | `f35...` |
| - | 8 | Senha desse hash | `n10...` |
| - | 9 | Nove primeiros caracteres da chave SSH privada de root | `MII...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
