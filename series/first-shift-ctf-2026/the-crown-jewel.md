# The Crown Jewel

Guia da sala [The Crown Jewel](https://tryhackme.com/room/thecrownjewel). A investigação combina o PCAP da máquina do laboratório com os eventos do Splunk.

## 1. Delimitar o incidente

Inicie apenas a **Lab Machine**. O PCAP fica em `Desktop/network_traffic/challenge.pcap` na máquina do desafio. No Splunk, comece pelos alertas de IDS e ordene os eventos no tempo:

```spl
index=network_logs log_type=ids
| table _time src_ip dest_ip dest_port signature
| sort _time
```

Identifique o endereço interno envolvido e a conexão de saída recorrente. Confira os nomes reais dos campos em um evento expandido; se diferirem dos usados acima, ajuste o `table`.

## 2. Inspecionar ARP e HTTP no PCAP

No Wireshark, filtre `arp`. Compare os endereços MAC que anunciam o IP do gateway. Um mesmo endereço IP anunciado por um MAC inesperado indica a falsificação. Restrinja aos anúncios desse IP e conte os pacotes correspondentes para a pergunta sobre o volume.

Filtre `http.request` e examine os pedidos à instância Jira. O cabeçalho `User-Agent` denuncia o cliente incomum. Para encontrar a exposição de credenciais, filtre `http.request.method == "POST"`, abra o fluxo HTTP e leia o corpo enviado; registre a sequência exata de parâmetros, sem alterar sua ordem.

## 3. Confirmar a exfiltração

No Splunk, examine os eventos DNS:

```spl
index=network_logs log_type=dns
| table _time src_ip query
| sort _time
```

Procure consultas repetidas para um domínio externo suspeito. A codificação de dados em subdomínios, associada ao volume de consultas, ajuda a identificar o protocolo de exfiltração. Cruze o horário com os eventos de rede antes de responder.

Envie cada resposta na sala e confirme **Correct Answer**. Termine a Lab Machine após completar a tarefa.

Referência complementar: [análise de 0xOG](https://systemweakness.com/first-shift-ctf-the-crown-jewel-tryhackme-28ff7e185f5d).

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | From which internal IP did the suspicious connection originate? | `10....` |
| 1 | 2 | What outbound connection was detected as a C2 channel? | `1.1...` |
| 1 | 3 | Which MAC address is impersonating the gateway 10.10.10.1? | `00:...` |
| 1 | 4 | What is the non-standard User-Agent hitting the Jira instance? | `CVE...` |
| 1 | 5 | How many ARP spoofing attacks were observed in the PCAP? | `9...` |
| 1 | 6 | What's the payload containing the plaintext creds found in the POST request? | `use...` |
| 1 | 7 | What domain, owned by the attacker, was used for data exfiltration? | `exf...` |
| 1 | 8 | After examining the logs, which protocol was used for data exfiltration? | `D...` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice First Shift](README.md)
