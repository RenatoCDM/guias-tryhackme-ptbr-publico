# The Crown Jewel

Guia da sala [The Crown Jewel](https://tryhackme.com/room/thecrownjewel). A investigação combina o PCAP da máquina do laboratório com os eventos do Splunk.

## Preparação: delimitar o incidente

Inicie apenas a **Lab Machine**. O PCAP fica em `Desktop/network_traffic/challenge.pcap` na máquina do desafio. No Splunk, comece pelos alertas de IDS e ordene os eventos no tempo:

```spl
index=network_logs log_type=ids
| table _time src_ip dest_ip dest_port signature
| sort _time
```

Identifique o endereço interno envolvido e a conexão de saída recorrente. Confira os nomes reais dos campos em um evento expandido; se diferirem dos usados acima, ajuste o `table`.

### Inspecionar ARP e HTTP no PCAP

No Wireshark, filtre `arp`. Compare os endereços MAC que anunciam o IP do gateway. Um mesmo endereço IP anunciado por um MAC inesperado indica a falsificação. Restrinja aos anúncios desse IP e conte os pacotes correspondentes para a pergunta sobre o volume.

Filtre `http.request` e examine os pedidos à instância Jira. O cabeçalho `User-Agent` denuncia o cliente incomum. Para encontrar a exposição de credenciais, filtre `http.request.method == "POST"`, abra o fluxo HTTP e leia o corpo enviado; registre a sequência exata de parâmetros, sem alterar sua ordem.

### Confirmar a exfiltração

No Splunk, examine os eventos DNS:

```spl
index=network_logs log_type=dns
| table _time src_ip query
| sort _time
```

Procure consultas repetidas para um domínio externo suspeito. A codificação de dados em subdomínios, associada ao volume de consultas, ajuda a identificar o protocolo de exfiltração. Cruze o horário com os eventos de rede antes de responder.

## Tarefa 1, pergunta 1 - From which internal IP did the suspicious connection originate?

Na busca de alertas `index=network_logs log_type=ids`, identifique o evento de saída suspeita e leia `src_ip`. Confirme que esse IP pertence à rede interna do incidente.

Resposta: `10....`

## Tarefa 1, pergunta 2 - What outbound connection was detected as a C2 channel?

No mesmo evento de IDS, leia `dest_ip` e `dest_port` da conexão recorrente para fora da rede. Preserve o formato IP e porta solicitado na pergunta.

Resposta: `1.1...`

## Tarefa 1, pergunta 3 - Which MAC address is impersonating the gateway 10.10.10.1?

No PCAP, filtre `arp.src.proto_ipv4 == 10.10.10.1` no Wireshark. Compare `arp.src.hw_mac` com o MAC legítimo do gateway e copie o endereço que anuncia o IP sem pertencer a ele.

Resposta: `00:...`

## Tarefa 1, pergunta 4 - What is the non-standard User-Agent hitting the Jira instance?

Filtre `http.request` no PCAP, selecione as requisições ao Jira e leia o cabeçalho `User-Agent` do cliente incomum. Não use o agente dos pedidos normais do navegador.

Resposta: `CVE...`

## Tarefa 1, pergunta 5 - How many ARP spoofing attacks were observed in the PCAP?

Restrinja o filtro ARP aos anúncios do IP `10.10.10.1` feitos pelo MAC impostor da pergunta 3. Conte os quadros correspondentes no Wireshark; a resposta é um número de dois caracteres.

Resposta: `9...`

## Tarefa 1, pergunta 6 - What's the payload containing the plaintext creds found in the POST request?

Filtre `http.request.method == "POST"` no PCAP, abra o fluxo da requisição suspeita ao Jira e leia o corpo do formulário. Transcreva a sequência completa dos parâmetros com credenciais em texto claro, na ordem observada.

Resposta: `use...`

## Tarefa 1, pergunta 7 - What domain, owned by the attacker, was used for data exfiltration?

Nos eventos `index=network_logs log_type=dns`, agrupe as consultas repetidas e retire os subdomínios que transportam dados. O domínio base externo que se repete é o destino pedido.

Resposta: `exf...`

## Tarefa 1, pergunta 8 - After examining the logs, which protocol was used for data exfiltration?

Correlacione as consultas DNS volumosas da pergunta 7 com o horário do tráfego do PCAP. Identifique o protocolo usado para transmitir dados nos subdomínios.

Resposta: `D...`

Envie cada resposta na sala e confirme **Correct Answer**. Termine a Lab Machine após completar a tarefa.

Referência complementar: [análise de 0xOG](https://systemweakness.com/first-shift-ctf-the-crown-jewel-tryhackme-28ff7e185f5d).

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice First Shift](README.md)
