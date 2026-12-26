# kiba

Sala: [kiba](https://tryhackme.com/room/kiba) · Categoria: Challenge

1. Inicie a Lab Machine, aguarde a configuração dos serviços e enumere as portas. O Kibana fica na porta `5601`. Consulte a versão no painel ou nos arquivos da instalação.
2. Pesquise as vulnerabilidades da versão identificada do painel e encontre a falha da interface Timelion que permite execução de código. Registre a técnica e a CVE exibidas no aviso para as perguntas da sala. Revise o payload de prova de conceito antes de usá-lo e configure o endereço da interface VPN da Kali para receber um shell.
3. Com acesso como o usuário da aplicação, leia `user.txt` em seu diretório. Use `man capabilities` e a ajuda da ferramenta de consulta de capabilities para localizar a opção de busca recursiva; execute-a a partir de `/` e descarte erros de permissão.
4. Analise o executável Python localizado em `.hackmeplease`: ele possui `cap_setuid`. Invoque esse binário para chamar `os.setuid(0)` e abrir um shell. Confirme `id` e leia `/root/root.txt`.
5. Encerre a VM e limpe arquivos temporários do exploit.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Q1 - técnica | `pro...` |
| - | 2 | Q2 - versão | `6.5...` |
| - | 3 | Q3 - CVE | `CVE...` |
| - | 4 | Q4 - flag do usuário | `THM{1s_...}` |
| - | 5 | Q5 | Sem resposta; clique em **Check** |
| - | 6 | Q6 - comando | `get...` |
| - | 7 | Q7 - flag de root | `THM{pr1...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
