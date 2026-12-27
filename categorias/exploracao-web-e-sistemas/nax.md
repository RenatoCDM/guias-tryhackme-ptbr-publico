# Nax

Sala: [Nax](https://tryhackme.com/room/nax) · Categoria: Challenge

## Caminho de resolução

Inicie somente a Lab Machine e use a Kali local pela VPN. Enumere serviços com `nmap -Pn -sC -sV -p- <IP>` e examine a página HTTP e seu código-fonte.

### Pergunta 1 - arquivo oculto

A página apresenta símbolos de elementos químicos. Substitua cada símbolo pelo número atômico e interprete os números como códigos ASCII. Abra o caminho resultante na raiz web para confirmar a imagem oculta e copie o nome do arquivo.

Resposta: `PI3...`

### Pergunta 2 - criador do arquivo

Baixe a imagem, execute `file <IMAGEM>` e `exiftool <IMAGEM>`. O campo **Artist** contém o nome do criador solicitado.

Resposta: `Pie...`

### Pergunta 3 - converter imagem em PPM

Se o interpretador Piet reclamar do formato, converta uma cópia da imagem para PPM com GIMP ou ImageMagick e confirme `file <IMAGEM>.ppm`. Esta etapa só pede marcar a instrução.

Resposta: Sem resposta; clique em **Check**.

Execute `npiet <IMAGEM>.ppm`. A saída do programa contém usuário e senha separados por `%`.

### Pergunta 4 - usuário encontrado

Separe a saída de `npiet` no caractere `%` e copie o campo do usuário. Valide-o na página de login Nagios XI encontrada durante a enumeração.

Resposta: `nag...`

### Pergunta 5 - senha encontrada

Copie o outro campo da saída de `npiet` e confirme o par com login no Nagios XI. Preserve maiúsculas e pontuação da senha.

Resposta: `n3p...`

### Pergunta 6 - CVE

Identifique no painel a versão do Nagios XI e pesquise a execução remota autenticada correspondente. Compare a faixa afetada no aviso com a versão local antes de copiar o identificador CVE.

Resposta: `CVE...`

### Pergunta 7 - iniciar Metasploit

Execute `msfconsole` e use `search nagios` para ver os módulos disponíveis. Esta pergunta só pede confirmação da etapa.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 8 - caminho do módulo de exploração

Na busca do Metasploit, selecione o módulo de `plugins/check_plugin` para Nagios XI. Execute `info <MODULO>` para confirmar a versão afetada e copie o caminho completo do módulo listado pela ferramenta.

Resposta: `exp...`

Configure `RHOSTS`, `TARGETURI`, `USERNAME`, `PASSWORD` e `LHOST` com `show options` antes de executar o módulo. Confirme a identidade da sessão com `id`.

### Pergunta 9 - user.txt

Na sessão obtida, localize `user.txt` em `/home`, leia seu conteúdo e copie a flag integral.

Resposta: `THM{84b...}`

### Pergunta 10 - root.txt

Verifique o privilégio da sessão com `id`, leia `/root/root.txt` e copie a flag. Encerre a Lab Machine após validar as respostas.

Resposta: `THM{c89...}`

## Validação desta execução

A plataforma aceitou todas as dez tarefas e marcou 100% (240 pontos). As respostas foram verificadas na sala, mas o exploit não foi reexecutado nesta instância; os passos de exploração foram conferidos com as análises de [aldeid](https://www.aldeid.com/wiki/TryHackMe-Nax) e [Steflan Security](https://steflan-security.com/tryhackme-nax-walkthrough/). Nenhuma flag ou senha é reproduzida neste guia.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
