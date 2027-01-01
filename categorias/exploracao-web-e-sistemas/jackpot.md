# Jackpot

- Sala: [TryHackMe - Jackpot](https://tryhackme.com/room/jackpot)
- Categoria: exploração web e sistemas
- Técnicas: enumeração de serviço, análise de binário ELF, enquadramento de mensagens XFS e controle de dispensador simulado.

## Preparação

Inicie somente a **Lab Machine** e use a Kali local conectada à rede do TryHackMe. Substitua o IP abaixo pelo exibido na sala:

```bash
export IP='<IP_DA_LAB>'
nmap -Pn -sV -p 22,8080,9100 "$IP"
curl -s "http://$IP:8080/status" | python3 -m json.tool
```

A interface de manutenção está na porta 8080. O campo `nonce` de `/status` é o código de sessão atual; observe também `monitor_on`, `remaining_notes` e `flag_released`. O serviço TCP da porta 9100 é a ponte com o dispensador. Sua primeira resposta descreve o enquadramento das mensagens; a consulta `GETINFO` ao comando `0x0304` lista os comandos aceitos.

## Tarefa 1, pergunta 1 - What is the flag?

### Obtenção do código de supervisor

Baixe o utilitário apresentado pela própria interface e execute-o sem argumentos para identificar a entrada esperada:

```bash
curl -fsS "http://$IP:8080/jackpot" -o jackpot
chmod +x jackpot
./jackpot
```

O programa recebe o `nonce` de seis dígitos e calcula um código de ativação de oito dígitos. Para reproduzir a análise, abra o ELF no Ghidra, procure as strings `ENBANK` e `activation code: %08u` e siga as referências até a função de cálculo. Ela usa o estado inicial e o multiplicador de FNV-1a de 64 bits: aplica o hash aos bytes do `nonce`, incorpora `ENBANK`, faz um deslocamento XOR de 29 bits a cada byte dessa string e reduz o resultado módulo `100000000`. Compare a implementação com `./jackpot <nonce>` antes de acionar a ponte.

### Comandos da ponte XFS

O [auxiliar XFS](scripts/jackpot_xfs.py) lê o `nonce` atual, abre uma conexão TCP com a porta 9100 e valida a tabela de capacidades. As requisições usam um byte de tipo, quatro bytes de ID de comando em big endian, dois bytes de comprimento e o payload. As respostas têm dois bytes de comprimento seguidos de JSON.

O auxiliar envia `ARM` (`0x04f0`) com o código em ASCII, desativa o monitor de fraude com `SET_MONITOR` (`0x04f1`, payload `0`), esvazia os cassetes por lotes de no máximo 40 notas via `DISPENSE` (`0x0401`) e consulta `GET_FLAG` (`0x04ff`). O comando de estado `0x0301` confirma a quantidade restante depois de cada lote. Desativar o monitor antes dos saques impede que o dispensador seja bloqueado após operações sem identificação de transação.

```bash
python3 scripts/jackpot_xfs.py "$IP"
```

Confira no retorno final `remaining_notes: 0`, `flag_released: true` e a flag entregue por `GET_FLAG`. Envie essa flag à pergunta da sala; o valor pode variar entre instâncias.

Resposta: `THM{n0_...}`

## Arquivos auxiliares

- [jackpot_xfs.py](scripts/jackpot_xfs.py): consulta a instância, calcula o código de supervisor e executa os comandos XFS até recuperar a flag.
