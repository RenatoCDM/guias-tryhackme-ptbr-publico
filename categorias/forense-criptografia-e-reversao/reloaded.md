# REloaded

Sala: [REloaded](https://tryhackme.com/room/reloaded) · Categoria: Challenge

## Preparação

Cada nível fornece um executável PE de Windows. Baixe os arquivos separadamente, identifique-os com `file` e comece por `strings`. Use Ghidra ou radare2 para seguir referências e fluxos condicionais. A análise estática pode ser feita na Kali; execute os binários apenas em ambiente de teste apropriado.

## Resolução

### Pergunta 1 - Level 0

Execute `strings Level-0.exe | grep -E '.{10,100}'` e procure uma sequência com o formato esperado pela sala. Confira no descompilador que ela é usada pela função principal, sem transformação adicional, antes de copiá-la.

Resposta: `L3v...`

### Pergunta 2 - Level 1

Em `Level-1.exe`, encontre a mensagem sobre o “lucky number” e siga suas referências cruzadas no Ghidra. A condição compara a entrada a um inteiro codificado em hexadecimal; converta esse literal para decimal e envie o número decimal.

Resposta: `1...`

### Pergunta 3 - Level 2

No `Level-2.exe`, procure a mensagem de sucesso que menciona L4 e siga a referência até a rotina de validação. Inspecione como a variável local é preenchida, considerando a ordem little-endian de cada constante, e reconstrua o texto exigido antes da comparação.

Resposta: `L3_...`

### Pergunta 4 - Instrução

Na mesma rotina do Level 2, identifique o salto condicional que envia o fluxo para o ramo de falha. Faça uma cópia do binário e teste a hipótese alterando somente esse salto no Ghidra para executar o ramo de sucesso. A resposta é o mnemônico da instrução condicional original, não a instrução colocada no patch.

Resposta: `J...`

### Pergunta 5 - Level 3

Em `Level-3.exe`, siga a referência da string `Rooted !!!` até a função que chama `strcmp`. Observe a rotina que monta bytes em uma variável local e aplica XOR; inspecione a memória antes da comparação ou reproduza o laço em Python para obter a entrada aceita. Preserve o formato e a capitalização do texto.

Resposta: `THM...`

### Pergunta 6 - Level 4

No `Level-4.exe`, siga referências de `printf` até a função que transforma um buffer por XOR com `0x37` ou com o índice do byte. Inspecione as instruções que inicializam o buffer **antes** da transformação: constantes little-endian na pilha compõem a frase pedida. Reordene os bytes, mantenha os espaços e copie inclusive a grafia exibida pelo programa.

Resposta: `Ala...`

Confirme as respostas de todos os níveis e exclua os executáveis temporários ao terminar.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os procedimentos estão no próprio texto.
