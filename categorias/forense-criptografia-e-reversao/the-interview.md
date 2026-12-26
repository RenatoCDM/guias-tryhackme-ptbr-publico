# The Interview

Guia da sala [The Interview](https://tryhackme.com/room/theinterview). A investigação parte de uma imagem E01 de Windows e reúne e-mail, projeto .NET, histórico do Defender e análise estática de um payload. Inicie somente a Lab Machine; a AttackBox não é necessária.

## 1. Montagem e linha do tempo

Na estação forense, abra `capture.E01` no FTK Imager e monte o volume como somente leitura. Identifique o perfil do usuário e preserve os caminhos e horários encontrados. Comece pelo e-mail de avaliação técnica e seus anexos; o remetente fornece o primeiro indicador. Extraia o arquivo de projeto recebido e procure comandos de compilação suspeitos, especialmente alvos `Target` e tarefas `Exec` em `.csproj`. O projeto pode disparar uma etapa maliciosa durante o build, sem que o código principal pareça suspeito.

## 2. Stager e payload

Leia o comando de build sem executá-lo. Siga o script acionado por ele e identifique a URL completa de download do executável. Correlacione o nome do arquivo com os artefatos do perfil, incluindo `AppData\Local\Temp`. Se o binário não estiver mais no diretório, verifique se o Microsoft Defender o colocou em quarentena.

O histórico fica em `ProgramData\Microsoft\Windows Defender\Scans\History\Service\DetectionHistory`. Os registros contêm strings em Unicode. No PowerShell da estação forense, a partir de `Service`, a pesquisa recursiva abaixo recupera o campo de hash associado ao caminho do executável:

```powershell
Get-ChildItem -Recurse -File |
  Select-String -Pattern 'ThreatTrackingSha256' -Encoding Unicode
```

Confirme que o campo pertence ao arquivo indicado pela URL e copie somente os 64 caracteres hexadecimais do SHA-256. A saída pode conter bytes não textuais e quebrar a linha no console.

Para analisar a conta e a chave, recupere o executável em quarentena **sem executá-lo**. No PowerShell administrativo da estação forense, copie os metadados e os dados da imagem montada para a estrutura de quarentena do Defender local e restaure a amostra em uma pasta temporária:

```powershell
$origem = 'D:\ProgramData\Microsoft\Windows Defender\Quarantine'
$destino = 'C:\ProgramData\Microsoft\Windows Defender\Quarantine'
Copy-Item "$origem\Entries\*" "$destino\Entries" -Force
Copy-Item "$origem\ResourceData\*" "$destino\ResourceData" -Recurse -Force
New-Item -ItemType Directory -Path 'C:\restore' -Force | Out-Null
& "$env:ProgramFiles\Windows Defender\MpCmdRun.exe" -Restore -All -Path 'C:\restore'
```

Adapte a letra da unidade se a montagem não aparecer como `D:`. Mantenha a proteção do Defender ativa e abra o arquivo restaurado apenas no descompilador.

## 3. Análise estática do comportamento

Examine o executável em um descompilador .NET, como o dnSpy disponível em `Desktop\tools`. A rotina principal tenta criar uma conta com `net user` e adicioná-la ao grupo `Administrators`. O nome da conta aparece no argumento do comando. Na rotina de criptografia, localize as duas constantes convertidas com `Encoding.UTF8.GetBytes`: a chave de 32 bytes e o vetor de inicialização de 16 bytes. O programa usa AES de 256 bits; na decifração, use modo CBC e preenchimento PKCS7.

O relatório `.csv.enc` fica em `Users\<usuario>\Documents` da imagem montada. Decifre seus bytes com a chave e o IV extraídos do binário. No CSV em texto claro, localize o campo `Access_Token` da última linha e aplique **From Hex** no CyberChef, ou converta os pares hexadecimais em bytes e decodifique como UTF-8. Confira o formato `THM{...}` antes de enviá-lo à sala. As respostas completas, inclusive hash, conta, chave e flag, ficam fora deste guia.

## 4. Conferência

Responda às sete perguntas na ordem dos artefatos: remetente, arquivo iniciador, URL, SHA-256, conta local, chave e flag. Confira o progresso de 100% e encerre a Lab Machine.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Mark as complete | `Con...` |
| 2 | 1 | What email address sent the technical assessment? | `eca...` |
| 2 | 2 | Which file contains the command responsible for initiating the compromise? | `Tec...` |
| 2 | 3 | What is the full URL used to download the executable payload? | `htt...` |
| 2 | 4 | What is the SHA-256 hash of the executable payload? | `7d2...` |
| 2 | 5 | Which local account does the payload attempt to add to the Administrators group? | `sup...` |
| 2 | 6 | What encryption key was used to protect the report? | `1NT...` |
| 2 | 7 | What is the flag? | `THM{H3y...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
