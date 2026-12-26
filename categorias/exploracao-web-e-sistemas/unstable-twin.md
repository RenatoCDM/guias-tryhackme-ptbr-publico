# Unstable Twin

Sala: [Unstable Twin](https://tryhackme.com/room/unstabletwin) · Categoria: Challenge

## Reconhecimento e API

1. Inicie a Lab Machine e use a Kali na VPN. Enumere as portas com `nmap -sC -sV -p- IP` e visite a aplicação web.
2. Consulte `/info` e compare os cabeçalhos e respostas das requisições repetidas. A aplicação alterna entre as instâncias de Vincent e Mary Ann, com versões diferentes.
3. Enumere os caminhos da API. A rota `/api/login` aceita credenciais em JSON. Teste o parâmetro de usuário para injeção SQL e descubra o número de colunas antes de usar `UNION SELECT`.

## Credenciais e arquivos

4. Consulte a estrutura SQLite e extraia as linhas das tabelas de usuários e notas. Relacione a nota de Mary Ann ao hash de senha e recupere a credencial com uma ferramenta de quebra de hashes adequada ao formato encontrado.
5. Entre por SSH como Mary Ann, leia as notas do diretório pessoal e a primeira flag. As notas apontam para imagens servidas pela aplicação em `/get_image?name=...`.
6. Baixe as imagens e procure dados escondidos com `steghide info` e `steghide extract`. Use as pistas nas notas para selecionar a senha e ordenar os fragmentos pelas cores do arco-íris.
7. Una os fragmentos na ordem indicada e decodifique a string em Base62. O resultado contém a flag final. Encerre a Lab Machine ao concluir.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Q1 - versão | `1.3...` |
| - | 2 | Q2 | `N...` |
| - | 3 | Q3 | `...` |
| - | 4 | Q4 | `Ora...` |
| - | 5 | Q5 | `exp...` |
| - | 6 | Q6 - flag 1 | `THM{Mar...}` |
| - | 7 | Q7 - flag 2 | `THM{The...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
