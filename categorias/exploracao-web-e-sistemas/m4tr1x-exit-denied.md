# M4tr1x: Exit Denied

- Sala: [TryHackMe — M4tr1x: Exit Denied](https://tryhackme.com/room/m4tr1xexitdenied)
- Categoria: exploração web e sistemas
- Técnicas: enumeração de fórum MyBB, GPG, sessão por cookie, SSH-TOTP e SUID Pandoc.

## Reconhecimento e acesso ao fórum

Varra os serviços com `nmap -sV -sC IP`. O HTTP apresenta um fórum MyBB. Crie uma conta no laboratório e acompanhe as mensagens do usuário White Rabbit e de Will. O tópico de bug bounty conduz a `/bugbountyHQ`; o código-fonte dessa página aponta para `/reportPanel.php`. Inspecione os comentários do painel e os nomes no `memberlist.php`. A lista de usuários e as pistas de senha permitem testar credenciais do fórum. Trabalhe somente com os alvos e contas do laboratório.

### Tarefa 1, pergunta 1 - Follow the white rabbit

Depois de registrar uma conta, siga as mensagens de White Rabbit e Will até o tópico de bug bounty. Esta etapa só pede confirmar a enumeração do fórum.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 1, pergunta 2 - Where did that white rabbit lead you to?

Abra `/bugbountyHQ` e inspecione seu código-fonte. Copie a rota do painel de relatórios indicada no HTML, incluindo a barra inicial.

Resposta: `/re...`

### Tarefa 1, pergunta 3 - Determine which vulnerability is the most appropriate

Compare o comportamento do painel de relatórios, os comentários HTML e as contas da lista de membros. Registre a hipótese de exploração no laboratório; a pergunta é apenas uma confirmação.

Resposta: Sem resposta; clique em **Check**.

O perfil de ArnoldBagger menciona o plugin `modManagerv2` e a pasta `/devBuilds`. Baixe o plugin e `p.txt.gpg`. Analise o código do plugin e as informações sobre o Keymaker antes de tentar a senha do arquivo GPG.

### Tarefa 1, pergunta 4 - nome do plugin

No perfil de ArnoldBagger, copie o nome do plugin vinculado a `/devBuilds` e confira que o arquivo correspondente pode ser baixado.

Resposta: `mod...`

### Tarefa 1, pergunta 5 - arquivo criptografado

Liste os arquivos em `/devBuilds` e copie o nome do arquivo com extensão `.gpg` citado no perfil.

Resposta: `p.t...`

## Arquivo GPG e banco de dados

O caminho binário associado ao Keymaker leva a uma página cujo código-fonte contém seis letras latinas. Gere suas permutações com `itertools.permutations` e grave uma senha por linha. Converta o arquivo com `gpg2john` e teste essa lista com John. A mensagem decifrada fornece credenciais MySQL.

### Tarefa 1, pergunta 6 - destino indicado pelo Keymaker

Siga a pista binária ligada ao Keymaker, converta-a para caracteres e abra a rota resultante. Confirme as seis letras no código-fonte dessa página antes de registrar seu caminho.

Resposta: `/01...`

### Tarefa 1, pergunta 7 - Did you try cracking the file?

Gere as permutações, execute `gpg2john` e teste a lista no John. Confirme que a mensagem GPG abre e traz credenciais MySQL; esta pergunta não pede texto.

Resposta: Sem resposta; clique em **Check**.

Conecte ao banco de dados do laboratório; dependendo do cliente, use `--ssl=0`. Inspecione os bancos e a tabela `members` de `modManagerv2` para recuperar a `login_key` de Ellie. No MyBB, o cookie `mybbuser` combina `<uid>_<login_key>`. A conta BlackCat tem acesso aos anexos técnicos: use a chave correspondente somente dentro do fórum do laboratório e consulte `DevTools.zip` e `testing.zip`.

### Tarefa 1, pergunta 8 - login_key de Ellie

Com as credenciais decifradas, consulte a tabela `members` de `modManagerv2`, filtre o registro de Ellie e copie somente a coluna `login_key`. Confira que o valor pertence à mesma usuária do fórum.

Resposta: `G9K...`

## SSH-TOTP e acesso local

Os anexos descrevem `SSH-TOTP`, uma autenticação temporária baseada em três segredos e horários sincronizados. Examine `timeSimulatorClient` e `ntp_syncer.py` e extraia os segredos da imagem de teste. O usuário SSH é `architect`.

### Tarefa 1, pergunta 9 - algoritmo secreto

Abra os anexos `DevTools.zip` e `testing.zip` obtidos com a sessão do fórum. O nome do algoritmo de autenticação aparece na documentação e no cliente de simulação; copie a sigla.

Resposta: `SSH...`

Para reproduzir o algoritmo, crie cinco horários virtuais a partir do UTC com os deslocamentos `+4h43m`, `+13h55m`, `+9h19m`, `+1h06m` e `-5h18m`; represente cada horário como inteiro `DDHHMM`. Para cada combinação de três horários, multiplique os inteiros, aplique XOR com cada segredo e calcule SHA-256 da representação decimal do resultado. A senha candidata é `hexdigest()[22:44]`. Isso produz 30 candidatos por minuto. Sincronize ao início do minuto e teste com poucas conexões paralelas (cinco funcionaram), pois muitas conexões simultâneas provocam rejeição no SSH. Ao autenticar, leia `~/user.txt`.

### Tarefa 1, pergunta 10 - SSH login

Gere os candidatos temporais conforme o algoritmo acima e teste-os na conta `architect` no início do minuto. Confirme que a sessão SSH abriu; a pergunta só pede marcar o acesso.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 1, pergunta 11 - user flag

Na sessão SSH autenticada, confirme `whoami` como `architect` e leia `cat ~/user.txt`. Copie a flag integral.

Resposta: `fL4...`

## Escalada e provas finais

Liste binários SUID com `find / -perm -4000 -type f 2>/dev/null`. O Pandoc pode escrever arquivos de saída em locais protegidos. No laboratório, crie um arquivo de texto temporário com uma regra `sudoers` para `architect` e use o Pandoc SUID para gravá-lo em `/etc/sudoers.d/`:

```sh
printf 'architect ALL=(ALL) NOPASSWD:ALL\n' > /tmp/regra-sudo
/usr/bin/pandoc -f markdown -t plain /tmp/regra-sudo -o /etc/sudoers.d/architect-lab
sudo -n id
```

Depois das verificações, remova `/etc/sudoers.d/architect-lab` e `/tmp/regra-sudo`. A versão do Pandoc desta máquina aceita `-f markdown -t plain`; `-f plain` falha.

A prova de root é gerada por um script em `/etc` cujo nome começa com hífens. Leia seu código e execute-o pelo caminho completo. Se faltar o módulo Python `progress`, a expressão que forma a flag pode ser avaliada separadamente sem alterar a máquina. O arquivo `/etc/bigpaul.txt` guarda a expressão do PIN ACP; interprete `@` como XOR entre os dois primeiros números e some o terceiro. A prova web pode ser obtida no fórum como administrador ou no cache MyBB em `/var/lib/mysql/mybb/mybb_datacache.MYD` com `strings`. Atenção aos caracteres parecidos com `I`, `l`, `|` e `1` antes de submeter a resposta.

### Tarefa 1, pergunta 12 - root flag

Após confirmar `sudo -n id`, leia o script de prova em `/etc` usando `--` ou o caminho completo para lidar com seu nome iniciado por hífens. Execute a geração da flag e confira a saída; se o módulo `progress` faltar, avalie somente a expressão de composição indicada no próprio script.

Resposta: `Fla...`

### Tarefa 1, pergunta 13 - admin's ACP pin

Leia `/etc/bigpaul.txt`, interprete o operador `@` como XOR dos dois primeiros números e some o terceiro. Calcule a expressão, confira os dígitos e copie o PIN resultante.

Resposta: `718...`

### Tarefa 1, pergunta 14 - web flag

Entre como administrador no fórum ou examine o cache MyBB com `strings /var/lib/mysql/mybb/mybb_datacache.MYD`. Localize a flag web e verifique cuidadosamente caracteres semelhantes antes da submissão.

Resposta: `fL4...`

## Referências

- [Análise da cadeia de exploração](https://www.news4hackers.com/m4tr1x-exit-denied-tryackme-walkthrough/)
- [Descrição da etapa SSH-TOTP](https://medium.com/@nikhil.jastervalia/i-spent-6-hours-inside-the-matrix-heres-how-i-escaped-tryhackme-m4tr1x-writeup-01d65e4c07c3)

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
