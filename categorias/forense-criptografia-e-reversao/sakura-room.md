# Sakura Room

[Sala na TryHackMe](https://tryhackme.com/room/sakura) · Challenge · OSINT, Git, PGP, blockchain e geolocalização

Esta investigação usa uma identidade fictícia criada para a sala. Trabalhe apenas com fontes públicas e técnicas passivas, como a própria sala exige. Não é necessário iniciar máquinas.

## Da imagem ao pseudônimo

Abra o SVG vinculado na Task 2 como texto: ele é XML. Procure atributos do Inkscape como `export-filename`. Um caminho absoluto de exportação aponta para um diretório `/home/<usuario>/...`; diferencie esse caminho daquele de um adesivo embutido no arquivo. O nome do diretório do usuário é a primeira pista.

## Reutilização de identidade

Pesquise o pseudônimo exato em plataformas públicas. No GitHub, examine o perfil, repositórios próprios e o arquivo de chave pública no repositório PGP. Use `gpg --show-keys <ARQUIVO>` para mostrar o UID da chave sem importá-la; o UID fornece o e-mail. Cruze o primeiro nome do perfil com o nome de exibição do perfil social para obter o nome completo. Confirme que as contas se referem à mesma personagem antes de usar os dados.

## Histórico Git e carteira

No repositório de mineração, abra **History** e compare as versões do script. A versão anterior revela o endereço da carteira substituído em um commit posterior. Identifique a moeda pelo formato do endereço e consulte um explorador de blockchain para verificar:

1. O endereço completo, preservando todos os caracteres.
2. A transferência recebida na data UTC pedida pela sala e o nome do pool de mineração.
3. As transferências de tokens para identificar a outra moeda negociada.

Use a data UTC da pergunta, pois o explorador pode exibir outro fuso horário por padrão.

## Conta social e rede Wi-Fi

A captura da mensagem na Task 5 mostra um identificador social antigo. Procure a conta correspondente e confira o identificador atual e suas publicações. A pista sobre a rede doméstica está em uma captura arquivada do paste associado ao caso; use o SSID em uma base de redes como WiGLE e leia o **BSSID**, no formato `xx:xx:xx:xx:xx:xx`.

O serviço onion citado em análises antigas da sala pode estar indisponível, e o WiGLE pode exigir conta ou verificação humana. Quando isso ocorrer, consulte a captura preservada no [repositório público do OSINT Dojo](https://github.com/OsintDojo/public) e registre que o BSSID veio de uma fonte secundária se não puder reproduzir a busca.

## Reconstruir o trajeto

Compare as imagens de viagem com mapas e imagens de satélite. Na primeira, use monumentos, rios, trilhos e a trajetória do avião para localizar o aeroporto; a resposta pede o **código IATA**. Na segunda, identifique a sala de espera e o aeroporto da escala final. Na imagem de mapa vista do avião, use o contorno de ilhas e da costa para posicionar a região antes de nomear o lago. Finalmente, combine as publicações com as pistas de Wi-Fi e da rota para inferir a cidade de origem.

Envie as 14 respostas individualmente e confirme 100% na sala.

## Referência complementar

- [Investigação de Sakura por Animesh Roy](https://classroom.anir0y.in/post/thm-room-sakura/) — discute a disponibilidade atual das fontes e os pontos que dependem de registros preservados.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Apelido do atacante | `Sak...` |
| - | 2 | E-mail completo | `Sak...` |
| - | 3 | Nome real | `Aik...` |
| - | 4 | Criptomoeda da carteira | `Eth...` |
| - | 5 | Endereço da carteira | `0xa...` |
| - | 6 | Pool de mineração em 23/01/2021 | `Eth...` |
| - | 7 | Outra criptomoeda negociada | `Tet...` |
| - | 8 | Identificador atual no Twitter | `Sak...` |
| - | 9 | BSSID da rede doméstica | `84:...` |
| - | 10 | Aeroporto próximo à foto antes do voo | `D...` |
| - | 11 | Aeroporto da última conexão | `H...` |
| - | 12 | Lago visto no mapa | `Lak...` |
| - | 13 | Cidade considerada lar | `Hir...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
