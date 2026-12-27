# Searchlight - IMINT

[Sala na TryHackMe](https://tryhackme.com/room/searchlightosint) · Challenge · Investigação por imagens

## Preparação

As provas são imagens e um vídeo nas tarefas da sala; nenhuma Lab Machine é necessária. Amplie cada imagem e separe texto legível, placas, arquitetura e posição da câmera. Pesquise frases distintivas entre aspas, use busca reversa em recortes quando preciso e confirme candidatos com mapas, fotos de rua e fonte oficial. Monte todas as respostas no formato `sl{...}` exigido pela sala.

## Tarefa 1

### Tarefa 1, pergunta 1 - Formato da flag

Leia a instrução de formato na primeira tarefa. Use o prefixo e as chaves exigidos pela sala; a palavra de confirmação indicada no próprio enunciado ocupa o interior.

Resposta: `sl{...`

## Tarefa 2

### Tarefa 2, pergunta 1 - Rua da imagem

Amplie a primeira imagem e leia placas, fachadas e sinalização. Pesquise a frase visível entre aspas, confirme a via em mapa e fotografia de rua, então coloque o nome da rua no formato de flag.

Resposta: `sl{...`

## Tarefa 3

### Tarefa 3, pergunta 1 - Cidade da estação

Na foto da escadaria, transcreva o fragmento do letreiro da estação. Compare a sinalização com a rede de transporte correspondente e confirme a cidade no site da operadora ou mapa.

Resposta: `sl{...`

### Tarefa 3, pergunta 2 - Nome da estação

Use o fragmento do letreiro, a arquitetura da entrada e a cidade já identificada para encontrar a estação específica. Confira uma fotografia da mesma entrada antes de copiar o nome.

Resposta: `sl{...`

### Tarefa 3, pergunta 3 - Ano de abertura da estação

Com o nome completo da estação, consulte a cronologia da operadora ou uma referência histórica que distinga a abertura original de reformas posteriores. Extraia somente o ano.

Resposta: `sl{...`

### Tarefa 3, pergunta 4 - Número de plataformas da estação

Abra o mapa ou ficha da estação no site da operadora. Conte as plataformas em operação, distinguindo linhas atendidas de plataformas físicas.

Resposta: `sl{...`

## Tarefa 4

### Tarefa 4, pergunta 1 - Edifício do terminal

Amplie o painel de conexão e a sigla ou marca na fachada. Pesquise ambos em conjunto; confronte o resultado com fotos do terminal e copie o nome oficial do edifício.

Resposta: `sl{...`

### Tarefa 4, pergunta 2 - País do terminal

Use a página oficial do terminal identificado na pergunta anterior para localizar o endereço postal. Extraia o país, sem inferir só pela cidade conhecida.

Resposta: `sl{...`

### Tarefa 4, pergunta 3 - Cidade do terminal

Consulte o endereço municipal do terminal em fonte oficial ou mapa. O município pode diferir da metrópole associada ao aeroporto.

Resposta: `sl{...`

## Tarefa 5

### Tarefa 5, pergunta 1 - Cidade do café

Una as pistas de país, tipo de café e avaliação de almoço. Depois de localizar a loja, confirme a cidade no endereço publicado pelo próprio estabelecimento.

Resposta: `sl{...`

### Tarefa 5, pergunta 2 - Rua do café

No endereço oficial do mesmo café, separe o nome da via do número e da cidade. Confirme a fachada em mapa antes de montar a flag.

Resposta: `sl{...`

### Tarefa 5, pergunta 3 - Telefone do café

Localize a página de contato do café identificado. Copie o número com código internacional e compare com outra presença oficial para evitar um número antigo.

Resposta: `sl{...`

### Tarefa 5, pergunta 4 - Email do café

Na página de contato ou perfil comercial do café, leia o endereço eletrônico. Confira grafia e domínio, inclusive caracteres especiais exigidos pelo formato da sala.

Resposta: `sl{...`

### Tarefa 5, pergunta 5 - Sobrenome do proprietário

Procure a seção sobre os proprietários no site ou perfil do café. Leia o nome completo e extraia apenas o sobrenome, conferindo a grafia em uma segunda fonte consistente.

Resposta: `sl{...`

## Tarefa 6

### Tarefa 6, pergunta 1 - Restaurante da foto

Compare decoração interna, paredes e disposição das mesas com fotografias de restaurantes candidatos. Use busca reversa de um recorte e valide o estabelecimento em mapa.

Resposta: `sl{...`

### Tarefa 6, pergunta 2 - Editor da Bon Appétit

Pesquise a matéria da Bon Appétit sobre a experiência de 24 horas no restaurante já identificado. Abra a página original e leia a autoria ou apresentação do editor citado.

Resposta: `sl{...`

## Tarefa 7

### Tarefa 7, pergunta 1 - Nome da primeira estátua

Recorte a obra para reduzir o fundo e identifique os objetos que a compõem. Faça busca reversa e encontre uma foto com legenda que nomeie a escultura.

Resposta: `sl{...`

### Tarefa 7, pergunta 2 - Fotógrafa da primeira estátua

Na imagem publicada da escultura, examine assinatura, crédito ou metadados da página que contém a fotografia. Confirme a autoria da foto, não o nome do escultor.

Resposta: `sl{...`

## Tarefa 8

### Tarefa 8, pergunta 1 - Personagem da segunda estátua

Amplie os atributos visuais da figura e pesquise fotografias do monumento no local identificado. Compare pedestal e objetos na mão para determinar a personagem representada.

Resposta: `sl{...`

### Tarefa 8, pergunta 2 - Local da segunda estátua

Geolocalize a escultura por mapa e vista de rua, usando edifícios vizinhos e orientação da câmera. Copie o município e região no formato pedido.

Resposta: `sl{...`

### Tarefa 8, pergunta 3 - Edifício em frente à estátua

Na mesma vista de rua, gire a câmera para a fachada oposta ao monumento. Leia a placa e confirme o nome completo do edifício no mapa.

Resposta: `sl{...`

## Tarefa 9

### Tarefa 9, pergunta 1 - Hotel do vídeo

Crie quadros com `mkdir -p quadros && ffmpeg -i task9.mp4 -vf fps=1 quadros/%04d.jpg`. Compare marcos e fachadas de vários quadros com mapa e fotos de rua; um quadro isolado pode mostrar prédio vizinho. Copie o nome do hotel que acompanha a sequência.

Resposta: `sl{...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os procedimentos estão no próprio texto.