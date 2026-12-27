# Masterminds

Guia da sala [Masterminds](https://tryhackme.com/room/mastermindsxlq). Inicie a Lab Machine e abra os três PCAPs em `/home/ubuntu/Desktop/PCAPs` no Brim. Os arquivos podem ser analisados também na Kali local, se você os tiver copiado do laboratório. A sala pede correlação de DHCP, DNS, HTTP, Suricata e inteligência de ameaças. Não acesse diretamente os domínios nem os IPs encontrados nas capturas.

## Procedimento comum

Analise cada captura separadamente. Comece por DHCP para identificar a máquina cliente e confirme o endereço em HTTP. Em Brim, use consultas como:

```text
_path=="http"
_path=="dns"
_path=="http" status_code==404
_path=="http" method=="POST"
_path=="http" | count() by host | sort -r count
_path=="dns" | count() by query | sort -r count
```

Correlacione `id.orig_h` (cliente), `id.resp_h` (servidor), `host`, `uri`, `status_code`, `response_body_len`, `user_agent` e o horário. Para múltiplos valores nas respostas, separe por vírgula, sem espaços adicionais. Conte eventos com `count()` quando a pergunta pedir conexões; `count() by query` mostra a frequência por nome e pode diferir de uma contagem de nomes únicos.

## Infecção 1

Filtre HTTP com status 404 e anote os dois hosts pedidos. Localize a resposta com `response_body_len==1309` e associe o domínio ao IP de destino. No DNS, procure `cab.myfkn.com`, incluindo a grafia em maiúsculas, e some as consultas pertinentes. Filtre `host=="bhaktivrind.com"` para ler o URI. Nos eventos HTTP, procure o download de `.exe` e registre servidor e nome do arquivo.

Pesquise os domínios recuperados na interface do VirusTotal ou em relatórios públicos, sem enviar os PCAPs nem abrir os domínios maliciosos. A família citada pela inteligência de ameaças responde à última pergunta.

## Infecção 2

Identifique o novo cliente, filtre `method=="POST"` e conte os envios ao IP externo. Procure em HTTP o download de um `.exe` sob domínio `.top`; registre `host`, URI completo e `id.resp_h`. Abra as detecções Suricata e filtre a mensagem `A Network Trojan was detected` para comparar origem e destino com o fluxo HTTP. Pesquise o indicador na [URLhaus](https://urlhaus.abuse.ch/) e anote a família do stealer.

## Infecção 3

Ordene os HTTP GET de executáveis por timestamp. Há três domínios C2 parecidos; mantenha a ordem cronológica e associe cada um ao IP de destino correto. Filtre o primeiro domínio no DNS para a contagem específica e conte os downloads de binários relacionados. Extraia o `user_agent` da requisição de download. Para o total de eventos DNS da captura, use `_path=="dns" | count()`.

Para identificar o worm, pesquise apenas a parte distintiva do primeiro domínio, entre aspas, em mecanismos de busca e relatórios de ameaça. Evite abrir o domínio `.ru` diretamente. Confirme a grafia exigida pelo painel da sala.

Depois de validar 100%, desligue a Lab Machine. O guia preserva o método; IPs, domínios, nomes de malware e respostas completas devem ser extraídos das capturas pelo leitor.

## Evidências por pergunta

### Tarefa 1, pergunta 1 - Leitura

Leia a introdução da sala e prepare as três capturas no Brim. Não há campo textual nesta etapa.

Resposta: sem entrada; clique em **Check**.

### Pergunta 1 - Infecção 1, IP da vítima

Na primeira captura, filtre DHCP para o cliente que recebeu endereço. Confirme esse IP como `id.orig_h` nas primeiras requisições HTTP da cadeia.

Resposta: `192...`

### Pergunta 2 - Infecção 1, dois domínios HTTP 404

Na captura 1, use `_path=="http" status_code==404 | count() by host`. Identifique os dois hosts das respostas 404 e copie ambos na ordem pedida.

Resposta: `cam...`

### Pergunta 3 - Infecção 1, domínio HTTP e IP de destino

Filtre `_path=="http" response_body_len==1309`. Na mesma linha, leia `host` e `id.resp_h` e mantenha essa associação.

Resposta: `ww2...`

### Pergunta 4 - Infecção 1, consultas DNS únicas a cab.myfkn.com

Filtre `_path=="dns" query=="cab.myfkn.com"`, incluindo variação de caixa. Conte as consultas da captura, sem contar respostas como novas consultas.

Resposta: `...`

### Pergunta 5 - Infecção 1, URI de bhaktivrind.com

Aplique `_path=="http" host=="bhaktivrind.com"` e leia o `uri` completo do pedido relevante, inclusive barras.

Resposta: `/cg...`

### Pergunta 6 - Infecção 1, servidor malicioso e executável

Filtre HTTP por `uri` com `.exe` na infecção 1. Na requisição de download, leia `id.resp_h` e o basename do `uri`; envie o par em ordem.

Resposta: `185...`

### Pergunta 7 - Infecção 1, malware

Pesquise os domínios de download em inteligência de ameaças pública sem acessá-los diretamente. Correlacione campanha, data e nome do executável para identificar a família.

Resposta: `Emo...`

### Pergunta 8 - Infecção 2, IP da vítima

Na segunda captura, use DHCP e confirme o endereço em `id.orig_h` dos POSTs e downloads suspeitos.

Resposta: `192...`

### Pergunta 9 - Infecção 2, IP das conexões POST

Filtre `_path=="http" method=="POST"`. Agrupe por `id.resp_h` e identifique o destino externo repetido da vítima.

Resposta: `5.1...`

### Pergunta 10 - Infecção 2, número de conexões POST

Com o IP de destino isolado, execute `_path=="http" method=="POST" id.resp_h==<IP> | count()`. Use o total de conexões correspondente.

Resposta: `...`

### Pergunta 11 - Infecção 2, domínio do binário

Filtre downloads HTTP de `.exe` sob domínio `.top`. No evento de download, leia `host`.

Resposta: `hyp...`

### Pergunta 12 - Infecção 2, URI completa do binário

No mesmo evento HTTP de `.exe`, copie o `uri` integral, preservando diretórios e extensão.

Resposta: `/jo...`

### Pergunta 13 - Infecção 2, IP do domínio do binário

Na linha do download, leia `id.resp_h` e confirme a resolução DNS do `host` para evitar um IP de outro fluxo.

Resposta: `45....`

### Pergunta 14 - Infecção 2, origem e destino do alerta Suricata

Filtre a mensagem Suricata `A Network Trojan was detected`. No alerta alinhado ao download, leia os endereços de origem e destino nessa ordem.

Resposta: `192...`

### Pergunta 15 - Infecção 2, stealer

Pesquise o indicador do download na URLhaus e compare URL, hash ou domínio com a captura. Leia a família do stealer na classificação do registro.

Resposta: `Red...`

### Pergunta 16 - Infecção 3, IP da vítima

Na terceira captura, examine DHCP e valide o cliente como `id.orig_h` dos downloads HTTP de executáveis.

Resposta: `192...`

### Pergunta 17 - Infecção 3, três domínios C2 em ordem temporal

Ordene os HTTP GET de executáveis por timestamp. Leia `host` dos três C2 semelhantes e preserve a ordem cronológica.

Resposta: `efh...`

### Pergunta 18 - Infecção 3, IPs dos três domínios

Para cada domínio anterior, leia `id.resp_h` no respectivo fluxo HTTP e confira DNS. Envie os três IPs na mesma ordem dos domínios.

Resposta: `162...`

### Pergunta 19 - Infecção 3, consultas DNS únicas ao primeiro domínio

Filtre `_path=="dns" query=="<PRIMEIRO_DOMINIO>"` e conte as consultas do primeiro domínio, sem somar os outros dois.

Resposta: `...`

### Pergunta 20 - Infecção 3, binários baixados

Na terceira captura, filtre HTTP GET cujos `uri` terminam em executável e conte as transferências relacionadas à mesma cadeia; não conte respostas sem download.

Resposta: `...`

### Pergunta 21 - Infecção 3, user-agent

Abra a requisição HTTP do download do binário e leia `user_agent` completo, incluindo versão, parênteses e espaços.

Resposta: `Moz...`

### Pergunta 22 - Infecção 3, total de conexões DNS

Execute `_path=="dns" | count()` sobre a terceira captura inteira. Use a contagem de eventos, não o número de nomes distintos.

Resposta: `9...`

### Pergunta 23 - Infecção 3, worm

Pesquise a parte distintiva do primeiro domínio entre aspas em relatórios de ameaças. Relacione o domínio e os executáveis ao nome da família do worm.

Resposta: `Pho...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; as consultas estão no próprio texto.