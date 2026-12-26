# Sequel Dump - guia de resolução

Sala: [Sequel Dump](https://tryhackme.com/room/hfb1sequeldump) · Tipo: Challenge · Dificuldade: Hard

O artefato `challenge.pcapng` registra requisições de SQL injection booleana e as respostas do servidor. É possível resolver a sala na Kali local com TShark, sem AttackBox. Obtenha a captura disponibilizada na tarefa ou na Lab Machine; se estiver na máquina do laboratório, copie somente esse arquivo para a Kali e encerre a máquina após terminar.

## 1. Reconhecer o canal booleano

```bash
file challenge.pcapng
tshark -r challenge.pcapng -Y 'http.request.uri' \
  -T fields -e frame.number -e http.request.uri | head
tshark -r challenge.pcapng -Y 'http.response && http.request_in' \
  -T fields -e http.request_in -e frame.len | head
```

As URLs contêm comparações do tipo `ORD(MID((SELECT ... LIMIT linha,1),posição,1))>valor`. A ferramenta que produziu o tráfego usou busca binária para descobrir cada caractere. O campo `http.request_in` da resposta aponta para o frame da requisição correspondente. Há dois grupos de tamanhos de resposta: um quando a condição SQL é verdadeira e outro quando é falsa.

## 2. Reconstituir o texto

O [script de reconstrução](scripts/sequel_dump_recover.py) extrai frame/URI e frame/tamanho com TShark, associa cada resposta à sua pergunta, separa os testes por campo, linha e posição, e calcula o caractere a partir da maior comparação verdadeira `ASCII > N`. Ele mostra os tamanhos mais comuns para conferir o limiar. No artefato documentado, 300 bytes separa os dois grupos:

```bash
python3 scripts/sequel_dump_recover.py challenge.pcapng
# Se os tamanhos da sua captura forem diferentes:
python3 scripts/sequel_dump_recover.py challenge.pcapng --threshold <LIMIAR>
```

Leia as linhas reconstruídas e localize a flag. Se uma posição aparecer como `?`, verifique os frames daquela linha no Wireshark e ajuste o limiar conforme a distribuição impressa pelo script. O valor da resposta fica apenas no repositório privado.

Resposta mascarada: `THM{r3t...}`

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | What is the flag? | `THM{r3t...}` |

## Arquivos auxiliares

| Arquivo | Finalidade |
| --- | --- |
| [sequel_dump_recover.py](scripts/sequel_dump_recover.py) | Correlaciona requisições e respostas HTTP da captura e reconstrói os caracteres exfiltrados. |
