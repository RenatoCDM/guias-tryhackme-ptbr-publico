# CMSpit

[Sala na TryHackMe](https://tryhackme.com/room/cmspit) · Challenge · Cockpit CMS, MongoDB e ExifTool

Inicie apenas a **Lab Machine** e conecte a Kali local à VPN da TryHackMe. Anote o IP e faça reconhecimento com `nmap -Pn -sC -sV -p- <IP>`. No serviço HTTP, identifique o CMS e sua versão pelo HTML e pelos arquivos JavaScript carregados. A versão vulnerável pode ser comparada aos avisos de [CVE-2020-35846 e CVE-2020-35847](https://docs.rapid7.com/release-notes/metasploit/20210426/).

### Pergunta 1 - Nome do CMS

Inspecione o título, o HTML e os arquivos JavaScript da página de login. Copie o nome do produto exibido ali e confirme que é o mesmo encontrado na busca do Metasploit.

Resposta: `coc...`

### Pergunta 2 - Versão do CMS

No mesmo HTML ou JavaScript, localize a string de versão. Compare-a com a faixa afetada nos avisos técnicos antes de selecionar um módulo.

Resposta: `0.1...`

## Enumeração e acesso ao CMS

Examine o fluxo de autenticação com o painel de rede do navegador e anote os caminhos das rotas de verificação de conta e redefinição de senha: ambas são perguntas da sala. A primeira permite enumerar contas mediante injeção NoSQL; a segunda está associada à redefinição. Confira o HTML e os JavaScript carregados para obter o nome e a versão do CMS. No Metasploit, pesquise por esse nome e consulte a descrição dos módulos candidatos antes de selecionar o de execução remota:

### Pergunta 3 - Endpoint de enumeração

No painel de rede do navegador, envie uma tentativa de autenticação e filtre as chamadas XHR da área `auth`. Identifique a rota que verifica a existência de uma conta; copie seu caminho relativo, incluindo a barra inicial.

Resposta: `/au...`

### Pergunta 5 - Endpoint de troca de senha

Acione **Forgot password** e inspecione a chamada de redefinição no painel de rede. Diferencie essa rota da rota de enumeração da pergunta 3 antes de copiar o caminho.

Resposta: `/au...`

```text
search name:<NOME_DO_CMS> type:exploit
info <MODULO_CANDIDATO>
use <MODULO_COMPATIVEL>
```

Configure `RHOSTS` e `LHOST` para a interface VPN da Kali, liste os usuários e redefina a senha de uma conta com acesso administrativo. Registre o número de usuários retornados e, após entrar no painel, confira a seção **Accounts** para o email solicitado.

### Pergunta 4 - Quantos usuários

Execute a enumeração NoSQL pelo módulo compatível após configurar `RHOSTS`. Conte as contas distintas retornadas, sem incluir linhas de cabeçalho ou mensagens do módulo.

Resposta: `...`

### Pergunta 6 - E-mail de Skidy

Depois do login administrativo, abra **Accounts** e localize a conta chamada Skidy. Copie o e-mail exibido na linha dessa conta.

Resposta: `ski...`

No painel, abra o **Finder**. Examine os arquivos do site em busca da flag web. Se precisar de um shell, confirme o local gravável e a extensão executável antes de enviar um arquivo PHP de teste; abra o arquivo no navegador com um listener ativo na Kali. Verifique o usuário do processo com `id` e localize a aplicação em `/var/www/html`.

### Pergunta 7 - Flag web

Use o **Finder** para localizar o arquivo de flag no diretório do site. Abra-o no painel ou pela shell PHP validada com `id` e copie a flag integral.

Resposta: `thm...`

## Banco de dados e conta local

Enumere `/home` e os arquivos ocultos do usuário local. O histórico `/home/stux/.dbshell` contém comandos usados no MongoDB e pode revelar a coleção da flag e credenciais. Confirme a flag na coleção indicada e teste a senha encontrada para acesso SSH como `stux`; então leia `user.txt` com as permissões desse usuário.

### Pergunta 8 - Flag do banco

Leia `/home/stux/.dbshell`, anote o banco e a coleção consultados nos comandos anteriores e execute a consulta equivalente no MongoDB. Copie a flag do documento retornado.

Resposta: `thm...`

### Pergunta 9 - user.txt

Use a credencial identificada no histórico do banco para entrar com `ssh stux@<IP>`. Confirme `whoami` e leia `cat ~/user.txt`.

Resposta: `thm...`

## Elevação de privilégios

Execute `sudo -l` e identifique o binário permitido. Confira sua versão e pesquise avisos locais com `searchsploit exiftool`; leia a descrição do exploit correspondente e anote a CVE pedida na sala. A falha processa metadados DJVU. Na Kali, `apropos djvu | grep -Ei 'make|create|assemble'` ajuda a localizar o utilitário que monta o arquivo de prova de conceito; confira sua página de manual antes de usá-lo. Prepare o payload, transfira-o para a Lab Machine e execute o binário somente na forma autorizada pela regra de sudo. Confirme o usuário efetivo com `id` antes de ler `root.txt`.

### Pergunta 10 - CVE do ExifTool

Compare a versão instalada de ExifTool com o resultado de `searchsploit exiftool` e leia o aviso da falha de processamento de DJVU. Copie o identificador CVE correspondente, não o código de outro exploit.

Resposta: `CVE...`

### Pergunta 11 - Ferramenta para criar PoC

Na Kali, execute `apropos djvu | grep -Ei 'make|create|assemble'` e consulte a página de manual do utilitário encontrado. Anote o nome do programa que monta o arquivo DJVU usado na prova de conceito.

Resposta: `djv...`

### Pergunta 12 - root.txt

Execute a prova de conceito pelo comando autorizado em `sudo -l`, confirme `id` como root e leia `cat /root/root.txt`. Copie a flag completa e encerre a Lab Machine.

Resposta: `thm...`

As flags e o email completos não estão no guia. Encerre a Lab Machine ao terminar.

## Referências complementares

- [Análise da exploração do Cockpit e da elevação via ExifTool](https://motasem-notes.net/cockpit-cms-and-exiftool-exploitation-tryhackme-cmspit/).
- [Cadeia de enumeração, Finder e MongoDB](https://dev.to/wandering-geek/tryhackme-cmspit-room-walkthrough-3fae).

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
