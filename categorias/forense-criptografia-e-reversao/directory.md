# Directory

Sala: [Directory](https://tryhackme.com/room/directorydfirroom) · Categoria: Challenge

## Preparação

Baixe `traffic.pcap` e confira o MD5 da sala. Abra uma cópia no Wireshark ou TShark. Identifique o controlador de domínio e o IP do atacante em **Statistics → Endpoints → IPv4**; use esses dois endereços nos filtros abaixo.

## Resolução

### Pergunta 1 - Portas observadas

Filtre respostas SYN/ACK do controlador para o atacante, preservando horário relativo e porta de origem:

```bash
tshark -r traffic.pcap \
  -Y 'tcp.flags.syn==1 && tcp.flags.ack==1 && ip.src==IP_DC && ip.dst==IP_ATACANTE' \
  -T fields -e frame.time_relative -e tcp.srcport
```

Ordene pelo horário da **primeira** resposta de cada porta e remova duplicatas. Compare a sequência inicial de varredura com o acesso remoto posterior; não inclua uma porta usada somente na segunda fase.

Resposta: `53,...`

### Pergunta 2 - Conta de domínio

Filtre Kerberos AS-REQ e liste `kerberos.CNameString` e o realm. Erros `KDC_ERR_C_PRINCIPAL_UNKNOWN` descartam nomes inexistentes; `KDC_ERR_PREAUTH_REQUIRED` indica contas válidas. Encontre a conta que recebe AS-REP sem pré-autenticação e combine seu nome com o domínio da própria captura no formato pedido.

Resposta: `DIR...`

### Pergunta 3 - Hash

Extraia a resposta AS-REP da conta anterior:

```bash
tshark -r traffic.pcap -Y 'kerberos.msg_type==11' \
  -T fields -e kerberos.CNameString -e kerberos.etype \
  -e kerberos.encryptedKDCREPData_cipher
```

Para RC4-HMAC, monte o registro AS-REP no formato exigido pelo Hashcat (`$krb5asrep$23$...`), separando checksum e dados cifrados nos pontos corretos. Confira que o Hashcat reconhece o hash; a pergunta solicita somente os 30 caracteres finais da sequência indicada pela sala, não o registro inteiro.

Resposta: `556...`

### Pergunta 4 - Senha

Salve o AS-REP formatado da pergunta anterior em arquivo temporário e execute `hashcat -m 18200 -a 0 HASH /usr/share/wordlists/rockyou.txt`. Use `hashcat -m 18200 --show HASH` para ler a senha da conta, distinguindo-a do hash e do nome de usuário.

Resposta: `Pas...`

### Pergunta 5 - Comandos de exportação

Localize os fluxos de WinRM na porta 5985. No Wireshark, configure a senha NTLM em **Preferences → Protocols → NTLMSSP** e obtenha a chave de sessão exportada da autenticação. O corpo `multipart/encrypted` ainda usa selagem NTLM: derive com MD5 as chaves cliente→servidor e servidor→cliente a partir da chave de sessão e das constantes NTLMv2. Para cada direção e conexão TCP, mantenha um fluxo RC4 contínuo e avance também os bytes consumidos pelo checksum da assinatura.

Reordene os fragmentos PowerShell remotos decifrados pelo número de sequência. Leia o segundo e o terceiro comandos de exportação na ordem observada, preservando as barras invertidas; una-os no formato separado por vírgula exigido pela sala.

Resposta: `reg...`

### Pergunta 6 - Flag

No mesmo fluxo WinRM decifrado da pergunta 5, siga os comandos e as respostas posteriores até a criação da nota na área de trabalho. Recupere o conteúdo dessa nota do texto transferido pelo canal e extraia a flag; não use uma string semelhante presente em comando anterior.

Resposta: `THM{Ya_...}`

Apague o PCAP e o arquivo de hash temporário depois da análise.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
