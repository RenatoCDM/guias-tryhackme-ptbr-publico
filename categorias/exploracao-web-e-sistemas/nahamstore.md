# NahamStore

Guia da sala [NahamStore](https://tryhackme.com/room/nahamstore). Inicie somente a Lab Machine e use a Kali local conectada à VPN. A sala reúne falhas independentes de uma loja; as respostas e flags completas não são publicadas aqui.

## Preparação e reconhecimento

Associe `<IP>` a `nahamstore.thm` na Kali. Faça a enumeração de portas e diretórios, e teste subdomínios com o cabeçalho `Host`. Os hosts `shop`, `marketing`, `stock` e `nahamstore-2020-dev` são úteis; ao descobrir nomes terminados em `.com`, use `.thm` para o laboratório.

```bash
nmap -Pn -sT -sV -p22,80,8000 <IP>
curl -H 'Host: stock.nahamstore.thm' http://<IP>/?xml
curl -H 'Host: nahamstore-2020-dev.nahamstore.thm' 'http://<IP>/api/customers/?customer_id=<ID>'
```

No ambiente de desenvolvimento, varie `customer_id` e leia o campo `ssn` do registro solicitado. A porta 8000 expõe um painel administrativo da página de marketing; examine o efeito de editar uma página para a parte de execução de código.

## XSS e redirecionamentos

Teste os contextos antes de montar os payloads. No HTML da página de marketing, da busca, do produto e da devolução, identifique os parâmetros e elementos em que a entrada reaparece. Anote os nomes pedidos na sala antes de montar o payload. Feche o contexto correspondente e insira um marcador benigno, como `alert(1)`. Na página do pedido, confira qual cabeçalho da requisição de compra reaparece no HTML e pode produzir XSS armazenado. Examine também o título H1 da página de erro.

Para redirecionamentos, teste os parâmetros encontrados no formulário e no fluxo de endereços da conta. Inspecione o cabeçalho `Location` sem seguir a resposta automaticamente:

```bash
curl -i -H 'Host: nahamstore.thm' 'http://<IP>/?r=https://example.org'
```

## CSRF e IDOR

Compare os formulários de `/account/settings/email` e `/account/settings/password`. O primeiro inclui um campo de proteção cuja remoção ainda deixa a solicitação passar; a proteção de outro formulário usa apenas codificação Base64. Anote o URL da ação sem proteção, o nome do campo removível e a codificação observada.

O parâmetro `address_id` enviado a `/basket` aceita identificadores de outras contas. Varie o número até encontrar o endereço em Nova York e leia a primeira linha. Para pedidos, o PDF é gerado por `POST /pdf-generator` com `what=order&id=<ID>`; teste o identificador de outro pedido e a combinação com `user_id` para verificar a falha de autorização. Extraia data e hora do PDF.

## LFI, SSRF e XXE

`/product/picture/?file=` filtra sequências simples de `../`. A variante `....//` passa pelo filtro e alcança `/lfi/flag.txt` quando repetida até a raiz. Teste primeiro um arquivo de prova, depois a flag.

`POST /stockcheck` recebe `product_id` e `server`. O servidor esperado pode ser posto antes de `@`, enquanto o host real vem depois: `stock.nahamstore.thm@internal-api.nahamstore.thm`. Descubra o caminho `/orders/<ID>` da API interna e leia o campo do cartão do cliente indicado na pergunta. Requisições SSRF podem demorar; aumente o timeout e confirme a resposta do servidor antes de usar o resultado.

O host `stock` aceita XML em `POST /product/1?xml`. Uma entidade externa em `X-Token` pode ler `/flag.txt`:

```xml
<?xml version="1.0"?>
<!DOCTYPE data [<!ENTITY proof SYSTEM "file:///flag.txt">]>
<data><X-Token>&proof;</X-Token></data>
```

A segunda XXE é cega no envio de planilha XLSX por `/staff`. Abra o arquivo como ZIP, edite `xl/workbook.xml` para carregar uma DTD externa e faça a DTD exfiltrar `/flag.txt` por HTTP, de preferência codificado em Base64. Registre a requisição recebida por um servidor temporário na Kali e decodifique o valor. Não inclua a flag no arquivo de guia.

## RCE e SQLi

O painel administrativo na porta 8000 edita a página de marketing. Um pequeno trecho PHP de teste confirma execução; leia `/flag.txt` no próprio host do painel. Outra execução ocorre por injeção de comando no `id` de `POST /pdf-generator`. Use um comando inofensivo para confirmar, depois leia a segunda flag no host que processa PDFs.

`/product?id=` concatena o ID em SQL. Determine o número de colunas com `ORDER BY`, identifique a coluna exibida por `UNION SELECT` e consulte `sqli_one.flag` no banco `nahamstore`. O campo `order_number` de `POST /returns` tem uma SQLi cega: compare condições verdadeiras e falsas, ou grave uma requisição válida para `sqlmap -r`, limitando a extração à tabela `sqli_two` e coluna `flag`.

Confira as respostas de todas as tarefas até 100%, desligue a Lab Machine e remova arquivos XLSX, DTDs e capturas temporários.

## Resolução por pergunta

### Tarefa 2, pergunta 1 - Entendeu a configuração

Leia as instruções da tarefa de preparação, conecte a Kali à VPN e valide que `nahamstore.thm` resolve para o IP da Lab Machine. Digite a frase de confirmação solicitada pela sala.

Resposta: `I u...`

### Tarefa 3, pergunta 1 - SSN de Jimmy Jones

Varie `customer_id` no endpoint `/api/customers/` do host de desenvolvimento. Identifique o registro cujo nome é Jimmy Jones e copie seu campo `ssn`.

Resposta: `521...`

### Tarefa 4, pergunta 1 - URL vulnerável a XSS

Teste a página de marketing com um marcador benigno e observe no HTML onde ele reaparece sem escape. Copie a URL completa da página vulnerável no formato pedido.

Resposta: `htt...`

### Tarefa 4, pergunta 2 - Cabeçalho para XSS persistente

Envie um pedido e compare o HTML exibido depois. Identifique qual cabeçalho da requisição de compra foi salvo e reaparece sem escape.

Resposta: `Use...`

### Tarefa 4, pergunta 3 - Tag HTML na página do produto

No código-fonte do produto, localize a tag em que o valor controlado aparece sem escape. Confirme com um marcador e copie somente o nome da tag.

Resposta: `tit...`

### Tarefa 4, pergunta 4 - Variável JavaScript

Inspecione o JavaScript da busca e procure a variável que recebe o parâmetro refletido. Compare com a resposta a um marcador antes de anotar seu nome.

Resposta: `sea...`

### Tarefa 4, pergunta 5 - Parâmetro oculto da página inicial

Leia o HTML e os scripts da página inicial para achar o parâmetro de query não exposto pelo formulário visível. Teste um marcador nele e copie seu nome.

Resposta: `...`

### Tarefa 4, pergunta 6 - Tag HTML na página de devoluções

Envie uma entrada de teste pelo formulário de devolução e veja em qual elemento HTML ela reaparece. Copie o nome da tag vulnerável.

Resposta: `tex...`

### Tarefa 4, pergunta 7 - Valor da tag H1

Abra a página de erro gerada por um caminho inválido e inspecione a tag `<h1>`. Copie o texto exibido nela.

Resposta: `Pag...`

### Tarefa 4, pergunta 8 - Outro parâmetro oculto

Examine as requisições e os links do fluxo de devolução ou produto em busca de outro parâmetro não mostrado no formulário. Envie um marcador para confirmar seu reflexo.

Resposta: `dis...`

### Tarefa 5, pergunta 1 - Primeiro parâmetro de open redirect

No formulário da página inicial, varie os parâmetros de destino e consulte o cabeçalho `Location` com `curl -i`, sem `-L`. Copie o nome do primeiro parâmetro que controla o redirecionamento.

Resposta: `...`

### Tarefa 5, pergunta 2 - Segundo parâmetro de open redirect

Repita o teste no fluxo de endereços da conta e identifique o outro parâmetro que controla `Location`. Confirme com um destino de teste antes de registrar seu nome.

Resposta: `red...`

### Tarefa 6, pergunta 1 - URL sem proteção CSRF

Compare as ações de `/account/settings/email` e `/account/settings/password`. Envie a requisição de alteração sem token e copie a URL completa da ação que ainda aceita o pedido.

Resposta: `htt...`

### Tarefa 6, pergunta 2 - Campo removível para contornar CSRF

No formulário de `/account/settings/email`, remova um campo de cada vez e observe qual ausência não bloqueia a operação. Copie o nome exato do campo removível.

Resposta: `csr...`

### Tarefa 6, pergunta 3 - Codificação usada

Examine o token do outro formulário e decodifique-o localmente para reconhecer a transformação aplicada. Anote o nome da codificação, não o token específico.

Resposta: `bas...`

### Tarefa 7, pergunta 1 - Primeira linha do endereço

No POST para `/basket`, varie `address_id` até encontrar o endereço de Nova York. Copie apenas sua primeira linha, conforme exibida no pedido.

Resposta: `160...`

### Tarefa 7, pergunta 2 - Data e hora da ordem 3

Gere o PDF com `POST /pdf-generator`, `what=order` e o ID solicitado. Leia no documento a data e hora do pedido, preservando o formato da sala.

Resposta: `22/...`

### Tarefa 8, pergunta 1 - Flag LFI

Teste o parâmetro `file` de `/product/picture/` com a variante `....//` repetida até alcançar a raiz. Confirme a leitura de um arquivo de prova, depois leia `/lfi/flag.txt`.

Resposta: `{7e...`

### Tarefa 9, pergunta 1 - Cartão de Jimmy Jones

No SSRF de `POST /stockcheck`, coloque o host esperado antes de `@` e `internal-api.nahamstore.thm` depois. Acesse `/orders/<ID>` e copie o campo de cartão do cliente Jimmy Jones.

Resposta: `519...`

### Tarefa 10, pergunta 1 - Flag XXE

Envie o XML de prova a `POST /product/1?xml` no host `stock`, com a entidade externa em `X-Token`. Leia a resposta que contém o conteúdo de `/flag.txt`.

Resposta: `{9f...`

### Tarefa 10, pergunta 2 - Flag Blind XXE

Abra a planilha XLSX como ZIP, edite `xl/workbook.xml` para chamar uma DTD externa e registre na Kali a requisição que exfiltra `/flag.txt`. Decodifique o Base64 recebido e copie a flag.

Resposta: `{d6...`

### Tarefa 11, pergunta 1 - Primeira flag RCE

No painel da porta 8000, edite a página de marketing com um PHP de teste, confirme execução com `id` e leia `/flag.txt` nesse host.

Resposta: `{b4...`

### Tarefa 11, pergunta 2 - Segunda flag RCE

Teste a injeção no campo `id` de `POST /pdf-generator` com um comando inofensivo. Após confirmar a execução, leia a flag do host que processa PDFs.

Resposta: `{93...`

### Tarefa 12, pergunta 1 - Primeira flag SQLi

Em `/product?id=`, descubra o número de colunas com `ORDER BY`, encontre a coluna exibida por `UNION SELECT` e consulte `nahamstore.sqli_one.flag`.

Resposta: `{d8...`

### Tarefa 12, pergunta 2 - Segunda flag SQLi (blind)

No POST `/returns`, compare condições verdadeiras e falsas em `order_number`, ou use `sqlmap -r` com uma requisição válida. Limite a extração a `sqli_two.flag` e copie o valor obtido.

Resposta: `{21...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
