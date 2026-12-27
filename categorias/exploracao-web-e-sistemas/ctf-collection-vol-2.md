# CTF collection Vol.2

Guia da sala [CTF collection Vol.2](https://tryhackme.com/room/ctfcollectionvol2). Os vinte easter eggs ficam em um único servidor web e podem ser resolvidos em qualquer ordem. Inicie somente a Lab Machine; a Kali local conectada à VPN substitui a AttackBox. Troque `<IP>` pelo endereço exibido na sala. As flags seguem `THM{...}`, mas este guia não publica seus valores.

O site contém imagens piscantes. Se necessário, desative o estilo de fundo no navegador ou trabalhe com o HTML obtido por `curl`.

### Tarefa 1, pergunta 1 - nota do autor

Leia a nota introdutória da sala antes de iniciar a procura dos easter eggs. Esta pergunta só pede confirmação.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 1 - Easter 1

Leia `http://<IP>/robots.txt`. Converta a sequência de pares hexadecimais para ASCII.

Resposta: `THM{4u7...}`

### Pergunta 2 - Easter 2

Decodifique repetidamente a entrada `Disallow` do mesmo arquivo. Faça URL decode quando aparecer `%3D`. O resultado indica uma pasta oculta; examine o HTML e o texto branco sobre branco.

Resposta: `THM{f4l...}`

### Pergunta 3 - Easter 3

Enumere diretórios com `gobuster` ou `ffuf`. Abra `/login/` e procure o parágrafo oculto no código fonte.

Resposta: `THM{y0u...}`

### Pergunta 4 - Easter 4

Envie o formulário de `/login/` para um arquivo de requisição e teste os parâmetros com `sqlmap -r <REQUISICAO> --dbs`. Enumere a base da sala, as tabelas e a coluna cujo nome referencia o quarto egg.

Resposta: `THM{1nj...}`

### Pergunta 5 - Easter 5

Na mesma base, examine a tabela de usuários. Identifique o formato do hash da senha, recupere-a com uma lista local e faça login para revelar o egg seguinte.

Resposta: `THM{wh4...}`

### Pergunta 6 - Easter 6

Leia os cabeçalhos de resposta da página principal com `curl -sSI http://<IP>/`; há um cabeçalho personalizado.

Resposta: `THM{l37...}`

### Pergunta 7 - Easter 7

Observe o cookie `Invited`. Repita a requisição com valor `1` e compare a resposta.

Resposta: `THM{w3l...}`

### Pergunta 8 - Easter 8

A página menciona iPhone e Safari. Envie um `User-Agent` de Safari 13 em iOS 13.1.2 ao caminho `/iphone/` ou à página principal.

Resposta: `THM{h3y...}`

### Pergunta 9 - Easter 9

O botão vermelho passa por `/ready/` antes de redirecionar. Leia o HTML da resposta intermediária sem seguir o redirecionamento.

Resposta: `THM{60n...}`

### Pergunta 10 - Easter 10

Abra `/free_sub/` com `Referer: tryhackme.com`; o servidor confia nesse cabeçalho controlado pelo cliente.

Resposta: `THM{50r...}`

### Pergunta 11 - Easter 11

No formulário de jantar, a opção desejada não aparece na lista. Envie `dinner=egg&submit=submit` diretamente por POST.

Resposta: `THM{366...}`

### Pergunta 12 - Easter 12

Inspecione `jquery-9.1.2.js`, incluído na página principal. A função `ahem()` converte pares hexadecimais em texto.

Resposta: `THM{h1d...}`

### Pergunta 13 - Easter 13

Siga o fluxo do botão vermelho até a página final e leia o egg apresentado após o redirecionamento.

Resposta: `THM{1_c...}`

### Pergunta 14 - Easter 14

No HTML principal, há uma imagem PNG `data:image/png;base64,...` dentro de comentário. Decodifique a imagem numa cópia local e abra-a.

Resposta: `THM{d1r...}`

### Pergunta 15 - Easter 15

Em `/game1/`, envie o alfabeto como tentativa para mapear caracteres aos números do jogo. Decodifique a sequência proposta e envie a palavra resultante.

Resposta: `THM{ju5...}`

### Pergunta 16 - Easter 16

Em `/game2/`, envie os três parâmetros `button1`, `button2` e `button3` no mesmo POST, junto de `submit`.

Resposta: `THM{73m...}`

### Pergunta 17 - Easter 17

Examine a função JavaScript associada ao botão do gato. Há uma sequência binária com um dígito desalinhado; ajuste o alinhamento e decodifique os bytes antes de ler o egg.

Resposta: `THM{j5_...}`

### Pergunta 18 - Easter 18

A página pede uma resposta afirmativa. Envie o cabeçalho HTTP `egg: Yes` à página principal.

Resposta: `THM{70n...}`

### Pergunta 19 - Easter 19

Abra `/small/` e inspecione `small.png` em tamanho natural. A imagem de dois pixels de altura é quase invisível na página.

Resposta: `THM{700...}`

### Pergunta 20 - Easter 20

O rodapé do site fornece usuário e senha para um POST à raiz `/`. Use os nomes de parâmetros `username` e `password` como aparecem na dica.

Resposta: `THM{17_...}`

Exemplos de requisições para os desafios de cabeçalho e formulário:

```bash
curl -sSI "http://<IP>/"
curl -sS -H 'Cookie: Invited=1' "http://<IP>/"
curl -sS -H 'Referer: tryhackme.com' "http://<IP>/free_sub/"
curl -sS -X POST -d 'dinner=egg&submit=submit' "http://<IP>/"
curl -sS -H 'egg: Yes' "http://<IP>/"
curl -sS -X POST -d 'button1=button1&button2=button2&button3=button3&submit=submit' "http://<IP>/game2/"
```

Faça as submissões com alguns segundos de intervalo e confira **Correct Answer** para cada egg. Depois da tela de conclusão em 100%, encerre a Lab Machine e remova eventuais arquivos temporários da análise.


## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
