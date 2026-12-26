# Block

Sala: [Block](https://tryhackme.com/room/blockroom) · Categoria: Challenge

1. Baixe o ZIP da tarefa, valide o MD5 informado e extraia `traffic.pcapng` e `lsass.DMP` em uma área isolada da Kali. Não execute o conteúdo da captura ou do dump.
2. Identifique as autenticações SMB na captura: `tshark -r traffic.pcapng -Y 'ntlmssp.auth.username' -T fields -e frame.number -e ntlmssp.auth.domain -e ntlmssp.auth.username`. A ordem dos quadros distingue a primeira e a segunda pessoa que acessaram o servidor.
3. Analise o minidump com `pypykatz lsa minidump lsass.DMP` e localize, em **MSV**, os hashes NT das duas contas. Para a primeira, salve o hash em arquivo temporário e use `hashcat -m 1000 -a 0 HASH rockyou.txt` para descobrir a senha. Para a segunda, a pergunta pede o hash NT diretamente.
4. O restante da troca usa SMB3 com *Transform Headers* criptografados. Extraia de cada autenticação o desafio do servidor, `NTProofStr`, nome, domínio, resposta NTLMv2 e chave de sessão aleatória criptografada. Derive `NTLMv2 = HMAC-MD5(NT_HASH, UTF16LE(UPPER(usuario) + domínio))`, depois `SessionBaseKey = HMAC-MD5(NTLMv2, NTProofStr)` e decifre a chave aleatória por RC4 para obter `ExportedSessionKey`. Verifique o `NTProofStr` antes de prosseguir.
5. Configure a lista de chaves SMB2 do Wireshark com uma linha por sessão, contendo o ID de sessão na ordem de bytes da rede, a chave exportada e os dois campos de chaves direcionais vazios. O Wireshark aplica a derivação SMB 3.1.1 para decifrar o tráfego AES-GCM. Reabra a captura e confira se os registros `fdSMB` passaram a mostrar os comandos SMB.
6. Filtre `smb2.cmd==5 && smb2.filename` para associar cada sessão ao CSV lido. Use **File → Export Objects → SMB** ou inspecione os *Read Responses* para recuperar o conteúdo. Cada CSV contém uma flag; relacione-a à conta e à ordem de autenticação antes de responder.
7. Apague o ZIP, o PCAP, o minidump e os hashes temporários depois da análise.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Usuário 1 | `mre...` |
| - | 2 | Senha | `Blo...` |
| - | 3 | Flag 1 | `THM{SmB...}` |
| - | 4 | Usuário 2 | `esh...` |
| - | 5 | Hash | `3f2...` |
| - | 6 | Flag 2 | `THM{No_...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
