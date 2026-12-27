# Disk Analysis & Autopsy

[Sala na TryHackMe](https://tryhackme.com/room/autopsy2ze0) · Challenge · Forense de disco Windows

## Preparação

Inicie a Lab Machine e abra no Autopsy o caso fornecido no desktop. Se a fonte de dados estiver indisponível, indique novamente a imagem `HASAN2.E01` na pasta `Case Files`. Os módulos de ingestão já foram executados. Use o RDP da própria sala se a visualização integrada falhar; não é preciso iniciar AttackBox. Confirme cada achado no arquivo ou artefato indicado, preservando vírgulas, espaços e maiúsculas nas respostas.

## Identificação do sistema

### Pergunta 1 - MD5 da imagem E01

Selecione **Data Sources → HASAN2.E01 → File Metadata**. Leia o MD5 exibido para a fonte de dados e copie os 32 caracteres hexadecimais, sem espaços.

Resposta: `3f0...`

### Pergunta 2 - Nome da conta do computador

Em **Results → Extracted Content → Operating System Information**, abra os dados do hive `SYSTEM`. Localize o nome do computador e copie a grafia completa, inclusive o hífen.

Resposta: `DES...`

### Pergunta 3 - Usuários em ordem alfabética

Abra **Operating System User Account** e ordene a coluna de nomes em ordem alfabética. Transcreva todas as contas exibidas separadas por vírgula, sem acrescentar espaços.

Resposta: `H4S...`

### Pergunta 4 - Último usuário a entrar

Na mesma tabela de contas, ordene a coluna de último acesso em ordem decrescente. Leia o nome da primeira conta com data de login válida, em vez de usar a ordem de criação.

Resposta: `siv...`

## Rede e programas

### Pergunta 5 - IP do computador

Pesquise `irunin.ini` em `Vol3/Program Files (x86)`, abra o arquivo e localize o endereço IPv4 registrado pela ferramenta de rede. Copie os quatro octetos.

Resposta: `192...`

### Pergunta 6 - MAC do computador

No mesmo `irunin.ini`, leia o identificador da interface. Formate os seis pares hexadecimais com hífens, como pedido pela sala.

Resposta: `08-...`

### Pergunta 7 - Placa de rede

Abra o hive `SOFTWARE` e navegue até `ROOT/Microsoft/Windows NT/CurrentVersion/NetworkCards/2`. O valor `Description` contém o modelo completo do adaptador; copie também os parênteses e a barra.

Resposta: `Int...`

### Pergunta 8 - Ferramenta de monitoramento da rede

Volte ao resultado de `irunin.ini` e observe o diretório pai em `Program Files (x86)`. O nome do programa instalado nesse diretório é o solicitado.

Resposta: `Loo...`

## Navegador, imagem e PowerShell

### Pergunta 9 - Coordenadas do favorito do Google Maps

Em **Results → Extracted Content → Web Bookmarks**, filtre o favorito do Google Maps. Leia a latitude e longitude no URL e transcreva no formato de graus, minutos e segundos solicitado, conferindo os indicadores de hemisfério.

Resposta: `12°...`

### Pergunta 10 - Nome completo no papel de parede

Percorra **Images/Videos** nas pastas de usuários, sobretudo temas e papéis de parede. Abra as miniaturas em tamanho suficiente ou exporte a imagem para a VM. Leia o nome escrito na própria arte e copie nome e sobrenome.

Resposta: `Ant...`

### Pergunta 11 - Primeira flag no arquivo alterado

Leia `Users/<USUARIO>/AppData/Roaming/Microsoft/Windows/PowerShell/PSReadLine/ConsoleHost_history.txt`. Procure a linha PowerShell que substitui texto no arquivo de flag: o argumento antigo da substituição registra o valor **antes** da alteração. A pergunta pede esse valor inicial, não o conteúdo atual do arquivo.

Resposta: `fla...`

### Pergunta 12 - Mensagem ao proprietário

Abra `exploit.ps1` no Desktop da mesma conta. Leia a mensagem destinada ao proprietário dentro do script e copie a flag completa com a capitalização exibida.

Resposta: `fla...`

## Ferramentas e outros artefatos

### Pergunta 13 - Duas ferramentas de extração de senhas

No histórico do Defender em `ProgramData/Microsoft/Windows Defender/Scans/History/Service/DetectionHistory/02`, examine os registros e caminhos dos executáveis detectados. Identifique os dois programas de extração de credenciais e envie seus nomes em ordem alfabética, separados por vírgula.

Resposta: `Laz...`

### Pergunta 14 - Autor do arquivo YARA

Procure arquivos compactados em `Users/*/Downloads`, liste o conteúdo e abra a regra `.yar` encontrada. Leia a metainformação `author` da regra, preservando pontuação e apelido entre parênteses.

Resposta: `Ben...`

### Pergunta 15 - Arquivo do exploit MS-NRPC

Pesquise em Downloads o arquivo ZIP relacionado a **MS-NRPC/ZeroLogon**. Copie o nome inteiro da entrada encontrada, incluindo números, espaços e extensão `.zip`.

Resposta: `2.2...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os caminhos de evidência estão no próprio texto. Encerre a Lab Machine depois da análise.