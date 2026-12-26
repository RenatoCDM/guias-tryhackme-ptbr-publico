# Event Horizon

Sala: [Event Horizon](https://tryhackme.com/room/eventhorizonroom) · Categoria: Challenge

## Preparar as evidências

1. Baixe o pacote da tarefa e confirme o MD5 informado na sala. Ele contém `traffic.pcapng` e `powershell.DMP`. Extraia os arquivos em uma VM de análise, sem executar o conteúdo do dump ou scripts recuperados.
2. Abra o PCAP no Wireshark ou use `tshark -r traffic.pcapng -q -z protocols` para mapear POP3, SMTP e HTTP. Filtre POP3 e siga os fluxos TCP de autenticação. Decodifique os campos Base64 de `AUTH LOGIN` e identifique o par aceito pelo servidor.
3. No fluxo SMTP posterior, leia o corpo da mensagem de phishing. Nas requisições HTTP e no tráfego do PowerShell, localize a chamada que baixa o script malicioso; preserve o comando inteiro, incluindo maiúsculas, endereço e aspas.

## Covenant C2

4. Extraia o payload baixado do HTTP. Se vier como Base64 com Deflate bruto, use `base64.b64decode` e `zlib.decompress(dados, -15)`. Analise o binário .NET no ILSpy e encontre a configuração `AESSetupKey` usada no primeiro estágio do Covenant.
5. Siga o fluxo TCP do C2 e salve as mensagens de `i=...&data=...&session=...`. O [CovenantDecryptor](https://github.com/naacbin/CovenantDecryptor) permite recuperar o módulo RSA com a chave AES inicial. Extraia a chave RSA privada do `powershell.DMP`, obtenha a chave de sessão e decifre as mensagens seguintes. Execute a ferramenta em ambiente isolado e confira seus requisitos antes de instalá-la.
6. No texto decifrado, procure a execução de Mimikatz e o dump SAM. Identifique especificamente o hash NTLM do usuário Administrator.
7. Entre as respostas do C2, identifique uma imagem transferida em Base64. Decodifique-a, confirme `file` como PNG e visualize-a para ler a flag. Envie as seis respostas na sala e apague o ZIP, PCAP e dump temporários ao terminar.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Credencial | `tom...` |
| - | 2 | Mensagem | `Tom...` |
| - | 3 | Comando PowerShell | `IEX...` |
| - | 4 | Valor codificado | `l86...` |
| - | 5 | Hash | `13b...` |
| - | 6 | Flag | `FLA...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
