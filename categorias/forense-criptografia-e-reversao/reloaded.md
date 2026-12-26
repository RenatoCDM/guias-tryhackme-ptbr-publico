# REloaded

Sala: [REloaded](https://tryhackme.com/room/reloaded) · Categoria: Challenge

Cada tarefa oferece um executável PE de Windows. Baixe os arquivos separadamente, identifique seu tipo com `file` e comece por `strings`. Use Ghidra ou radare2 quando as strings não revelarem a lógica. Os binários podem ser analisados estaticamente na Kali; execute-os apenas em ambiente de teste apropriado.

## Level 0 e Level 1

1. No Level 0, extraia strings com `strings Level-0.exe | grep -E '.{10,100}'`. Uma sequência com o formato esperado pela pergunta aparece no arquivo sem codificação adicional.
2. No Level 1, localize a string sobre o “lucky number” e siga suas referências cruzadas no descompilador. A rotina compara a entrada a um inteiro em hexadecimal; converta-o para decimal antes de responder.

## Level 2: desvio condicional

3. Procure a mensagem de sucesso que menciona L4 e siga a referência até a função de validação. O valor esperado é construído em uma variável local; analise a ordem dos bytes para recuperar o texto.
4. Examine o salto condicional que leva ao ramo de falha. Uma forma de testar a hipótese é fazer uma cópia do binário e alterar o salto no Ghidra para seguir o ramo de sucesso. Registre a instrução modificada na segunda pergunta do nível.

## Level 3 e Level 4

5. No Level 3, localize `Rooted !!!` e a função que prepara a senha antes do `strcmp`. A rotina monta bytes em uma variável local e aplica XOR. Observe a memória antes da transformação ou reproduza o laço em Python para identificar a entrada aceita.
6. No Level 4, a string impressa é transformada no próprio programa. Siga referências de `printf` até a função que percorre o buffer. Ela aplica XOR com `0x37` ou com o índice do byte, conforme uma função auxiliar. Para recuperar o texto original, inspecione a sequência de instruções que inicializa o buffer **antes** da chamada à transformação; os bytes estão distribuídos em constantes little-endian na pilha.
7. Envie as respostas de cada nível, confira o progresso da sala e exclua os executáveis temporários quando terminar.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Level 0 | `L3v...` |
| - | 2 | Level 1 | `17...` |
| - | 3 | Level 2 | `L3_...` |
| - | 4 | Instrução | `J...` |
| - | 5 | Level 3 | `THM...` |
| - | 6 | Level 4 | `Ala...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
