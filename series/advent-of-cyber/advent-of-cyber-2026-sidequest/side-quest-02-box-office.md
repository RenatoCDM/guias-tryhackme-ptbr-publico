# Side Quest 2 - Box Office

Este guia acompanha a sala [SQ2: Box Office](https://tryhackme.com/room/sq2-box-office-4npjbgdt), do Advent of Cyber 2026. A tarefa pede um código de três letras, um hífen e cinco letras, escondido na mensagem em vídeo do Yeti. A sala não tem máquina alvo: o arquivo MP4 é todo o escopo do exercício.

Os comandos abaixo foram testados no Kali Linux. Uma distribuição Linux própria ou a AttackBox do TryHackMe também servem. A máquina própria permite conservar o vídeo, o executável recuperado e o histórico da análise entre sessões.

## 1. Obter e reconhecer o vídeo

Entre na sala e clique em **Download Task Files**. Salve o MP4 no diretório de trabalho. Se o navegador bloquear a abertura direta do link temporário, copie o endereço gerado pelo botão e faça o download com `curl -L` antes de ele expirar. Não é necessário iniciar a AttackBox.

```bash
mkdir -p ~/sq2-box-office
cd ~/sq2-box-office

# Substitua NOME_DO_ARQUIVO pelo nome recebido da sala.
cp ~/Downloads/NOME_DO_ARQUIVO.mp4 mensagem.mp4
file mensagem.mp4
ffprobe -v error -show_entries \
  format=duration,size:stream=index,codec_type,codec_name \
  -of json mensagem.mp4
exiftool mensagem.mp4
```

Reproduza o vídeo. A imagem mostra o Yeti falando, sem apresentar o código diretamente. O arquivo contém vídeo H.264 e áudio AAC, com cerca de 46 segundos. A pista da sala, **“Look deep within”**, aponta para o conteúdo do próprio arquivo.

## 2. Localizar a pista nos átomos MP4

Uma inspeção de cadeias imprimíveis com seus deslocamentos revela um poema perto do fim do MP4:

```bash
strings -a -t d mensagem.mp4 | grep -A5 'A video I leave'
```

O poema diz para alterar os primeiros bytes da gravação e menciona um **ELF**. O dado está em um átomo MP4 do tipo `free`, depois do `mdat`. Os átomos MP4 começam com quatro bytes de tamanho e quatro bytes de tipo. Para conferir o início da área encontrada:

```bash
# Substitua OFFSET pelo deslocamento decimal mostrado pelo strings,
# arredondando para alguns bytes antes do começo do poema.
xxd -s OFFSET -l 256 mensagem.mp4
```

Após o poema há uma linha hexadecimal iniciada por `7f454c46`, a assinatura de um ELF. Ela contém **128 caracteres hexadecimais**, que codificam os 64 bytes do cabeçalho. O [script de reconstrução](scripts/sq2_reconstruir_elf.py) localiza essa linha no átomo `free`, converte o hexadecimal em bytes e substitui os primeiros 64 bytes de uma **cópia** do vídeo:

```bash
python3 scripts/sq2_reconstruir_elf.py mensagem.mp4 video-recuperado.elf
file video-recuperado.elf
readelf -h -l video-recuperado.elf
```

O `file` deve identificar um ELF de 64 bits para x86-64. O `readelf` confirma o ponto de entrada e o segmento executável. O MP4 original permanece intacto.

## 3. Entender o jogo embutido

Execute o ELF recuperado somente no ambiente de análise do desafio:

```bash
chmod +x video-recuperado.elf
./video-recuperado.elf
```

O programa abre um Sokoban. Use `W`, `A`, `S`, `D` para mover `@`; `U` ou `Z` para desfazer; `R` para reiniciar; `Q` para sair. O objetivo é colocar as caixas `A`, `B`, `C`, `D` sobre quatro casas com letras, deixando as **posições finais das caixas em ordem A, B, C, D da esquerda para a direita**. As letras visíveis na linha superior, depois dos movimentos, compõem o código: as três primeiras, um hífen, e as cinco seguintes.

O tabuleiro tem passagens estreitas. A caixa à direita e as duas casas separadas por paredes tornam tentativas aleatórias trabalhosas. Para calcular uma sequência reproduzível, use o [resolvedor Sokoban](scripts/sq2_resolver_sokoban.py). Ele faz uma busca em largura nos estados formados pela posição do jogador e pelas quatro caixas identificadas, evita empurrá-las para cantos sem objetivo e grava os movimentos em `movimentos.txt`:

```bash
python3 scripts/sq2_resolver_sokoban.py
wc -c movimentos.txt
```

O [auxiliar de execução](scripts/sq2_jogar_sokoban.py) envia os movimentos **um a um** por um pseudo terminal. Isso é necessário porque enviar toda a sequência em uma única operação de entrada faz o programa consumir o bloco de uma vez. O auxiliar lê a última linha de letras desenhada pelo jogo e imprime o código com hífen:

```bash
python3 scripts/sq2_jogar_sokoban.py video-recuperado.elf movimentos.txt
```

Confira se a saída mostra o código de oito letras no padrão pedido. A sala aceita esse código na primeira pergunta. Na segunda pergunta, que é informativa, basta clicar em **Check**. A confirmação da plataforma aparece ao concluir a sala.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Código de três letras, hífen e cinco letras oculto no vídeo | `BCA...` |

## Arquivos auxiliares

- [sq2_reconstruir_elf.py](scripts/sq2_reconstruir_elf.py) - recupera o cabeçalho ELF guardado no átomo `free` do MP4 e gera uma cópia executável.
- [sq2_resolver_sokoban.py](scripts/sq2_resolver_sokoban.py) - calcula a sequência de movimentos para o tabuleiro Sokoban.
- [sq2_jogar_sokoban.py](scripts/sq2_jogar_sokoban.py) - envia os movimentos pelo pseudo terminal e lê o código mostrado pelo jogo.

[Voltar às Side Quests de 2026](README.md)
