# Unstable Twin

Sala: [Unstable Twin](https://tryhackme.com/room/unstabletwin) · Categoria: Challenge

## Pergunta 1 - Q1, versão

Inicie a Lab Machine, enumere as portas com `nmap -sC -sV -p- IP` e consulte `/info` na aplicação web. Leia o valor de versão apresentado pela instância que respondeu.

Resposta: `1.3...`

## Pergunta 2 - Q2, comportamento das instâncias

Repita a consulta a `/info` várias vezes e compare cabeçalhos, versão e identidade retornada. A aplicação alterna entre Vincent e Mary Ann; use essa evidência para responder à pergunta da sala sobre o comportamento do serviço.

Resposta: `N...`

## Pergunta 3 - Q3, número de colunas

Enumere os caminhos da API e envie JSON a `/api/login`. Teste a injeção SQL no usuário com `ORDER BY` crescente até encontrar a primeira coluna inválida; o número anterior é a quantidade de colunas exigida pelo `UNION SELECT`.

Resposta: `...`

## Pergunta 4 - Q4, pista da nota

Com a quantidade de colunas confirmada, consulte o esquema SQLite e extraia as linhas das tabelas de usuários e notas. Leia a pista associada a Mary Ann e confira o valor pedido pela quarta pergunta no próprio registro.

Resposta: `Ora...`

## Pergunta 5 - Q5, credencial

Relacione a nota de Mary Ann ao hash de senha extraído do banco. Identifique o formato do hash e recupere a senha com uma ferramenta de quebra e uma lista de palavras apropriada ao laboratório. O texto recuperado responde à quinta pergunta e permite o SSH.

Resposta: `exp...`

## Pergunta 6 - Q6, primeira flag

Entre por SSH como Mary Ann com a senha recuperada, leia as notas no diretório pessoal e o arquivo da primeira flag. As notas também indicam as imagens da próxima etapa em `/get_image?name=...`.

Resposta: `THM{Mar...}`

## Pergunta 7 - Q7, segunda flag

Baixe as imagens indicadas nas notas e examine cada uma com `steghide info` e `steghide extract`. Use as pistas para a senha da esteganografia, ordene os fragmentos pelas cores do arco-íris e decodifique a string resultante em Base62. Envie a flag final e encerre a Lab Machine.

Resposta: `THM{The...}`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
