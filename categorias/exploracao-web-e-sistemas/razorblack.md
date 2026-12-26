# RazorBlack

[Sala na TryHackMe](https://tryhackme.com/room/raz0rblack) · Challenge · Active Directory, Kerberos e SeBackupPrivilege

Inicie apenas a Lab Machine e use a Kali local conectada à VPN da TryHackMe. Confirme resposta ICMP e faça `nmap -sC -sV -p- <IP>`. Registre o domínio encontrado e adicione-o à resolução local. A enumeração NFS revela um arquivo ZIP; recupere-o, examine a lista de arquivos e quebre a senha antes de interpretar o conteúdo. A trilha de usuários começa com credenciais e flags em arquivos de configuração e continua por serviços de autenticação do domínio.

## Contas do domínio

Use a enumeração Kerberos para identificar contas sem pré-autenticação; requisite o AS-REP e teste o hash com uma wordlist. Depois, autentique-se em WinRM e inspecione o perfil de Steven. Arquivos XML com credenciais PowerShell podem ser abertos no contexto do usuário que os criou. Extraia a credencial de Ljudmila, obtenha seu hash e prossiga com `GetUserSPNs.py` para identificar um principal com ticket de serviço quebrável. A senha de Xyan1d3 leva a outro shell WinRM; registre a flag desse usuário sem confundir o hash NTLM com a senha em claro.

## Privilégios e provas finais

No shell de Xyan1d3, `whoami /priv` mostra `SeBackupPrivilege`. Com a permissão, salve as hives `SAM` e `SYSTEM` em arquivos temporários e copie-as para a Kali; `secretsdump.py -sam <SAM> -system <SYSTEM> LOCAL` extrai os hashes. Use pass-the-hash em WinRM para entrar como Administrator. A flag administrativa está em `root.xml` codificada em hexadecimal. Inspecione também o perfil de Tyson e o arquivo em `C:\Program Files\Top Secret`; a imagem contém o segredo pedido na última questão. A pergunta sobre o cookie é apenas uma confirmação textual.

Confirme as flags e respostas na sala, encerre a Lab Machine e remova as cópias locais das hives, dos tickets e das credenciais ao terminar. O guia não inclui valores completos.

## Referência complementar

- [Análise de RazorBlack](https://www.thmwriteups.page/writeup/main-razorblack) — enumeração, Kerberos, WinRM e abuso de SeBackupPrivilege.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Domínio | `raz...` |
| - | 2 | Flag de Steven | `THM{ab5...}` |
| - | 3 | Senha do ZIP | `ele...` |
| - | 4 | Hash de Ljudmila | `f22...` |
| - | 5 | Flag de Ljudmila | `THM{694...}` |
| - | 6 | Senha de Xyan1d3 | `cya...` |
| - | 7 | Flag de Xyan1d3 | `THM{62c...}` |
| - | 8 | Flag root | `THM{1b4...}` |
| - | 9 | Flag de Tyson | `THM{514...}` |
| - | 10 | Segredo completo | `:...` |
| - | 11 | Gostou do cookie? | `Y...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
