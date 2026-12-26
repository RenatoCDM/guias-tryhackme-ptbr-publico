# Directory

Sala: [Directory](https://tryhackme.com/room/directorydfirroom) · Categoria: Challenge

1. Baixe o `traffic.pcap` na sala e confira o MD5 informado antes da análise. Abra uma cópia na Kali com Wireshark ou `tshark`. Identifique o controlador de domínio e o endereço do atacante na lista de endpoints IPv4.
2. Para reconstruir a varredura inicial, filtre os SYN/ACK enviados pelo controlador ao atacante: `tshark -r traffic.pcap -Y 'tcp.flags.syn==1 && tcp.flags.ack==1 && ip.src==IP_DC && ip.dst==IP_ATACANTE' -T fields -e frame.time_relative -e tcp.srcport`. Ordene e remova duplicatas, mas compare a hora da **primeira** resposta de cada porta. Uma porta usada somente no acesso remoto posterior não pertence à varredura inicial.
3. Localize as requisições Kerberos AS-REQ e liste `kerberos.CNameString`. Erros `KDC_ERR_C_PRINCIPAL_UNKNOWN` indicam nomes inexistentes; `KDC_ERR_PREAUTH_REQUIRED` indica contas válidas. Uma resposta AS-REP completa para uma conta sem pré-autenticação revela o usuário explorado. Combine o nome com o realm da própria captura no formato solicitado.
4. Extraia a cifra do AS-REP com `tshark -r traffic.pcap -Y 'kerberos.msg_type==11' -T fields -e kerberos.CNameString -e kerberos.etype -e kerberos.encryptedKDCREPData_cipher`. Formate-a como hash AS-REP RC4-HMAC de acordo com o padrão do Hashcat, conferindo a estrutura antes de copiar os 30 caracteres finais exigidos.
5. Quebre o hash com `hashcat -m 18200 -a 0 HASH /usr/share/wordlists/rockyou.txt` ou John com formato apropriado. Guarde a senha encontrada apenas no ambiente de análise.
6. Identifique os fluxos de WinRM na porta 5985. No Wireshark, configure a senha NTLM em **Preferences → Protocols → NTLMSSP** e observe a chave de sessão derivada da autenticação. O tráfego `multipart/encrypted` ainda requer decodificação do conteúdo NTLM selado: derive com MD5 as chaves de selagem cliente→servidor e servidor→cliente a partir da chave de sessão exportada e das constantes NTLMv2; para cada direção e conexão TCP, mantenha um fluxo RC4 contínuo e avance também os bytes usados no checksum da assinatura. Reordene os fragmentos PowerShell remotos e leia os comandos executados.
7. Anote o segundo e o terceiro comandos na ordem observada, preservando barras invertidas e o formato separado por vírgula. Procure, no mesmo fluxo decifrado, a criação da nota na área de trabalho para obter a flag. Apague o PCAP e os arquivos de hash temporários após a análise.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Portas observadas | `53,...` |
| - | 2 | Conta de domínio | `DIR...` |
| - | 3 | Hash | `556...` |
| - | 4 | Senha | `Pas...` |
| - | 5 | Comandos de exportação | `reg...` |
| - | 6 | Flag | `THM{Ya_...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
