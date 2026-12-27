# c4ptur3-th3-fl4g

[Sala na TryHackMe](https://tryhackme.com/room/c4ptur3th3fl4g) · Challenge · Codificações, áudio e esteganografia

## Preparação

Use os textos e arquivos fornecidos nas quatro tarefas da sala. Copie cada entrada sem alterar espaços ou pontuação. As etapas são independentes, exceto a décima codificação, que combina vários formatos. A Kali local basta para decodificar e examinar os artefatos.

## Tarefa 1 - Tradução e deslocamento

### Tarefa 1, pergunta 1 - Leet speak

Substitua os algarismos que imitam letras no texto da pergunta e leia a frase resultante. Confira os espaços e o ponto de interrogação antes de enviar.

Resposta: `can...`

### Tarefa 1, pergunta 2 - Binário

Separe a sequência em blocos de oito bits e interprete cada bloco como um caractere ASCII. Você pode testar com `python3 -c 's="<BITS>"; print(bytes(int(x,2) for x in s.split()).decode())'`.

Resposta: `let...`

### Tarefa 1, pergunta 3 - Base32

Copie a sequência Base32 integralmente e execute `printf '%s' '<TEXTO_BASE32>' | base32 -d`. Se houver quebra de linha, remova apenas a quebra introduzida pela formatação.

Resposta: `bas...`

### Tarefa 1, pergunta 4 - Base64

Decodifique a entrada com `printf '%s' '<TEXTO_BASE64>' | base64 -d`. Preserve a pontuação e as maiúsculas da frase exibida.

Resposta: `Eac...`

### Tarefa 1, pergunta 5 - Hexadecimal

Agrupe os dígitos de dois em dois e converta os bytes com `printf '%s' '<HEX>' | xxd -r -p`. Não trate os bytes como números decimais.

Resposta: `hex...`

### Tarefa 1, pergunta 6 - ROT13

Aplique `printf '%s' '<TEXTO>' | tr 'A-Za-z' 'N-ZA-Mn-za-m'`. O deslocamento muda letras; sinais e números permanecem iguais.

Resposta: `Rot...`

### Tarefa 1, pergunta 7 - ROT47

Para caracteres ASCII imprimíveis, subtraia 33, some 47 módulo 94 e adicione 33. Este comando mostra o resultado sem depender de serviço externo:

```bash
python3 - <<'PY'
s = '<TEXTO_ROT47>'
print(''.join(chr(33 + ((ord(c) - 33 + 47) % 94)) if 33 <= ord(c) <= 126 else c for c in s))
PY
```

Resposta: `You...`

### Tarefa 1, pergunta 8 - Morse

Separe letras por espaço e palavras pela barra indicada na pergunta. Traduza cada código com uma tabela Morse e confira a capitalização da frase final.

Resposta: `TEL...`

### Tarefa 1, pergunta 9 - ASCII decimal

Separe os valores decimais e converta cada um para o caractere ASCII correspondente: `python3 -c 's="<NUMEROS>"; print("".join(chr(int(x)) for x in s.split()))'`.

Resposta: `Unp...`

### Tarefa 1, pergunta 10 - Várias codificações

Siga a sequência **Base64 → Morse → binário → ASCII → ROT47 → ASCII decimal**. Primeiro decodifique Base64; traduza o Morse resultante para `0` e `1`, divida em octetos e converta em ASCII. Aplique ROT47 sobre esse texto. Por fim, interprete os números decimais separados por espaço como caracteres. Confira cada etapa antes da seguinte: um símbolo errado desloca todos os octetos.

Resposta: `Let...`

## Tarefa 2 - Espectrograma

### Tarefa 2, pergunta 1 - Mensagem no áudio

Baixe o WAV da tarefa e abra no Audacity ou Sonic Visualiser. Mude a visualização da faixa de **Waveform** para **Spectrogram** e ajuste escala e contraste das frequências até as letras desenhadas ficarem legíveis. Transcreva as três palavras com a capitalização mostrada.

Resposta: `Sup...`

## Tarefa 3 - Esteganografia

### Tarefa 3, pergunta 1 - Mensagem oculta na imagem

Baixe a imagem, confira seu tipo com `file` e examine o conteúdo embutido. Execute `steghide info stegosteg.jpg` e `steghide extract -sf stegosteg.jpg`; se houver pedido de senha, teste primeiro a entrada vazia. Leia o arquivo extraído com `cat`. O conteúdo é a resposta.

Resposta: `Spa...`

## Tarefa 4 - Segurança por obscuridade

### Tarefa 4, pergunta 1 - Primeiro nome de arquivo

Identifique o formato do download com `file <ARQUIVO_BAIXADO>`. Liste o arquivo compactado sem extrair: `7z l <ARQUIVO_BAIXADO>`. Copie o primeiro nome de arquivo mostrado, incluindo a extensão.

Resposta: `hac...`

### Tarefa 4, pergunta 2 - Texto oculto

Extraia o arquivo em pasta temporária com `7z x <ARQUIVO_BAIXADO> -o<PASTA_TEMPORARIA>`. Rode `strings -a <ARQUIVO_INTERNO>` e examine os bytes em editor hexadecimal se a saída não mostrar a frase. Procure texto embutido fora da imagem visível e copie-o exatamente.

Resposta: `AHH...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.