# Just a VPN Login

Guia da sala [Just a VPN Login](https://tryhackme.com/room/justavpnlogin), do módulo First Shift. A investigação correlaciona um login VPN suspeito com um executável identificado como Lumma.

## Preparação: reunir os indicadores

### Investigar o IP

Abra **View Site** na sala para acessar o TryDetectThis. Na aba **URL/IP Check**, pesquise o IP mostrado no alerta. No resumo, anote o ASN e a etiqueta que descreve o serviço. A localização geográfica, sozinha, não confirma que o login pertence à funcionária.

### Investigar o arquivo

Na aba **File Analysis**, pesquise o SHA-256 informado na tarefa. Leia o nome do arquivo no resumo e, em **Vendor Analysis**, filtre visualmente a linha da Microsoft para obter a assinatura. Em **File Communication Behavior**, examine os domínios contatados. Abra um dos domínios maliciosos na aba **URL/IP Check** e expanda **HTTPS Certificate Data**. Conte os nomes em `subject_alternative_name` para medir o tamanho da infraestrutura ligada ao certificado.

### Correlacionar a inteligência

Em **Detections and Reports**, abra a regra YARA atribuída a `kevoreilly` no GitHub e leia a expressão após `condition:`. Na aba **Reports**, siga o relatório sobre os afiliados do Lumma. Procure no texto pelas seções sobre a colaboração iniciada em 2024, o afiliado sediado no México e o serviço AnonRDP. Associe o aluguel de VPS à sub-técnica **Acquire Infrastructure: Virtual Private Server** no [MITRE ATT&CK](https://attack.mitre.org/techniques/T1583/003/).

## Tarefa 1, pergunta 1 - ASN do IP

Na aba **URL/IP Check** do TryDetectThis, consulte o IP do alerta e leia o campo `ASN` do resumo. Use o número do sistema autônomo, sem a localização geográfica.

Resposta: `212...`

## Tarefa 1, pergunta 2 - Serviço oferecido pelo IP

No mesmo resultado de **URL/IP Check**, leia a etiqueta de serviço associada ao endereço. Ela descreve a função do IP usado no login suspeito.

Resposta: `v...`

## Tarefa 1, pergunta 3 - Nome do arquivo associado ao hash

Pesquise o SHA-256 informado no alerta em **File Analysis** e copie o nome exibido no resumo do arquivo, incluindo a extensão.

Resposta: `zY9...`

## Tarefa 1, pergunta 4 - Assinatura atribuída pela Microsoft

No resultado do mesmo hash, abra **Vendor Analysis** e localize a linha da Microsoft. Transcreva a assinatura dessa linha, preservando pontuação e maiúsculas.

Resposta: `Tro...`

## Tarefa 1, pergunta 5 - Número de domínios no certificado HTTPS

Em **File Communication Behavior**, abra um domínio contatado pelo arquivo na aba **URL/IP Check**. Expanda **HTTPS Certificate Data** e conte os nomes listados em `subject_alternative_name`.

Resposta: `1...`

## Tarefa 1, pergunta 6 - Condição da regra YARA de kevoreilly

Em **Detections and Reports**, abra a regra YARA atribuída a `kevoreilly` e leia a expressão logo após `condition:` no arquivo da regra.

Resposta: `uin...`

## Tarefa 1, pergunta 7 - Título do relatório de inteligência

Na aba **Reports**, siga o relatório sobre os afiliados do Lumma e copie seu título integral, sem usar o título da regra YARA.

Resposta: `Beh...`

## Tarefa 1, pergunta 8 - Equipe que colaborou com o autor do malware

No relatório sobre os afiliados, procure a seção sobre a colaboração iniciada em 2024. O nome da equipe citado nessa passagem responde à pergunta.

Resposta: `Gho...`

## Tarefa 1, pergunta 9 - Infostealer para Android usado pelo afiliado mexicano

No mesmo relatório, localize a descrição do afiliado sediado no México e leia o nome do malware Android atribuído a ele.

Resposta: `Cra...`

## Tarefa 1, pergunta 10 - Subtécnica MITRE ATT&CK associada ao AnonRDP

Identifique no relatório o aluguel de VPS pelo AnonRDP. Na página ATT&CK **Acquire Infrastructure: Virtual Private Server**, leia o identificador da subtécnica, incluindo os três dígitos após o ponto.

Resposta: `T15...`

Envie as dez respostas na sala e confirme a indicação de conclusão.

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice First Shift](README.md)
