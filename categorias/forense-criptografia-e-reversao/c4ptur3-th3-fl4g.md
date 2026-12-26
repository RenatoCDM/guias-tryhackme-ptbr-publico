# c4ptur3-th3-fl4g

[Sala na TryHackMe](https://tryhackme.com/room/c4ptur3th3fl4g) · Challenge · Codificações, áudio e esteganografia

## Tradução e deslocamento

Trate cada entrada como uma codificação independente e preserve maiúsculas, espaços e pontuação na resposta. Reconheça leetspeak pelas substituições de números por letras. Para os demais textos, teste a representação sugerida pelo alfabeto: grupos de oito bits, Base32, Base64, hexadecimal, ROT13, ROT47, Morse e códigos ASCII em decimal. Ferramentas locais da Kali ajudam a conferir o resultado:

```bash
printf '%s' '<TEXTO_BASE32>' | base32 -d
printf '%s' '<TEXTO_BASE64>' | base64 -d
printf '%s' '<TEXTO_ROT13>' | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

Na última entrada, aplique **Base64 → Morse → binário → ASCII → ROT47 → ASCII decimal**. O resultado intermediário de Morse é uma sequência de `0` e `1`; divida-a em octetos. Após ROT47, os números decimais separados por espaços representam os caracteres da frase final. Confira cada camada antes de prosseguir, pois um único símbolo incorreto desloca todos os octetos.

## Espectrograma

Baixe o arquivo WAV da Task 2 e abra-o no Audacity ou Sonic Visualiser. Mude a visualização da faixa de **Waveform** para **Spectrogram** e ajuste a escala de frequências até que as letras desenhadas no sinal fiquem legíveis. A resposta tem três palavras; copie o texto com a mesma capitalização observada. Não é necessário iniciar uma AttackBox.

## Esteganografia

Baixe a imagem da Task 3 e examine seus metadados com `file` e `exiftool`. Em seguida, extraia o conteúdo embutido com:

```bash
steghide info stegosteg.jpg
steghide extract -sf stegosteg.jpg
cat <ARQUIVO_EXTRAIDO>
```

Se a ferramenta solicitar uma senha, experimente a entrada vazia antes de procurar outra pista. O texto extraído é a resposta da tarefa; o guia não a reproduz.

## Segurança por obscuridade

Baixe o arquivo da Task 4 e identifique seu formato com `file`. Liste o conteúdo do arquivo compactado sem extraí-lo para descobrir o primeiro nome completo, inclusive a extensão. Depois extraia em uma pasta temporária e inspecione o arquivo interno com `strings` ou um editor hexadecimal. O texto procurado está embutido nos bytes, fora da imagem visível:

```bash
file <ARQUIVO_BAIXADO>
7z l <ARQUIVO_BAIXADO>
7z x <ARQUIVO_BAIXADO> -o<PASTA_TEMPORARIA>
strings -a <ARQUIVO_INTERNO> | less
```

Envie as duas respostas exatamente como aparecem nos artefatos. Verifique 100% de progresso e apague os arquivos temporários da análise ao terminar.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | leet speak | `can...` |
| 1 | 2 | binário | `let...` |
| 1 | 3 | Base32 | `bas...` |
| 1 | 4 | Base64 | `Eac...` |
| 1 | 5 | hexadecimal | `hex...` |
| 1 | 6 | ROT13 | `Rot...` |
| 1 | 7 | ROT47 | `You...` |
| 1 | 8 | Morse | `TEL...` |
| 1 | 9 | decimal | `Unp...` |
| 1 | 10 | várias codificações | `Let...` |
| 2 | 1 | áudio no espectrograma | `Sup...` |
| 3 | 1 | mensagem oculta na imagem | `Spa...` |
| 4 | 1 | primeiro nome de arquivo | `hac...` |
| 4 | 2 | texto oculto | `AHH...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
