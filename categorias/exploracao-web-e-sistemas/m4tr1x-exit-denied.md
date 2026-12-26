# M4tr1x: Exit Denied

- Sala: [TryHackMe — M4tr1x: Exit Denied](https://tryhackme.com/room/m4tr1xexitdenied)
- Categoria: exploração web e sistemas
- Técnicas: enumeração de fórum MyBB, GPG, sessão por cookie, SSH-TOTP e SUID Pandoc.

## Reconhecimento e acesso ao fórum

Varra os serviços com `nmap -sV -sC IP`. O HTTP apresenta um fórum MyBB. Crie uma conta no laboratório e acompanhe as mensagens do usuário White Rabbit e de Will. O tópico de bug bounty conduz a `/bugbountyHQ`; o código-fonte dessa página aponta para `/reportPanel.php`. Inspecione os comentários do painel e os nomes no `memberlist.php`. A lista de usuários e as pistas de senha permitem testar credenciais do fórum. Trabalhe somente com os alvos e contas do laboratório.

O perfil de ArnoldBagger menciona o plugin `modManagerv2` e a pasta `/devBuilds`. Baixe o plugin e `p.txt.gpg`. Analise o código do plugin e as informações sobre o Keymaker antes de tentar a senha do arquivo GPG.

## Arquivo GPG e banco de dados

O caminho binário associado ao Keymaker leva a uma página cujo código-fonte contém seis letras latinas. Gere suas permutações com `itertools.permutations` e grave uma senha por linha. Converta o arquivo com `gpg2john` e teste essa lista com John. A mensagem decifrada fornece credenciais MySQL.

Conecte ao banco de dados do laboratório; dependendo do cliente, use `--ssl=0`. Inspecione os bancos e a tabela `members` de `modManagerv2` para recuperar a `login_key` de Ellie. No MyBB, o cookie `mybbuser` combina `<uid>_<login_key>`. A conta BlackCat tem acesso aos anexos técnicos: use a chave correspondente somente dentro do fórum do laboratório e consulte `DevTools.zip` e `testing.zip`.

## SSH-TOTP e acesso local

Os anexos descrevem `SSH-TOTP`, uma autenticação temporária baseada em três segredos e horários sincronizados. Examine `timeSimulatorClient` e `ntp_syncer.py` e extraia os segredos da imagem de teste. O usuário SSH é `architect`.

Para reproduzir o algoritmo, crie cinco horários virtuais a partir do UTC com os deslocamentos `+4h43m`, `+13h55m`, `+9h19m`, `+1h06m` e `-5h18m`; represente cada horário como inteiro `DDHHMM`. Para cada combinação de três horários, multiplique os inteiros, aplique XOR com cada segredo e calcule SHA-256 da representação decimal do resultado. A senha candidata é `hexdigest()[22:44]`. Isso produz 30 candidatos por minuto. Sincronize ao início do minuto e teste com poucas conexões paralelas (cinco funcionaram), pois muitas conexões simultâneas provocam rejeição no SSH. Ao autenticar, leia `~/user.txt`.

## Escalada e provas finais

Liste binários SUID com `find / -perm -4000 -type f 2>/dev/null`. O Pandoc pode escrever arquivos de saída em locais protegidos. No laboratório, crie um arquivo de texto temporário com uma regra `sudoers` para `architect` e use o Pandoc SUID para gravá-lo em `/etc/sudoers.d/`:

```sh
printf 'architect ALL=(ALL) NOPASSWD:ALL\n' > /tmp/regra-sudo
/usr/bin/pandoc -f markdown -t plain /tmp/regra-sudo -o /etc/sudoers.d/architect-lab
sudo -n id
```

Depois das verificações, remova `/etc/sudoers.d/architect-lab` e `/tmp/regra-sudo`. A versão do Pandoc desta máquina aceita `-f markdown -t plain`; `-f plain` falha.

A prova de root é gerada por um script em `/etc` cujo nome começa com hífens. Leia seu código e execute-o pelo caminho completo. Se faltar o módulo Python `progress`, a expressão que forma a flag pode ser avaliada separadamente sem alterar a máquina. O arquivo `/etc/bigpaul.txt` guarda a expressão do PIN ACP; interprete `@` como XOR entre os dois primeiros números e some o terceiro. A prova web pode ser obtida no fórum como administrador ou no cache MyBB em `/var/lib/mysql/mybb/mybb_datacache.MYD` com `strings`. Atenção aos caracteres parecidos com `I`, `l`, `|` e `1` antes de submeter a resposta.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Follow the white rabbit (Enumerate, Enumerate, Enumerate!) | Sem resposta; clique em **Check** |
| 1 | 2 | Where did that white rabbit lead you to? | `/re...` |
| 1 | 3 | Determine which vulnerability is the most appropriate at this time. | Sem resposta; clique em **Check** |
| 1 | 4 | What is the name of that interesting plugin? | `mod...` |
| 1 | 5 | What is the name of that encrypted file that you found? | `p.t...` |
| 1 | 6 | Interesting... I believe only the keymaker could help you crack it. Find him. Where did he tell you to go to? | `/01...` |
| 1 | 7 | Did you try cracking the file? | Sem resposta; clique em **Check** |
| 1 | 8 | What is the login_key of Ellie? | `G9K...` |
| 1 | 9 | What is the name of that secret algorithm? (answer format: acronym) | `SSH...` |
| 1 | 10 | SSH login... | Sem resposta; clique em **Check** |
| 1 | 11 | What is the user flag? | `fL4...` |
| 1 | 12 | What is the root flag? | `Fla...` |
| 1 | 13 | What is the admin's ACP pin? | `718...` |
| 1 | 14 | What is the web flag? | `fL4...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referências

- [Análise da cadeia de exploração](https://www.news4hackers.com/m4tr1x-exit-denied-tryackme-walkthrough/)
- [Descrição da etapa SSH-TOTP](https://medium.com/@nikhil.jastervalia/i-spent-6-hours-inside-the-matrix-heres-how-i-escaped-tryhackme-m4tr1x-writeup-01d65e4c07c3)
