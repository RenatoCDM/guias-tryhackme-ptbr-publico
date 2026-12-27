# Shock and Silence

[Abrir a sala no TryHackMe](https://tryhackme.com/room/shockandsilence)

A quinta etapa da série investiga a criptografia do controlador `DC-01` por meio de uma imagem parcial do disco. Inicie a Lab Machine e conecte-se por RDP com a conta `DFIR Analyst` e a senha exibida na tarefa. Os atalhos `Artifacts` e `DFIR-Tools` estão na área de trabalho. A imagem fica em `C:\Users\DFIR Analyst\Artifacts\DC-01-NTFS-Logs.ad1`.

## Abrir e preparar a evidência

No FTK Imager, escolha **File > Add Evidence Item > Image File** e carregue `DC-01-NTFS-Logs.ad1`. Expanda `Custom Content Image [Multi] [AD1] > C:\NONAME [NTFS] > [root]`. A coleta inclui os metadados NTFS, sobretudo `$MFT` e `$Extend\$UsnJrnl`; não oferece o conteúdo completo das pastas `Downloads`. Selecione `[root]`, clique com o botão direito e use **Export Files** para gravar os artefatos, por exemplo, em `C:\Users\DFIR Analyst\OUT`.

Abra o PowerShell da VM e gere um CSV pesquisável com o `MFTECmd.exe` fornecido em `DFIR-Tools`:

```powershell
& 'C:\Users\DFIR Analyst\DFIR-Tools\MFTECmd\MFTECmd.exe' `
  -f 'C:\Users\DFIR Analyst\OUT\[root]\$MFT' `
  --csv 'C:\Users\DFIR Analyst\OUT\parsed'
```

O CSV inclui caminhos, nomes e, para fluxos residentes, texto de `Zone.Identifier`. É possível abri-lo no Timeline Explorer ou filtrar as linhas no PowerShell. O diário USN pode complementar a sequência de renomeações quando seu fluxo `$J` estiver disponível para exportação.

## Tarefa 1, pergunta 1 - What is the full URL from which the ransomware was downloaded to the system?

Pesquise no CSV as entradas relacionadas ao ZIP suspeito e ao fluxo alternativo `Zone.Identifier`:

```powershell
Select-String -Path 'C:\Users\DFIR Analyst\OUT\parsed\*.csv' `
  -Pattern 'HiddenFile|Zone.Identifier|HostUrl' |
  Select-Object -First 20
```

O CSV registra o ZIP em `\Users\matthew.collins\Downloads` e uma entrada `HiddenFile.zip:Zone.Identifier`. No texto dessa entrada, `HostUrl` é a origem do download; `ReferrerUrl` indica o arquivo local que originou a navegação. Transcreva a URL inteira de `HostUrl`, incluindo o caminho e o nome do ZIP.

Resposta: `htt...`

## Tarefa 1, pergunta 2 - What was the original file name of the ransomware executable downloaded to the host?

Relacione o ZIP encontrado na etapa anterior aos arquivos surgidos em `Downloads`. No CSV, a sequência de registros perto do mesmo horário revela um executável sob `\Users\matthew.collins\Downloads\HiddenFile`. Filtre pelo diretório e examine os nomes de arquivo e suas entradas `Zone.Identifier`. A pergunta pede o nome original, anterior ao renomeio.

Resposta: `pb....`

## Tarefa 1, pergunta 3 - Which executable file initiated the encryption process on the system?

No CSV do `$MFT`, encontre outro executável suspeito que aparece na máquina perto da criação das primeiras notas de resgate e dos arquivos criptografados. Compare seus registros e horários com o executável descoberto em `Downloads`. Se tiver exportado o fluxo `$J` do diário USN, procure pelo mesmo identificador de arquivo e por eventos `RenameOldName` e `RenameNewName` para confirmar o renomeio. Não confunda o nome do download com o nome pelo qual a carga foi executada.

Resposta: `HpA...`

## Tarefa 1, pergunta 4 - What file extension was appended to the encrypted files?

No CSV, procure arquivos de bibliotecas e documentos que agora terminam com uma segunda extensão desconhecida. Há exemplos em `\Users\Public\Libraries` e no perfil do usuário, além de notas `README` com o mesmo sufixo. A cadeia anexada após a extensão original é o marcador da campanha. O campo do TryHackMe aceita o sufixo sem o ponto inicial.

Resposta: `EeU...`

## Tarefa 1, pergunta 5 - Go beyond the obvious - which ransomware group targeted the organisation?

Abra a nota de resgate e anote os identificadores que ela oferece: nome do arquivo, extensão, endereço de contato e modo de negociação. Correlacione esses indicadores com relatórios públicos de inteligência sobre ransomware. Procure convergência de vários sinais, pois a extensão isolada pode ser reutilizada por variantes ou afiliados. O campo da sala pede o **grupo**, não o nome do executável nem a extensão.

Resposta: `Bla...`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar à série Honeynet Collapse](README.md)
