# Carnage

Guia da sala [Carnage](https://tryhackme.com/room/c2carnage). O objetivo é reconstruir uma cadeia de infecção usando o arquivo `carnage.pcap`, em `Desktop/Analysis` da Lab Machine. Analise o tráfego com Wireshark ou copie o PCAP para a Kali local e use `tshark`. Não abra os domínios nem os IPs encontrados: eles pertencem a uma captura de atividade maliciosa. Este guia mostra o caminho de análise sem fornecer as respostas prontas.

## Preparação

1. Inicie a Lab Machine e abra `carnage.pcap` no Wireshark.
2. Em **View → Time Display Format**, selecione **UTC Date and Time of Day**. Essa configuração evita diferenças de fuso nas duas perguntas de horário.
3. Veja **Statistics → Protocol Hierarchy** e **Statistics → Conversations** para identificar os protocolos e os pares de IP predominantes.

## Entrega do arquivo malicioso

Use o filtro `http.request.method == "GET"`. A primeira requisição ao servidor malicioso revela o horário, o nome do ZIP no caminho da URL e o domínio no campo `Host`. Selecione o fluxo e use **Follow → HTTP Stream**. No corpo da resposta, procure a assinatura `PK` do ZIP e o nome do documento Office contido nele; não é necessário salvar ou executar o arquivo.

No cabeçalho da resposta HTTP, compare `Server` e `X-Powered-By`. A pergunta sobre a versão espera o valor completo do segundo campo, inclusive o prefixo do produto. Confirme que você está olhando a resposta do download, não uma resposta de outro servidor.

## Domínios, TLS e C2

Restrinja o período aos segundos imediatamente após o download e examine consultas DNS e mensagens **TLS Client Hello**:

```text
dns && frame.time >= "2021-09-24 16:45:11" && frame.time <= "2021-09-24 16:45:30"
tls.handshake.type == 1 && frame.time >= "2021-09-24 16:45:11" && frame.time <= "2021-09-24 16:45:30"
```

Agrupe os três domínios de download na ordem pedida. Abra o certificado apresentado pelo primeiro domínio e leia o emissor (**Issuer**) para identificar a autoridade certificadora; a resposta pede apenas o nome da organização.

Filtre `http.request.method == "GET"` e examine **Statistics → Conversations → IPv4**. Compare os destinos externos que recebem tráfego repetido, depois confira os IPs candidatos na aba **Community** do VirusTotal, conforme a tarefa. Para cada servidor Cobalt Strike confirmado, use `dns.a == <IP>` ou as relações históricas do VirusTotal para associar o domínio. No primeiro fluxo, leia também o cabeçalho HTTP `Host`: ele pode apontar para um nome de cobertura diferente do domínio associado ao IP.

## Tráfego após a infecção

Filtre `http.request.method == "POST"` e siga o primeiro fluxo suspeito. Anote o domínio do `Host`, os primeiros onze caracteres enviados pelo cliente e o tamanho do primeiro pacote na coluna **Length** do Wireshark. Leia o cabeçalho `Server` da resposta por inteiro, mantendo espaços, parênteses e a grafia exata das versões.

Para achar a consulta à API de IP público, procure DNS do host da vítima que contenha `api`:

```text
dns && frame contains "api"
```

Identifique o serviço de verificação de IP pela consulta e copie o horário UTC do pacote DNS. Por fim, filtre `smtp.req.parameter contains "FROM"` para localizar o primeiro remetente `MAIL FROM`; filtre `smtp` isoladamente e leia a contagem de pacotes exibida pelo Wireshark.

Envie cada resultado na ordem da sala, respeitando um intervalo de alguns segundos entre submissões para evitar o limite de velocidade. Confira **Correct Answer** em todas as perguntas e a conclusão em 100%. Encerre a Lab Machine ao terminar.

## Perguntas por fluxo

### Tarefa 1, pergunta 1 - Leitura do cenário

Leia o cenário e prepare o PCAP no Wireshark. Esta etapa só exige confirmar a leitura.

Resposta: sem entrada; clique em **Check**.

### Tarefa 2, pergunta 1 - Primeiro HTTP para IP malicioso

Filtre `http.request.method == "GET"` e encontre a primeira requisição ao servidor que entrega o ZIP. Com o formato de hora **UTC Date and Time of Day**, copie o timestamp do pacote.

Resposta: `202...`

### Tarefa 2, pergunta 2 - Arquivo ZIP

Na mesma requisição GET, leia o basename do caminho em `Request URI`. Preserve a extensão `.zip`.

Resposta: `doc...`

### Tarefa 2, pergunta 3 - Domínio do ZIP

Ainda nessa requisição, expanda o cabeçalho HTTP `Host`. Copie o domínio que serviu o ZIP, separando-o do endereço IP de destino.

Resposta: `att...`

### Tarefa 2, pergunta 4 - Arquivo dentro do ZIP

Siga **Follow → HTTP Stream** para a resposta do download. Identifique a assinatura ZIP `PK` e liste o conteúdo exportado de forma segura, sem executar o documento; copie o nome do documento Office interno.

Resposta: `cha...`

### Tarefa 2, pergunta 5 - Servidor web

Na resposta HTTP do mesmo download, abra os cabeçalhos e leia `Server`. Não use o cabeçalho de outro fluxo posterior.

Resposta: `Lit...`

### Tarefa 2, pergunta 6 - Versão exibida

Ainda na resposta do ZIP, leia `X-Powered-By` por inteiro, inclusive o prefixo do produto e a versão.

Resposta: `PHP...`

### Tarefa 2, pergunta 7 - Três domínios de download

Restrinja DNS e TLS Client Hello aos segundos após o ZIP. Anote os três nomes que oferecem os estágios seguintes e envie na ordem pedida pela sala, confirmando consultas e SNI.

Resposta: `fin...`

### Tarefa 2, pergunta 8 - Autoridade certificadora

Abra o certificado TLS do primeiro domínio de download. Em **Issuer**, leia a organização da autoridade certificadora, sem copiar a cadeia completa do DN.

Resposta: `GoD...`

### Tarefa 2, pergunta 9 - IPs Cobalt Strike, em ordem

Em **Statistics → Conversations → IPv4**, isole destinos externos com tráfego repetido. Confira os IPs candidatos na aba Community do VirusTotal, conforme a tarefa, e registre os servidores confirmados na ordem exigida.

Resposta: `185...`

### Tarefa 2, pergunta 10 - Cabeçalho Host do primeiro IP

Filtre o primeiro IP C2 e abra seu primeiro fluxo HTTP. O campo `Host` da requisição pode mostrar nome de cobertura diferente do domínio associado ao IP; copie somente esse cabeçalho.

Resposta: `ocs...`

### Tarefa 2, pergunta 11 - Domínio do primeiro IP

Filtre `dns.a == <PRIMEIRO_IP>` no PCAP e relacione a resolução ao servidor. Se não houver resposta local, consulte a relação histórica na aba Community do VirusTotal e valide pelo horário do tráfego.

Resposta: `sur...`

### Tarefa 2, pergunta 12 - Domínio do segundo IP

Repita a correlação DNS/`dns.a` ou relação histórica para o segundo IP C2 confirmado, sem reutilizar o `Host` do primeiro.

Resposta: `sec...`

### Tarefa 2, pergunta 13 - Domínio do tráfego pós infecção

Filtre `http.request.method == "POST"` após o download e siga o primeiro fluxo suspeito. Leia o domínio do cabeçalho `Host`.

Resposta: `mal...`

### Tarefa 2, pergunta 14 - Primeiros onze caracteres enviados

No mesmo POST, abra **Follow → HTTP Stream** e selecione os dados enviados pelo cliente. Conte os onze primeiros caracteres do corpo, incluindo maiúsculas e símbolos.

Resposta: `zLI...`

### Tarefa 2, pergunta 15 - Comprimento do primeiro pacote C2

Volte à primeira linha do fluxo C2 no Wireshark. Leia **Length** do primeiro pacote pertinente; não use tamanho do corpo HTTP.

Resposta: `2...`

### Tarefa 2, pergunta 16 - Cabeçalho Server

Na resposta desse POST, leia o `Server` completo, mantendo espaços, parênteses e números de versão.

Resposta: `Apa...`

### Tarefa 2, pergunta 17 - DNS da consulta de IP

Filtre `dns && frame contains "api"` e encontre a consulta da vítima para um serviço de verificação de IP público. Copie o timestamp UTC desse pacote DNS.

Resposta: `202...`

### Tarefa 2, pergunta 18 - Domínio da consulta DNS

No pacote da pergunta anterior, expanda **Queries** e leia o nome solicitado, sem a URL ou o IP resolvido.

Resposta: `api...`

### Tarefa 2, pergunta 19 - Primeiro endereço MAIL FROM

Filtre `smtp.req.parameter contains "FROM"` e abra o primeiro comando `MAIL FROM`. Copie o endereço do remetente, sem os delimitadores do protocolo.

Resposta: `far...`

### Tarefa 2, pergunta 20 - Pacotes SMTP

Aplique o filtro `smtp` sozinho e leia a contagem **Displayed** na barra de estado do Wireshark. Não conte apenas pacotes com `MAIL FROM`.

Resposta: `1...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os filtros estão no próprio texto.