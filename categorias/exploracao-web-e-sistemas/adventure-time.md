# Adventure Time

Sala: [Adventure Time](https://tryhackme.com/room/adventuretime) · Categoria: Challenge

## Entrada e primeira conta

1. Inicie a Lab Machine e enumere todas as portas. Baixe as imagens do FTP e examine metadados com `exiftool`. Inspecione o site HTTPS e seus caminhos recursivamente; as pistas complementam as imagens.
2. Conecte-se ao serviço de perguntas na porta `31337` e resolva a primeira palavra mágica a partir das pistas coletadas. O serviço revela a conta e senha iniciais de SSH. Entre na máquina e leia a primeira flag no diretório do usuário.

## Pistas entre usuários

3. Examine o arquivo `mbox` da primeira conta. Ele aponta para uma mensagem e um desafio de cifra. Localize o arquivo mencionado e resolva a palavra cifrada para receber a senha de `marceline`. Use `su` e leia a segunda flag.
4. Na casa de `marceline`, o arquivo de segredo parece binário, mas usa a linguagem esotérica **Spoon**. Decodifique a sequência e envie a nova palavra mágica ao serviço da porta `31337`. Ele fornece a senha de `peppermint-butler`; entre nessa conta e leia a terceira flag.
5. Encontre `butler-1.jpg` e as duas pistas de senha em arquivos de texto pertencentes a `peppermint-butler`. Use a primeira senha no `steghide` para extrair um ZIP da imagem e a segunda para abrir o ZIP. O diário resultante contém um padrão parcial da senha de `gunter`. Monte uma lista curta de palavras que completam o padrão e teste apenas essa conta no SSH; depois leia a quarta flag.

## Código de BMO

6. Enumere arquivos SUID e versões. O Exim 4.90_1 é a pista de elevação; confira sua configuração local e o serviço SMTP vinculado a `127.0.0.1:60000`. Estude a CVE-2019-10149 e adapte a prova de conceito à porta observada antes de executá-la no laboratório.
7. Com privilégio de root, procure o arquivo referente ao projeto BMO e leia o código de reinicialização pedido na quinta pergunta. Encerre a máquina e elimine os arquivos temporários de esteganografia e listas de senha.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Content of flag1 | `try...` |
| - | 2 | Content of flag2 | `try...` |
| - | 3 | Content of flag3 | `try...` |
| - | 4 | Content of flag4 | `try...` |
| - | 5 | Content of flag5 | `try...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
