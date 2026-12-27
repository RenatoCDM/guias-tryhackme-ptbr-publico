# OhSINT

Sala: [OhSINT](https://tryhackme.com/room/ohsint) · Categoria: Challenge

## Preparação

Baixe a imagem da tarefa e execute `exiftool ARQUIVO` na Kali. O campo **Copyright** contém um apelido que liga as fontes públicas; anote também os dados GPS, mas não suponha que sejam a residência da pessoa. Compare nomes, imagens e links entre perfis antes de atribuí-los ao mesmo usuário. Parte do conteúdo mudou após a atualização da sala em fevereiro de 2024; confirme os dados nas páginas atuais.

## Resolução

### Pergunta 1 - What is this user's avatar of?

Pesquise o apelido do metadado `Copyright` no X/Twitter e identifique o perfil que mantém os mesmos vínculos da imagem. Amplie a foto de perfil e descreva o objeto ou animal exibido; a pergunta pede o avatar, não o nome do usuário.

Resposta: `c...`

### Pergunta 2 - What city is this person in?

Abra o perfil GitHub associado ao mesmo apelido. Leia o campo de localização na página do perfil e use a cidade declarada ali, conferindo que os links apontam para a mesma identidade da pergunta 1.

Resposta: `Lon...`

### Pergunta 3 - What is the SSID of the WAP he connected to?

Localize no X/Twitter a postagem com o BSSID da rede. Consulte esse identificador no WiGLE e leia o **SSID** mostrado para o ponto de acesso. O BSSID é o endereço do equipamento; a resposta é o nome da rede.

Resposta: `Uni...`

### Pergunta 4 - What is his personal email address?

No GitHub do usuário, inspecione a página do perfil, o README e os dados públicos de contato. Copie o endereço de e-mail pessoal exatamente como publicado, inclusive maiúsculas e domínio.

Resposta: `OWo...`

### Pergunta 5 - What site did you find his email address on?

Registre o nome da plataforma em que encontrou o e-mail da pergunta anterior. A sala pede o site, não o link completo nem o perfil específico.

Resposta: `Git...`

### Pergunta 6 - Where has he gone on holiday?

Siga o link do blog WordPress associado ao apelido. Leia a postagem sobre as férias e anote o destino citado no texto, sem inferir a localização a partir do GPS da foto original.

Resposta: `New...`

### Pergunta 7 - What is the person's password?

Na página do blog, abra **View Source** ou as ferramentas de desenvolvedor e procure texto oculto por CSS ou comentário no HTML. Copie a senha exibida no código-fonte sem tentar usá-la para entrar em outros serviços.

Resposta: `pen...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
