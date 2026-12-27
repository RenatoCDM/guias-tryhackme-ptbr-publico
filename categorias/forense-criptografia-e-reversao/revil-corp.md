# REvil Corp

[Sala na TryHackMe](https://tryhackme.com/room/revilcorp) · Challenge · Resposta a incidente com Redline

## Preparação

Inicie a Lab Machine e abra `Desktop/Analysis File/Mandiant Analysis` no Redline; o carregamento pode levar alguns minutos. Os artefatos já estão coletados, então examine **System Information**, **File Download History**, **Timeline** e os diretórios da imagem pela interface. A sala fornece RDP para a máquina; a AttackBox não é necessária.

## Resolução

### Pergunta 1 - Nome do funcionário

Em **System Information**, leia o usuário conectado no momento da coleta. Confira o nome completo associado ao perfil, não apenas o identificador abreviado da conta.

Resposta: `Joh...`

### Pergunta 2 - Sistema operacional

Na mesma seção, combine edição, número de build e service pack do sistema Windows. Copie a designação completa mostrada pelo Redline, preservando os espaços.

Resposta: `Win...`

### Pergunta 3 - Executável malicioso

Abra **File Download History** e localize o download que precede o início da criptografia na Timeline. O nome do executável baixado, com extensão `.exe`, é a resposta; não use o nome do decryptor obtido depois.

Resposta: `Win...`

### Pergunta 4 - URL de download

Abra os detalhes do executável da pergunta 3 em **File Download History**. Copie o endereço de origem completo, incluindo esquema, porta, diretório e nome do arquivo; trate o endereço como evidência, sem acessá-lo diretamente.

Resposta: `htt...`

### Pergunta 5 - MD5 do executável

Nos metadados do mesmo download ou arquivo, leia o campo **MD5**. Verifique que o hash está vinculado ao executável malicioso da pergunta 3 e envie os 32 caracteres hexadecimais, não o SHA-256.

Resposta: `890...`

### Pergunta 6 - Tamanho em KB

Nos detalhes do executável malicioso, encontre o tamanho exibido em kilobytes. Envie somente a parte numérica, sem `KB` nem separador de milhar.

Resposta: `1...`

### Pergunta 7 - Extensão dos arquivos renomeados

Na **Timeline**, filtre eventos de `Rename` após a execução do malware. Compare nomes anteriores e posteriores dos documentos e anote a extensão acrescentada aos arquivos cifrados, incluindo o ponto inicial.

Resposta: `.t4...`

### Pergunta 8 - Número de arquivos renomeados

Com o mesmo filtro de `Rename`, conte apenas arquivos de dados que receberam a extensão da pergunta 7. Exclua a nota de resgate, arquivos temporários e registros repetidos do mesmo arquivo; envie o total decimal.

Resposta: `4...`

### Pergunta 9 - Caminho do papel de parede

Pesquise na Timeline ou nos artefatos de arquivo um bitmap `.bmp` criado em `AppData\Local\Temp` no período da infecção. Correlacione seu uso como wallpaper e copie o caminho absoluto, com unidade e nome do arquivo.

Resposta: `C:\...`

### Pergunta 10 - Nota no Desktop

Abra o Desktop do perfil afetado no Redline e identifique a nota de resgate. Copie o nome do arquivo com sua extensão, sem o caminho completo.

Resposta: `t48...`

### Pergunta 11 - Arquivo em Favorites

Inspecione `C:\Users\<USUARIO>\Favorites\Links for United States\`. Encontre o atalho que recebeu a extensão do ransomware; envie seu nome completo, incluindo as extensões original e acrescentada.

Resposta: `Gob...`

### Pergunta 12 - Arquivo oculto de zero bytes

No Desktop, habilite a visualização de arquivos ocultos e ordene por tamanho. Entre os artefatos da infecção, identifique o arquivo de **0 bytes** e copie seu nome com extensão.

Resposta: `d60...`

### Pergunta 13 - MD5 do decryptor

Volte a **File Download History** e localize a ferramenta de descriptografia obtida pela vítima **depois** da infecção. Abra seus metadados e leia o MD5; confirme que difere do hash do malware da pergunta 5.

Resposta: `f61...`

### Pergunta 14 - URL oferecida para descriptografar um arquivo

Leia a nota de resgate e compare com o histórico do navegador para identificar o serviço de descriptografia gratuita citado. Copie a URL completa, inclusive o identificador no caminho, sem navegar para ela.

Resposta: `htt...`

### Pergunta 15 - Três nomes do malware, em ordem alfabética

Use a família de ransomware indicada pela nota, extensão e indicadores anteriores para pesquisar seus nomes alternativos em uma fonte de inteligência de ameaças. Ordene os três nomes alfabeticamente e separe-os por vírgulas, sem espaços extras.

Resposta: `rev...`

Confirme cada resposta e encerre a Lab Machine ao chegar a 100%.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os procedimentos estão no próprio texto.
