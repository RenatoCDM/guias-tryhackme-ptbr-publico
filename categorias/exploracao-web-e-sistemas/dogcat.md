# dogcat

Sala: [dogcat](https://tryhackme.com/room/dogcat) · Categoria: Challenge

## Leitura de arquivos e execução de código

Inicie a Lab Machine e conecte a Kali local à VPN. O site em HTTP oferece `?view=dog` e `?view=cat`. Teste o parâmetro `view`: a validação procura essas palavras no texto, mas o valor entra em uma inclusão de arquivo PHP.

Use `php://filter/convert.base64-encode/resource=cats/../flag` para ler o código de `flag.php`, decodificando a saída com Base64. Repita com `cats/../index` para entender a inclusão e o parâmetro `ext`, que permite evitar a extensão `.php` adicionada por padrão.

### Pergunta 1 - What is flag 1?

Ao decodificar o conteúdo de `flag.php`, localize a primeira cadeia `THM{...}`. Se ela estiver definida no código em vez de aparecer renderizada, copie o valor da variável correspondente.

Resposta: `THM{Th1...}`

Leia `/var/log/apache2/access.log` por LFI com um caminho que contenha `dog` e use `ext=` vazio. Injete uma rotina PHP curta no cabeçalho `User-Agent` de uma requisição, depois inclua o log com a LFI e forneça um comando simples por query string. Se o log apresentar erro de parsing, inspecione seu conteúdo codificado por `php://filter`: uma entrada PHP inválida anterior interrompe a execução do arquivo inteiro. Reiniciar a VM pode fornecer um log limpo.

### Pergunta 2 - What is flag 2?

Com execução como `www-data`, confirme `id` pelo log incluído. Procure o segundo arquivo de flag em `/var/www`, leia-o com o mesmo comando injetado e copie a flag inteira.

Resposta: `THM{LF1...}`

## Contêiner e host

### Pergunta 3 - What is flag 3?

Execute `sudo -l`, observe a permissão de `/usr/bin/env` e use `sudo env /bin/sh`. Confirme `id` e a presença de `/.dockerenv`: esse root ainda está no contêiner. Leia a terceira flag em `/root` desse ambiente.

Resposta: `THM{D1f...}`

### Pergunta 4 - What is flag 4?

Examine `/opt/backups/backup.sh`: o arquivo é gravável a partir do contêiner e executado periodicamente pelo host. Substitua temporariamente seu conteúdo por um callback para a Kali, inicie um listener e espere a execução agendada. Confirme que a shell recebida pertence ao host e leia `/root/flag4.txt`. Encerre a máquina e elimine os artefatos locais depois da coleta.

Resposta: `THM{esc...}`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
