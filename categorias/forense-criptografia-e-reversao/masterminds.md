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

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | leitura | Sem resposta; clique em **Check** |
| - | 1 | Infection 1, IP da vítima | `192...` |
| - | 2 | Infection 1, dois domínios HTTP 404 | `cam...` |
| - | 3 | Infection 1, domínio HTTP e IP de destino | `ww2...` |
| - | 4 | Infection 1, consultas DNS únicas a cab.myfkn.com | `...` |
| - | 5 | Infection 1, URI de bhaktivrind.com | `/cg...` |
| - | 6 | Infection 1, servidor malicioso e executável | `185...` |
| - | 7 | Infection 1, malware | `Emo...` |
| - | 8 | Infection 2, IP da vítima | `192...` |
| - | 9 | Infection 2, IP das conexões POST | `5.1...` |
| - | 10 | Infection 2, número de conexões POST | `...` |
| - | 11 | Infection 2, domínio do binário | `hyp...` |
| - | 12 | Infection 2, URI completa do binário | `/jo...` |
| - | 13 | Infection 2, IP do domínio do binário | `45....` |
| - | 14 | Infection 2, origem e destino do alerta Suricata | `192...` |
| - | 15 | Infection 2, stealer | `Red...` |
| - | 16 | Infection 3, IP da vítima | `192...` |
| - | 17 | Infection 3, três domínios C2 em ordem temporal | `efh...` |
| - | 18 | Infection 3, IPs dos três domínios | `162...` |
| - | 19 | Infection 3, consultas DNS únicas ao primeiro domínio | `...` |
| - | 20 | Infection 3, binários baixados | `...` |
| - | 21 | Infection 3, user-agent | `Moz...` |
| - | 22 | Infection 3, total de conexões DNS | `9...` |
| - | 23 | Infection 3, worm | `Pho...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
