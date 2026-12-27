# Anthem

[Sala na TryHackMe](https://tryhackme.com/room/anthem) · Challenge · Umbraco, RDP e permissões Windows

## Reconhecimento

Inicie a Lab Machine somente quando estiver pronto para investigar o host. Use a Kali local conectada à VPN da TryHackMe e anote o IP exibido na sala. Identifique as portas abertas:

```bash
IP=<IP_DA_SALA>
nmap -Pn -sC -sV "$IP"
```

### Pergunta 1 - Análise web - executar Nmap

Execute o comando acima e confirme que a varredura retornou o serviço web e RDP. Esta tarefa só pede marcar a etapa na sala.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 2 - Porta web

No resultado de `nmap`, localize a linha cujo serviço é HTTP e copie o número antes de `/tcp`.

Resposta: `8...`

### Pergunta 3 - Porta RDP

Na mesma varredura, localize `ms-wbt-server` ou RDP e copie a porta da linha correspondente.

Resposta: `3...`

Abra o serviço web e examine `robots.txt`, `sitemap.xml`, as páginas do blog e o código-fonte HTML.

### Pergunta 4 - Possível senha em página para crawlers

Leia `curl http://<IP_DA_SALA>/robots.txt`. Além do diretório do CMS, o texto traz uma frase que pode servir como senha. Copie essa frase e guarde-a para testar o painel e o RDP.

Resposta: `Umb...`

### Pergunta 5 - CMS

Compare o diretório citado em `robots.txt` com o HTML das páginas e a tela de login. O nome do sistema de gerenciamento aparece nesses pontos.

Resposta: `umb...`

### Pergunta 6 - Domínio

Inspecione os links e endereços de e-mail exibidos nas páginas públicas, especialmente **We are hiring**. Extraia o domínio do site como aparece no conteúdo, sem o protocolo.

Resposta: `ant...`

### Pergunta 7 - Nome do administrador

Leia o poema publicado no blog, identifique a pessoa citada e compare suas iniciais com o endereço da página de contratação. O nome assim identificado é o administrador pedido.

Resposta: `Sol...`

### Pergunta 8 - E-mail do administrador

Use o padrão do e-mail da página **We are hiring** e as iniciais do nome da pergunta anterior. Confirme o endereço tentando entrar no painel do CMS com a frase de `robots.txt`.

Resposta: `SG@...`

## Quatro flags no site

### Pergunta 9 - Flag 1

Inspecione os metadados da página **We are hiring** pelo código-fonte HTML ou entre no painel Umbraco com o e-mail e a senha inferidos. Procure a primeira cadeia `THM{...}` ligada a essa página e copie-a integralmente.

Resposta: `THM{L0L...}`

### Pergunta 10 - Flag 2

No HTML da página pública, localize o campo de busca e leia seu atributo `placeholder` (`curl -s http://<IP_DA_SALA>/ | grep -i placeholder`). A segunda flag aparece ali.

Resposta: `THM{G!T...}`

### Pergunta 11 - Flag 3

Abra a página pública de autor associada às publicações do blog. Inspecione seu HTML, incluindo metadados não visíveis no texto renderizado, e copie a flag encontrada.

Resposta: `THM{L0L...}`

### Pergunta 12 - Flag 4

Abra a outra publicação do blog e inspecione seus metadados no código-fonte. Diferencie esta flag das três anteriores pelo local da página em que aparece.

Resposta: `THM{AN0...}`

## Acesso Windows e administrador

### Pergunta 13 - Usuário e senha da máquina

O serviço de área de trabalho remota permite testar as credenciais obtidas no site. Use o nome curto do administrador do blog como usuário local, sem prefixo de domínio:

```bash
xfreerdp /v:"$IP" /u:<USUARIO_LOCAL> /p:'<SENHA_ENCONTRADA>'
```

Confirme que o RDP abriu a sessão Windows. Esta pergunta só pede a confirmação na sala.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 14 - user.txt

No desktop da conta inicial do RDP, abra `user.txt` e copie a flag completa.

Resposta: `THM{N00...}`

### Pergunta 15 - Senha do administrador

Ative a exibição de arquivos ocultos e procure o diretório de backup na unidade `C:`. O arquivo de restauração contém uma credencial de administrador, mas seu acesso depende das permissões NTFS: examine **Propriedades → Segurança** e conceda leitura à conta local usada no RDP dentro do laboratório. Abra o arquivo e copie somente a senha do administrador.

Resposta: `Cha...`

### Pergunta 16 - root.txt

Com a senha obtida, acesse a área do usuário `Administrator` e leia `root.txt` no desktop. Confira o caminho e copie a flag inteira.

Resposta: `THM{Y0U...}`

Envie as respostas na sala uma por vez, confirme os 100% e encerre a Lab Machine.

## Referência complementar

- [Análise de Anthem por Jasper Alblas](https://www.jalblas.com/blog/tryhackme-anthem-walkthrough/) — percurso detalhado pela interface do CMS e pelas permissões do arquivo de backup.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
