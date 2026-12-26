# ConvertMyVideo

Sala: [ConvertMyVideo](https://tryhackme.com/room/convertmyvideo) · Categoria: Challenge

1. Inicie a Lab Machine e conecte a Kali local à VPN. Enumere HTTP e diretórios com `nmap` e `gobuster`. Um diretório protegido por HTTP Basic Auth corresponde à primeira pergunta.
2. Analise `/js/main.js` no site principal. O botão de conversão envia um POST para `/` com `yt_url` montado a partir do ID do vídeo. Inspecione a resposta de um ID comum: as mensagens do `youtube-dl` indicam que o valor acaba em uma chamada de sistema.
3. Teste injeção de comando no parâmetro `yt_url` com uma operação inofensiva. Em entradas que exigem espaços, `${IFS}` é uma alternativa para testar a interpretação pelo shell. Para obter uma shell no laboratório, sirva um script de callback pela Kali, faça o alvo baixá-lo por essa injeção e execute-o com um listener ativo.
4. Com acesso como `www-data`, liste `/var/www/html`. O diretório secreto contém `.htpasswd`; seu campo anterior ao `:` é o usuário pedido. No mesmo diretório, leia `flag.txt` para a flag de usuário.
5. Examine `/var/www/html/tmp/clean.sh` e suas permissões. Observe sua execução periódica como root por cron, por exemplo com `pspy` ou pelo desaparecimento de um diretório temporário de teste. Como o script é gravável pelo usuário web, substitua temporariamente seu conteúdo por um callback para a Kali e aguarde a próxima execução. No shell de root, leia `/root/root.txt`.
6. Encerre a Lab Machine e remova os scripts e arquivos temporários usados na Kali.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Q1 | `adm...` |
| - | 2 | Q2 | `its...` |
| - | 3 | Q3 - flag do usuário | `fla...` |
| - | 4 | Q4 - flag de root | `fla...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
