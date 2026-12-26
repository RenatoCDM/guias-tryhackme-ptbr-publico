# Searchlight – IMINT

Guia da sala [Searchlight – IMINT](https://tryhackme.com/room/searchlightosint). Não há máquina para iniciar: as provas são imagens e um vídeo fornecidos nas tarefas. Registre para cada resposta o detalhe visual, a fonte independente que o confirma e o formato `sl{...}` exigido pela sala. O objetivo é reproduzir a investigação sem consultar uma lista de flags.

## Método para cada imagem

Amplie a imagem e separe os indícios em primeiro plano, fundo, letreiros, placas, arquitetura e posição da câmera. Transcreva só o texto legível; uma palavra parcial ainda pode orientar uma busca. Pesquise primeiro a frase distintiva entre aspas e acrescente o tipo de lugar. Se isso não bastar, use busca reversa da imagem ou de um recorte que preserve o objeto identificável. Compare o resultado com mapas, fotos de rua e o site oficial do local. Não aceite uma identificação apenas por semelhança visual.

## Sequência das tarefas

1. **Rua e estação:** a primeira foto contém sinalização direta. Na escadaria do metrô, observe o nome parcial visível e combine-o com o vocabulário local de transporte. Confirme cidade, estação, ano de abertura e quantidade de plataformas em fonte da operadora de transporte ou referência histórica.
2. **Terminal:** procure o texto do painel de conexão e a sigla ou marca exibida no edifício. O site do aeroporto e o mapa resolvem o nome oficial, país e município; confira o município, que pode diferir da cidade mais conhecida da região.
3. **Café:** combine as pistas de país, tipo de estabelecimento e avaliação de almoço. Depois de identificar o candidato, confirme endereço, telefone, e-mail e sobrenome dos proprietários na mesma presença oficial ou em registros consistentes. Anote a grafia e o prefixo internacional do telefone.
4. **Restaurante e editor:** busque a decoração interna por imagem e confronte-a com fotos publicadas do restaurante. A pergunta seguinte exige uma matéria de *Bon Appétit* sobre uma experiência de 24 horas no local; consulte a autoria ou a apresentação do editor.
5. **Esculturas:** recorte a obra para reduzir o fundo, identifique os objetos que a compõem e busque fotos com legenda. Para a outra escultura, confirme personagem, endereço e edifício oposto com mapa e vista de rua. A assinatura ou crédito da fotografia ajuda a encontrar o fotógrafo da primeira obra.
6. **Vídeo:** extraia quadros em intervalos regulares e procure letreiros, fachadas e marcos visíveis. Use a sequência das cenas para validar o hotel, pois um quadro isolado pode mostrar um prédio vizinho.

```bash
ffmpeg -i task9.mp4 -vf fps=1 quadros/%04d.jpg
ffmpeg -i task9.mp4 -vn audio.mp3
```

Crie `quadros/` antes do primeiro comando. A trilha de áudio é opcional. Compare o nome encontrado no mapa com a fachada e a localização retratada. Envie as respostas somente após essa verificação e confira 100% na sala. O guia omite nomes, contatos e flags completos.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | 1 - Formato da flag | `sl{...` |
| - | 2 | 2 - Rua da imagem | `sl{...` |
| - | 3 | 3 - Cidade da estação | `sl{...` |
| - | 4 | 3 - Estação | `sl{...` |
| - | 5 | 3 - Ano de abertura | `sl{...` |
| - | 6 | 3 - Número de plataformas | `sl{...` |
| - | 7 | 4 - Edifício | `sl{...` |
| - | 8 | 4 - País | `sl{...` |
| - | 9 | 4 - Cidade | `sl{...` |
| - | 10 | 5 - Cidade do café | `sl{...` |
| - | 11 | 5 - Rua do café | `sl{...` |
| - | 12 | 5 - Telefone | `sl{...` |
| - | 13 | 5 - Email | `sl{...` |
| - | 14 | 5 - Sobrenome do proprietário | `sl{...` |
| - | 15 | 6 - Restaurante | `sl{...` |
| - | 16 | 6 - Editor da Bon Appétit | `sl{...` |
| - | 17 | 7 - Nome da estátua | `sl{...` |
| - | 18 | 7 - Fotógrafa | `sl{...` |
| - | 19 | 8 - Personagem da estátua | `sl{...` |
| - | 20 | 8 - Local da estátua | `sl{...` |
| - | 21 | 8 - Edifício em frente | `sl{...` |
| - | 22 | 9 - Hotel | `sl{...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
