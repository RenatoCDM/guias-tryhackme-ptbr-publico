# Block

Sala: [Block](https://tryhackme.com/room/blockroom) · Categoria: Challenge

## Preparação

Baixe o ZIP da tarefa, confirme o MD5 indicado na sala e extraia `traffic.pcapng` e `lsass.DMP` em uma área isolada da Kali. Não execute conteúdo da captura nem do dump. Abra o PCAP no Wireshark e mantenha o dump para análise com `pypykatz`.

## Resolução

### Pergunta 1 - Usuário 1

Liste as autenticações SMB/NTLM da captura em ordem de quadro:

```bash
tshark -r traffic.pcapng -Y 'ntlmssp.auth.username' \
  -T fields -e frame.number -e ntlmssp.auth.domain -e ntlmssp.auth.username
```

A primeira autenticação ao servidor identifica a primeira conta. Anote domínio e nome, mas envie apenas o usuário pedido.

Resposta: `mre...`

### Pergunta 2 - Senha

Analise `lsass.DMP` com `pypykatz lsa minidump lsass.DMP`. Na seção **MSV** da primeira conta, copie o hash NT para um arquivo temporário e teste o formato NTLM contra `rockyou.txt` com `hashcat -m 1000 -a 0 HASH rockyou.txt`. Use `hashcat --show -m 1000 HASH` para ler a senha descoberta, sem confundi-la com o hash.

Resposta: `Blo...`

### Pergunta 3 - Flag 1

Correlacione a primeira autenticação da pergunta 1 com seu `SessionId` SMB. No PCAP, extraia desafio do servidor, `NTProofStr`, nome, domínio, resposta NTLMv2 e chave de sessão aleatória criptografada. Com o hash NT da pergunta 2, derive `NTLMv2 = HMAC-MD5(NT_HASH, UTF16LE(UPPER(usuario) + domínio))` e `SessionBaseKey = HMAC-MD5(NTLMv2, NTProofStr)`; use RC4 para decifrar a chave aleatória e obter `ExportedSessionKey`. Verifique o `NTProofStr` antes de prosseguir.

Na lista de chaves SMB2 do Wireshark, cadastre `SessionId` na ordem de bytes da rede e `ExportedSessionKey`, deixando vazios os campos direcionais. O Wireshark deriva as chaves SMB 3.1.1 e passa a decifrar os `Transform Headers` AES-GCM. Filtre `smb2.cmd==5 && smb2.filename`, identifique o CSV lido nessa primeira sessão e use **File → Export Objects → SMB** ou os `Read Responses` para recuperar seu conteúdo. Leia a flag do CSV.

Resposta: `THM{SmB...}`

### Pergunta 4 - Usuário 2

Volte à lista de `ntlmssp.auth.username` ordenada por `frame.number`. A autenticação posterior, em outra sessão SMB, identifica a segunda conta. Confira o domínio no evento e anote somente o nome de usuário.

Resposta: `esh...`

### Pergunta 5 - Hash

Na saída de `pypykatz lsa minidump lsass.DMP`, localize a seção **MSV** da segunda conta e o campo `NT`. Copie o hash NT de 32 caracteres hexadecimais; esta pergunta pede o hash, sem etapa de quebra de senha.

Resposta: `3f2...`

### Pergunta 6 - Flag 2

Repita a derivação da pergunta 3 com o usuário e o hash NT da segunda conta, usando o desafio, `NTProofStr`, resposta NTLMv2 e chave criptografada da **segunda** autenticação. Cadastre uma segunda linha na lista de chaves SMB2 do Wireshark com o `SessionId` correspondente. Depois de confirmar que a segunda sessão foi decifrada, filtre `smb2.cmd==5 && smb2.filename`, exporte o CSV acessado por essa conta e leia a flag nele.

Resposta: `THM{No_...}`

Ao terminar, apague ZIP, PCAP, minidump e hashes temporários.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
