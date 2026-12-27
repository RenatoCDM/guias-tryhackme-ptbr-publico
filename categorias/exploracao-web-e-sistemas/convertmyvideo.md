# ConvertMyVideo

Sala: [ConvertMyVideo](https://tryhackme.com/room/convertmyvideo) · Categoria: Challenge

## Reconhecimento e acesso

### Pergunta 1 - diretório protegido

Inicie a Lab Machine, conecte a Kali à VPN e enumere os diretórios HTTP com `gobuster dir -u http://<IP>/ -w /usr/share/wordlists/dirb/common.txt`. A rota que responde com HTTP `401` e cabeçalho `WWW-Authenticate: Basic` é a resposta; confirme com `curl -i http://<IP>/<ROTA>/`.

Resposta: `adm...`

Analise `/js/main.js` no site principal. O botão de conversão envia um POST para `/` com `yt_url` montado a partir do ID do vídeo. Inspecione a resposta de um ID comum: as mensagens do `youtube-dl` indicam que o valor acaba em uma chamada de sistema. Teste injeção de comando no parâmetro `yt_url` com uma operação inofensiva. Em entradas que exigem espaços, `${IFS}` é uma alternativa para testar a interpretação pelo shell. Para obter uma shell no laboratório, sirva um script de callback pela Kali, faça o alvo baixá-lo por essa injeção e execute-o com um listener ativo.

### Pergunta 2 - usuário do diretório secreto

Com acesso como `www-data`, liste `/var/www/html` e procure o diretório protegido. Leia seu `.htpasswd`; o campo antes do primeiro `:` é o nome de usuário pedido. Confira que o arquivo está no diretório que respondeu `401`.

Resposta: `its...`

### Pergunta 3 - flag do usuário

No mesmo diretório do `.htpasswd`, leia `flag.txt` com a shell web e copie o conteúdo integral. Confirme que o arquivo não é o `root.txt` da etapa seguinte.

Resposta: `fla...`

### Pergunta 4 - flag de root

Examine `/var/www/html/tmp/clean.sh` e suas permissões. Observe a execução periódica como root por cron, com `pspy` ou pelo desaparecimento de um diretório temporário de teste. Como o script é gravável pelo usuário web, substitua temporariamente seu conteúdo por um callback para a Kali e aguarde a próxima execução. Confirme `id` como root, leia `/root/root.txt`, encerre a Lab Machine e remova os scripts temporários.

Resposta: `fla...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
