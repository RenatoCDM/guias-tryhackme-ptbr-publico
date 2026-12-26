# Looking Glass

Sala: [Looking Glass](https://tryhackme.com/room/lookingglass) · Categoria: Challenge

1. Inicie a Lab Machine e conecte a Kali local à VPN. Enumere todas as portas com `nmap -sV -p- IP`. A porta 22 fornece SSH convencional; a faixa de portas com Dropbear contém um único serviço útil entre respostas `Higher` e `Lower`.
2. Teste uma porta na faixa encontrada com `ssh -p PORTA root@IP`. Faça busca binária entre as extremidades: teste o ponto médio e reduza o intervalo pela metade. As pistas são espelhadas: `Higher` direciona a busca para portas menores e `Lower`, para portas maiores. Repita até encontrar o serviço que apresenta o poema cifrado.
3. Copie o poema e identifique a cifra de Vigenère. Use o texto conhecido de *Jabberwocky* para recuperar a chave e decifre o trecho final. Entregue ao serviço o segredo indicado no texto claro. Ele fornece uma senha para `jabberwock`, que pode mudar a cada inicialização.
4. Entre por SSH na porta 22 como `jabberwock`. Leia `user.txt` e inverta a ordem dos caracteres antes de responder à primeira pergunta.
5. Examine `sudo -l`, `/etc/crontab` e `/home/jabberwock/twasBrillig.sh`. O script gravável é executado por `tweedledum` no reboot, e `jabberwock` pode reiniciar a máquina via sudo. Acrescente ao script um comando de conexão de retorno para um listener na Kali; inicie `nc -lvnp PORTA` e execute `sudo /sbin/reboot`. Aguarde a conexão como `tweedledum`.
6. Leia `/home/tweedledum/Humptydumpty.txt`. Decodifique a linha em hexadecimal com `xxd -r -p` para obter a senha de `humptydumpty` e entre nessa conta com `su humptydumpty`.
7. Verifique as permissões de `/home/alice/.ssh/id_rsa`. Copie a chave legível para a Kali, ajuste `chmod 600 id_rsa` e acesse `alice` por SSH com `ssh -i id_rsa alice@IP`.
8. Como `alice`, examine `/etc/sudoers`. A regra para `/bin/bash` depende de um nome de host invertido; consulte-a com `sudo -h ssalg-gnikool -l` e execute `sudo -h ssalg-gnikool /bin/bash`. Leia `/root/root.txt` e inverta os caracteres da segunda flag.
9. Encerre a Lab Machine e remova a chave e outros artefatos temporários da Kali.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Flag do usuário | `thm...` |
| - | 2 | Flag de root | `thm...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
