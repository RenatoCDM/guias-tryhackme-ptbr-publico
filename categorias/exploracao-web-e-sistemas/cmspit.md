# CMSpit

[Sala na TryHackMe](https://tryhackme.com/room/cmspit) · Challenge · Cockpit CMS, MongoDB e ExifTool

Inicie apenas a **Lab Machine** e conecte a Kali local à VPN da TryHackMe. Anote o IP e faça reconhecimento com `nmap -Pn -sC -sV -p- <IP>`. No serviço HTTP, identifique o CMS e sua versão pelo HTML e pelos arquivos JavaScript carregados. A versão vulnerável pode ser comparada aos avisos de [CVE-2020-35846 e CVE-2020-35847](https://docs.rapid7.com/release-notes/metasploit/20210426/).

## Enumeração e acesso ao CMS

Examine o fluxo de autenticação com o painel de rede do navegador e anote os caminhos das rotas de verificação de conta e redefinição de senha: ambas são perguntas da sala. A primeira permite enumerar contas mediante injeção NoSQL; a segunda está associada à redefinição. Confira o HTML e os JavaScript carregados para obter o nome e a versão do CMS. No Metasploit, pesquise por esse nome e consulte a descrição dos módulos candidatos antes de selecionar o de execução remota:

```text
search name:<NOME_DO_CMS> type:exploit
info <MODULO_CANDIDATO>
use <MODULO_COMPATIVEL>
```

Configure `RHOSTS` e `LHOST` para a interface VPN da Kali, liste os usuários e redefina a senha de uma conta com acesso administrativo. Registre o número de usuários retornados e, após entrar no painel, confira a seção **Accounts** para o email solicitado.

No painel, abra o **Finder**. Examine os arquivos do site em busca da flag web. Se precisar de um shell, confirme o local gravável e a extensão executável antes de enviar um arquivo PHP de teste; abra o arquivo no navegador com um listener ativo na Kali. Verifique o usuário do processo com `id` e localize a aplicação em `/var/www/html`.

## Banco de dados e conta local

Enumere `/home` e os arquivos ocultos do usuário local. O histórico `/home/stux/.dbshell` contém comandos usados no MongoDB e pode revelar a coleção da flag e credenciais. Confirme a flag na coleção indicada e teste a senha encontrada para acesso SSH como `stux`; então leia `user.txt` com as permissões desse usuário.

## Elevação de privilégios

Execute `sudo -l` e identifique o binário permitido. Confira sua versão e pesquise avisos locais com `searchsploit exiftool`; leia a descrição do exploit correspondente e anote a CVE pedida na sala. A falha processa metadados DJVU. Na Kali, `apropos djvu | grep -Ei 'make|create|assemble'` ajuda a localizar o utilitário que monta o arquivo de prova de conceito; confira sua página de manual antes de usá-lo. Prepare o payload, transfira-o para a Lab Machine e execute o binário somente na forma autorizada pela regra de sudo. Confirme o usuário efetivo com `id` antes de ler `root.txt`.

As flags e o email completos não estão no guia. Encerre a Lab Machine ao terminar.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Nome do CMS | `coc...` |
| - | 2 | Versão do CMS | `0.1...` |
| - | 3 | Endpoint de enumeração | `/au...` |
| - | 4 | Quantos usuários | `...` |
| - | 5 | Endpoint de troca de senha | `/au...` |
| - | 6 | E-mail de Skidy | `ski...` |
| - | 7 | Flag web | `thm...` |
| - | 8 | Flag do banco | `thm...` |
| - | 9 | user.txt | `thm...` |
| - | 10 | CVE do ExifTool | `CVE...` |
| - | 11 | Ferramenta para criar PoC | `djv...` |
| - | 12 | root.txt | `thm...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referências complementares

- [Análise da exploração do Cockpit e da elevação via ExifTool](https://motasem-notes.net/cockpit-cms-and-exiftool-exploitation-tryhackme-cmspit/).
- [Cadeia de enumeração, Finder e MongoDB](https://dev.to/wandering-geek/tryhackme-cmspit-room-walkthrough-3fae).
