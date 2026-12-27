# Sakura Room

[Sala na TryHackMe](https://tryhackme.com/room/sakura) · Challenge · OSINT, Git, PGP, blockchain e geolocalização

## Preparação

A investigação usa uma identidade fictícia criada para a sala. Trabalhe apenas com fontes públicas e técnicas passivas; não contate proprietários de contas nem tente redefinir senhas. Não é necessário iniciar máquinas. Salve a origem de cada pista para confirmar que os perfis encontrados pertencem à mesma personagem.

## Resolução

### Tarefa 1, pergunta 1 - Are you ready to begin?

Leia as instruções da introdução. O texto da própria tarefa informa a frase de prontidão a digitar para iniciar a investigação; copie-a com apóstrofo e exclamação.

Resposta: `Let...`

### Tarefa 2, pergunta 1 - What username does the attacker go by?

Abra o SVG fornecido na tarefa como texto XML e procure atributos do Inkscape, especialmente `export-filename`. Um caminho absoluto de exportação contém `/home/<usuario>/...`; extraia o nome desse diretório, distinguindo-o de caminhos de imagens embutidas no SVG.

Resposta: `Sak...`

### Tarefa 3, pergunta 1 - What is the full email address used by the attacker?

Pesquise o pseudônimo da tarefa 2 em plataformas públicas e encontre o repositório GitHub ligado à mesma identidade. No repositório que publica a chave PGP, baixe somente a chave pública e execute `gpg --show-keys <ARQUIVO>`. O UID da chave contém o e-mail completo; copie-o sem os delimitadores do UID.

Resposta: `Sak...`

### Tarefa 3, pergunta 2 - What is the attacker's full real name?

Compare o primeiro nome mostrado no GitHub com o nome de exibição do perfil social vinculado ao mesmo pseudônimo. Verifique fotos, links e publicações para descartar homônimos e combine nome e sobrenome da personagem.

Resposta: `Aik...`

### Tarefa 4, pergunta 1 - What cryptocurrency does the attacker own a cryptocurrency wallet for?

No GitHub, abra o histórico de commits do repositório de mineração. Uma versão anterior do script mostra uma carteira substituída depois; reconheça a criptomoeda pelo formato do endereço e confirme-o em um explorador de blockchain.

Resposta: `Eth...`

### Tarefa 4, pergunta 2 - What is the attacker's cryptocurrency wallet address?

No diff do commit que alterou o script de mineração, copie o endereço **anterior** da carteira, não o valor atual do arquivo. Confirme sua sintaxe no explorador da moeda e preserve todas as letras maiúsculas/minúsculas.

Resposta: `0xa...`

### Tarefa 4, pergunta 3 - What mining pool did the attacker receive payments from on January 23, 2021 UTC?

Consulte o endereço da pergunta anterior em um explorador de blockchain e filtre as transferências **recebidas** em 23/01/2021 UTC. Abra a transação correspondente, identifique o remetente rotulado como pool e copie o nome do pool; confirme que o explorador mostra UTC, não seu fuso local.

Resposta: `Eth...`

### Tarefa 4, pergunta 4 - What other cryptocurrency did the attacker exchange with using their cryptocurrency wallet?

No histórico de tokens e transferências do mesmo endereço, procure trocas além da moeda principal da carteira. Abra a transação relevante e leia o nome do token negociado, sem usar apenas seu ticker se a pergunta pedir o nome.

Resposta: `Tet...`

### Tarefa 5, pergunta 1 - What is the attacker's current Twitter handle?

Abra a captura da mensagem enviada ao OSINT Dojo na tarefa 5. Pesquise o identificador antigo exibido nela, siga a conta pública correspondente e confira seu identificador **atual** no perfil e nas publicações. Envie o handle pedido pela sala, não o nome de exibição.

Resposta: `Sak...`

### Tarefa 5, pergunta 2 - What is the BSSID for the attacker's Home WiFi?

Siga a pista sobre Wi-Fi nas publicações e no paste associado ao caso. Consulte o SSID em uma base de redes como WiGLE e copie o **BSSID** do ponto de acesso, no formato de seis pares hexadecimais separados por dois-pontos. Se o serviço antigo estiver indisponível ou exigir verificação humana, confira o artefato preservado no [repositório público do OSINT Dojo](https://github.com/OsintDojo/public) e contraste-o com as demais pistas.

Resposta: `84:...`

### Tarefa 6, pergunta 1 - What airport is closest to the location the attacker shared a photo from prior to getting on their flight?

Na foto anterior ao embarque, identifique monumentos, rio, vias ou trilhos e posicione o ponto em um mapa. Compare aeroportos próximos à localização demonstrada pela imagem e envie o **código IATA** do aeroporto mais próximo, não o nome por extenso.

Resposta: `D...`

### Tarefa 6, pergunta 2 - What airport did the attacker have their last layover in?

Siga as fotos e publicações da viagem em ordem temporal. Na última imagem de conexão, compare sinalização, arquitetura do terminal e rotas de voos com imagens públicas de aeroportos. Envie o código IATA da escala final.

Resposta: `H...`

### Tarefa 6, pergunta 3 - What lake can be seen in the map shared by the attacker as they were on their final flight home?

Na imagem do mapa de bordo, use contornos da costa, ilhas e o trajeto do avião para localizar a região. Compare a forma do lago visível com mapas e imagens de satélite e copie seu nome completo.

Resposta: `Lak...`

### Tarefa 6, pergunta 4 - What city does the attacker likely consider "home"?

Combine a rota final, o lago da pergunta 3, as postagens sobre a volta e a pista da rede doméstica. Compare as cidades plausíveis da região com essas evidências antes de escolher a que a personagem chama de lar.

Resposta: `Hir...`

Confirme as respostas na sala. Se uma fonte externa não estiver disponível, registre a limitação e use o artefato preservado sem supor dados ausentes.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os procedimentos estão no próprio texto.

## Referência complementar

- [Investigação de Sakura e disponibilidade das fontes](https://classroom.anir0y.in/post/thm-room-sakura/).
