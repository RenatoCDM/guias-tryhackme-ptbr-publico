# OhSINT

Sala: [OhSINT](https://tryhackme.com/room/ohsint) · Categoria: Challenge

## Investigação a partir da imagem

1. Baixe o arquivo da tarefa e rode `exiftool ARQUIVO` na Kali. O campo **Copyright** traz um apelido; anote também as coordenadas GPS, mas não presuma que elas correspondem à residência da pessoa.
2. Pesquise o apelido entre fontes públicas e compare os perfis antes de atribuí-los à mesma pessoa. A foto de perfil em X/Twitter responde à primeira pergunta. O perfil do GitHub indica a cidade e publica o e-mail pessoal.
3. A postagem da conta no X/Twitter inclui o BSSID de uma rede sem fio. Consulte esse identificador no WiGLE para obter o SSID. Diferencie BSSID (identificador do ponto de acesso) de SSID (nome da rede).
4. O blog WordPress ligado ao mesmo apelido menciona a viagem de férias. Inspecione o código-fonte da página, inclusive texto oculto por CSS, para localizar a senha da última pergunta. Não tente usá-la para entrar em outros serviços.
5. Compare cada evidência à pergunta correspondente antes do envio. A atualização da sala em fevereiro de 2024 alterou parte do desafio, então guias antigos podem ter respostas desatualizadas.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | What is this user's avatar of? | `c...` |
| - | 2 | What city is this person in? | `Lon...` |
| - | 3 | What is the SSID of the WAP he connected to? | `Uni...` |
| - | 4 | What is his personal email address? | `OWo...` |
| - | 5 | What site did you find his email address on? | `Git...` |
| - | 6 | Where has he gone on holiday? | `New...` |
| - | 7 | What is the person's password? | `pen...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
