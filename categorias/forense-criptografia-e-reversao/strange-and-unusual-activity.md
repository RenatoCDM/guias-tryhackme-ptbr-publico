# Strange & Unusual Activity

- Sala: [TryHackMe - Strange & Unusual Activity](https://tryhackme.com/room/strangeunusualactivity)
- Categoria: forense, criptografia e engenharia reversa
- Técnicas: investigação de DNS e conexões Zeek, análise de beacon, correlação de origem e destino, identificação de exfiltração.

## Preparação

Inicie somente a **Lab Machine**. A interface Kibana fica em `http://<IP_DA_LAB>:5601`; a AttackBox não é necessária. Abra **Discover**, escolha o data view `zeek-*` e ajuste o intervalo absoluto para cobrir **7 de outubro de 2025 inteiro em UTC**. Use o fuso UTC na visualização ou amplie as bordas do intervalo caso o navegador exiba os horários em outro fuso. Confira a contagem depois de aplicar cada filtro; um intervalo incompleto descarta callbacks legítimos da captura.

## Tarefa 1, pergunta 1 - What is the domain name used by the command-and-control (C2) server?

Comece pelos eventos DNS de `zeek-dns`. Em Discover, examine os valores mais comuns de `query` e compare os nomes observados. Um domínio que imita um serviço de métricas aparece repetidamente ao lado de domínios conhecidos. Filtre-o com `query: "<DOMINIO_SUSPEITO>"` e abra alguns eventos para confirmar que pertencem à mesma estação e retornam o mesmo destino em `answers`. Informe somente o domínio, sem esquema ou porta.

Resposta: `edg...`

## Tarefa 1, pergunta 2 - What is the callback interval, in seconds, between the compromised host and the C2 server?

Mantenha o filtro do domínio em `zeek-dns` e ordene os eventos por `@timestamp` em ordem crescente. Subtraia o horário de eventos consecutivos. Os intervalos oscilam devido a jitter, mas se agrupam em torno de cinco minutos; converta esse período para segundos. Não escolha um único intervalo atípico como resposta.

Resposta: `3...`

## Tarefa 1, pergunta 3 - What is the IP address of the compromised host?

Nos eventos DNS filtrados para o domínio C2, examine `id.orig_h`, que é o endereço de origem. Confira que a mesma estação aparece nos callbacks e pertence à rede `10.10.14.0/24` mencionada na sala. Use o IP de origem, não o resolvedor DNS em `id.resp_h`.

Resposta: `10....`

## Tarefa 1, pergunta 4 - How many check-ins (callbacks) did the compromised host make to the C2 domain over the capture window?

Filtre `zeek-dns` pelo domínio e pelo IP de origem da pergunta anterior. Conte todos os registros correspondentes no intervalo completo da captura. Se a contagem ficar menor, revise as bordas do seletor de tempo em UTC e atualize a pesquisa. O número solicitado é o de consultas ou check-ins, não uma soma de bytes.

Resposta: `2...`

## Tarefa 1, pergunta 5 - How many bytes of data were exfiltrated in the single largest outbound transfer to the C2 server?

Abra um evento DNS do domínio suspeito e leia `answers` para obter o IP do servidor C2. Mude para os eventos `zeek-conn` e filtre a estação comprometida como origem e o IP do C2 como destino. Em KQL, a estrutura é:

```text
_index: "zeek-conn" and id.orig_h: "<IP_DA_ESTACAO>" and id.resp_h: "<IP_DO_C2>"
```

Adicione `orig_bytes` como coluna e ordene do maior para o menor. Esse campo mede os bytes enviados pelo originador da conexão; `resp_bytes` mede o sentido contrário. Informe o maior valor de **uma única conexão**, sem separadores de milhar.

Resposta: `540...`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice de forense, criptografia e engenharia reversa](README.md)
