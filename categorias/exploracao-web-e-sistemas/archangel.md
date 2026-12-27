# Archangel

Sala: [Archangel](https://tryhackme.com/room/archangel) · Categoria: Challenge

## Hospedagem virtual e LFI

### Pergunta 1 - Task 1 - Deploy Machine

Inicie a Lab Machine e confirme que ela forneceu o IP do alvo. A tarefa é de confirmação, sem campo de resposta textual.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 2 - Find a different hostname

Examine a página inicial com `curl -s http://<IP>/` e procure o endereço de e-mail da empresa. Extraia seu domínio, mapeie esse hostname ao IP da Lab Machine no `/etc/hosts` da Kali e confirme a hospedagem virtual com `curl -H 'Host: <HOSTNAME>' http://<IP>/`.

Resposta: `maf...`

### Pergunta 3 - Find flag 1

Acesse o site pelo hostname identificado e examine o HTML da página inicial (`curl -s http://<HOSTNAME>/`). A primeira flag aparece nesse conteúdo; copie-a exatamente.

Resposta: `thm...`

### Pergunta 4 - Look for a page under development

Consulte `curl -s http://<HOSTNAME>/robots.txt` e abra o caminho de teste revelado. Anote a página de desenvolvimento indicada pelo crawler.

Resposta: `tes...`

### Pergunta 5 - Find flag 2

O parâmetro `view` da página de teste inclui um arquivo local e aceita um caminho específico da área de testes. Use `php://filter/convert.base64-encode/resource=<CAMINHO>` para ler o código PHP, decodifique a saída com `base64 -d` e identifique o prefixo exigido. Preserve o prefixo e use traversal para alcançar a segunda flag na área de desenvolvimento.

Resposta: `thm...`

### Pergunta 6 - Get a shell and find the user flag

Para transformar LFI em execução de código, injete um trecho PHP no `User-Agent` de uma requisição e inclua o log HTTP com `view`. Envie `id` como comando de teste e confirme o usuário do processo antes de procurar a flag na casa dessa conta. Se PHP inválido provocar erro de parsing, leia o log pelo filtro Base64 para inspecionar a linha inserida.

Resposta: `thm...`

## Escalada de privilégios

### Pergunta 7 - Get User 2 flag

Examine `/etc/crontab` e `ls -l /opt/helloworld.sh`. O script roda como `archangel` e pode ser editado pelo usuário web. Faça-o instalar sua chave pública em `~archangel/.ssh/authorized_keys` ou abrir um shell dessa conta. Confirme `whoami` e leia a flag na casa de `archangel`.

Resposta: `thm...`

### Pergunta 8 - Root the machine and find the root flag

Em `/home/archangel/secret`, analise o binário SUID `backup` com `file` e `strings`. Ele invoca `cp` sem caminho absoluto. Crie um executável chamado `cp` em diretório temporário, coloque esse diretório no início de `PATH` e execute `backup`. Confirme `id` como root antes de ler a flag final. Encerre a Lab Machine e remova os artefatos temporários.

Resposta: `thm...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
