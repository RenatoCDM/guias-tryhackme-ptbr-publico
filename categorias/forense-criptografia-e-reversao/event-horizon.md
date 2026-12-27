# Event Horizon

Sala: [Event Horizon](https://tryhackme.com/room/eventhorizonroom) · Categoria: Challenge

## Preparação

Baixe o pacote da tarefa, confirme o MD5 mostrado na sala e extraia `traffic.pcapng` e `powershell.DMP` em uma área de análise. Não execute o conteúdo do dump nem scripts recuperados. Mapeie os protocolos com `tshark -r traffic.pcapng -q -z protocols`; a sequência do caso passa por POP3, SMTP, HTTP e C2.

## Resolução

### Pergunta 1 - Credencial

Filtre `pop` no Wireshark e use **Follow TCP Stream** no fluxo de autenticação. Se o cliente usar `AUTH LOGIN`, decodifique os campos Base64 de usuário e senha. Compare as tentativas com a resposta do servidor para escolher o par aceito, na ordem pedida pela sala.

Resposta: `tom...`

### Pergunta 2 - Mensagem

Siga o fluxo SMTP enviado após a autenticação. Leia o corpo da mensagem de phishing dentro de `DATA`, até o terminador SMTP, e copie a frase solicitada sem confundi-la com os cabeçalhos de remetente e assunto.

Resposta: `Tom...`

### Pergunta 3 - Comando PowerShell

Nas requisições HTTP e nos eventos associados ao PowerShell, encontre o download do script malicioso. Reconstrua a linha de comando que o busca e executa, preservando `IEX`, capitalização, URL, aspas e pontuação. O conteúdo do script é analisado na pergunta seguinte; aqui a resposta é o comando completo.

Resposta: `IEX...`

### Pergunta 4 - Valor codificado

Exporte o payload transferido pelo HTTP. Se o script contiver Base64 com Deflate bruto, decodifique com `base64.b64decode` e `zlib.decompress(dados, -15)`. Abra o estágio .NET resultante no ILSpy e encontre a configuração `AESSetupKey` usada no primeiro estágio do Covenant; copie o valor codificado literal associado a essa configuração.

Resposta: `l86...`

### Pergunta 5 - Hash

Siga o fluxo TCP do Covenant C2 e salve as mensagens `i=...&data=...&session=...`. Use o [CovenantDecryptor](https://github.com/naacbin/CovenantDecryptor) em ambiente isolado com a chave AES inicial da pergunta 4 para recuperar o módulo RSA. Extraia a chave RSA privada de `powershell.DMP`, derive a chave de sessão e decifre as mensagens seguintes. Procure o comando de Mimikatz e o dump SAM; leia especificamente o hash NTLM da conta Administrator, e não o de outra conta no mesmo dump.

Resposta: `13b...`

### Pergunta 6 - Flag

Entre as respostas já decifradas do C2, identifique a imagem transmitida em Base64. Decodifique-a para um arquivo, confirme com `file` que é PNG e abra a imagem para ler a flag visível. Use o conteúdo da imagem, não uma sequência parecida em outro pacote.

Resposta: `FLA...`

Apague o ZIP, PCAP e dump temporários após a análise.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
