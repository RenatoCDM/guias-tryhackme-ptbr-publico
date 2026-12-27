# The Interview

Guia da sala [The Interview](https://tryhackme.com/room/theinterview). A investigação parte de uma imagem E01 de Windows e reúne e-mail, projeto .NET, histórico do Defender e análise estática de um payload. Inicie somente a Lab Machine; a AttackBox não é necessária.

## Preparação

Na estação forense, abra `capture.E01` no FTK Imager e monte o volume como somente leitura. Anote a letra atribuída à imagem e preserve caminhos e horários antes de exportar os artefatos. O perfil investigado contém o convite da avaliação, o projeto recebido, registros do Defender e um relatório cifrado.

## Resolução

### Tarefa 1, pergunta 1 - Mark as complete

Leia o cenário na sala e confirme que a imagem foi montada sem alteração. Esta etapa só marca o início da investigação.

Resposta: sem entrada; clique em **Check**.

### Tarefa 2, pergunta 1 - What email address sent the technical assessment?

No perfil do usuário da imagem, abra o arquivo `.eml` da avaliação técnica na área de trabalho. Leia o cabeçalho `From:` e copie apenas o endereço de e-mail, não o nome de exibição. Confira o domínio contra o contexto do convite.

Resposta: `eca...`

### Tarefa 2, pergunta 2 - Which file contains the command responsible for initiating the compromise?

Extraia o projeto de avaliação recebido e inspecione seus arquivos sem compilá-lo. Procure alvos `Target` e tarefas `Exec` nos arquivos `.csproj`; o arquivo que contém um comando de build inesperado é o iniciador. Envie o nome do arquivo com extensão.

Resposta: `Tec...`

### Tarefa 2, pergunta 3 - What is the full URL used to download the executable payload?

Leia o `Exec` da pergunta anterior e siga o script que ele aciona no perfil do usuário, inclusive em `AppData\Local\Temp`. Encontre a instrução de download do payload e copie a URL completa, com esquema, domínio e nome do executável.

Resposta: `htt...`

### Tarefa 2, pergunta 4 - What is the SHA-256 hash of the executable payload?

Correlacione o nome do executável da URL com o histórico do Microsoft Defender em `ProgramData\Microsoft\Windows Defender\Scans\History\Service\DetectionHistory`. Os registros podem conter Unicode e bytes não textuais; na estação forense, pesquise o campo de hash:

```powershell
Get-ChildItem -Recurse -File |
  Select-String -Pattern 'ThreatTrackingSha256' -Encoding Unicode
```

Confira que o registro pertence ao mesmo arquivo e copie só os 64 caracteres hexadecimais de `ThreatTrackingSha256`.

Resposta: `7d2...`

### Tarefa 2, pergunta 5 - Which local account does the payload attempt to add to the Administrators group?

Se o Defender removeu o executável do diretório original, restaure uma cópia da quarentena da **imagem do laboratório** para uma pasta temporária da estação forense, mantendo o Defender ativo. Adapte a letra da unidade montada:

```powershell
$origem = 'D:\ProgramData\Microsoft\Windows Defender\Quarantine'
$destino = 'C:\ProgramData\Microsoft\Windows Defender\Quarantine'
Copy-Item "$origem\Entries\*" "$destino\Entries" -Force
Copy-Item "$origem\ResourceData\*" "$destino\ResourceData" -Recurse -Force
New-Item -ItemType Directory -Path 'C:\restore' -Force | Out-Null
& "$env:ProgramFiles\Windows Defender\MpCmdRun.exe" -Restore -All -Path 'C:\restore'
```

Abra a amostra restaurada somente no dnSpy. Na rotina principal, localize `net user` e `net localgroup Administrators`; o nome de conta passado aos comandos é a resposta.

Resposta: `sup...`

### Tarefa 2, pergunta 6 - What encryption key was used to protect the report?

No mesmo executável aberto no dnSpy, siga a rotina de criptografia do relatório. Ela converte duas constantes com `Encoding.UTF8.GetBytes`: uma de 32 bytes para AES-256 e outra de 16 bytes para o IV. Identifique qual constante é passada a `Key`, distinguindo-a da passada a `IV`, e copie a chave em texto.

Resposta: `1NT...`

### Tarefa 2, pergunta 7 - What is the flag?

Localize o relatório `.csv.enc` em `Users\<usuario>\Documents` da imagem. Com a chave e o IV extraídos do binário, decifre os bytes usando AES-256-CBC e padding PKCS7. No CSV resultante, leia `Access_Token` da última linha; seu valor é hexadecimal, então converta os pares em bytes e decodifique como UTF-8. Confirme o formato `THM{...}` e envie a flag. Depois, encerre a Lab Machine e apague as cópias temporárias.

Resposta: `THM{H3y...}`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
