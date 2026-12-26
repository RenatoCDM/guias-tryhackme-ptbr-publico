# Anthem

[Sala na TryHackMe](https://tryhackme.com/room/anthem) · Challenge · Umbraco, RDP e permissões Windows

## Reconhecimento

Inicie a Lab Machine somente quando estiver pronto para investigar o host. Use a Kali local conectada à VPN da TryHackMe e anote o IP exibido na sala. Identifique as portas abertas:

```bash
IP=<IP_DA_SALA>
nmap -Pn -sC -sV "$IP"
```

Abra o serviço web e examine `robots.txt`, `sitemap.xml`, as páginas do blog e o código-fonte HTML. `robots.txt` revela um diretório do CMS e uma frase que pode servir como senha. O domínio aparece no site. Para descobrir o nome do administrador, identifique a pessoa citada no poema publicado no blog; compare as iniciais dela com o padrão do endereço de e-mail da página de contratação.

## Quatro flags no site

Procure as flags nos seguintes pontos, sem depender de enumeração agressiva:

1. Metadados da página **We are hiring**. Inspecione o HTML ou entre no painel do CMS com o e-mail inferido e a senha encontrada em `robots.txt`.
2. Atributos do campo de busca, especialmente o texto do `placeholder` no HTML.
3. Página pública de autor associada às publicações.
4. Metadados da outra publicação do blog.

As respostas têm formato `THM{...}`. Copie os valores exatamente como aparecem; letras, números e sinais de pontuação importam.

## Acesso Windows e administrador

O serviço de área de trabalho remota permite testar as credenciais obtidas no site. Use o nome curto do administrador do blog como usuário local, sem prefixo de domínio:

```bash
xfreerdp /v:"$IP" /u:<USUARIO_LOCAL> /p:'<SENHA_ENCONTRADA>'
```

No desktop da conta inicial, leia `user.txt`. Ative a exibição de arquivos ocultos e procure o diretório de backup na unidade `C:`. O arquivo de restauração contém uma credencial de administrador, mas seu acesso depende das permissões NTFS: examine **Propriedades → Segurança** e conceda leitura à conta local usada no RDP dentro do laboratório. Leia a credencial, acesse a área do usuário `Administrator` com ela e procure `root.txt` no desktop.

Envie as respostas na sala uma por vez, confirme os 100% e encerre a Lab Machine.

## Referência complementar

- [Análise de Anthem por Jasper Alblas](https://www.jalblas.com/blog/tryhackme-anthem-walkthrough/) — percurso detalhado pela interface do CMS e pelas permissões do arquivo de backup.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Análise web - executar Nmap | Sem resposta; clique em **Check** |
| - | 2 | Porta web | `...` |
| - | 3 | Porta RDP | `33...` |
| - | 4 | Possível senha em página para crawlers | `Umb...` |
| - | 5 | CMS | `umb...` |
| - | 6 | Domínio | `ant...` |
| - | 7 | Nome do administrador | `Sol...` |
| - | 8 | E-mail do administrador | `SG@...` |
| - | 9 | Flag 1 | `THM{L0L...}` |
| - | 10 | Flag 2 | `THM{G!T...}` |
| - | 11 | Flag 3 | `THM{L0L...}` |
| - | 12 | Flag 4 | `THM{AN0...}` |
| - | 13 | Usuário e senha da máquina | Sem resposta; clique em **Check** |
| - | 14 | user.txt | `THM{N00...}` |
| - | 15 | Senha do administrador | `Cha...` |
| - | 16 | root.txt | `THM{Y0U...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
