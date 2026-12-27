# Reversing ELF

- Sala: [TryHackMe - Reversing ELF](https://tryhackme.com/room/reverselfiles)
- Categoria: forense, criptografia e reversão
- Técnicas: `file`, `strings`, Base64, GDB e análise de comparações.

## Preparação

Baixe os oito executáveis da sala e analise-os na Kali local. Comece cada um com `file`, `strings` e `objdump -d`. Alguns são ELF de 32 bits e podem exigir bibliotecas de compatibilidade. Execute somente as amostras da sala em ambiente controlado.

## Resolução

### Pergunta 1 - Crackme1, flag

Torne `crackme1` executável, execute-o na Kali de análise e leia a saída padrão. Confira a string completa impressa pelo programa antes de enviá-la.

Resposta: `fla...`

### Pergunta 2 - Crackme2, senha

Execute `strings crackme2` e procure a senha em texto puro perto das mensagens de uso e de sucesso. Confirme no descompilador que a rotina principal compara o argumento de linha de comando a essa string; envie somente a senha, não a flag.

Resposta: `sup...`

### Pergunta 3 - Crackme2, flag

Passe a senha da pergunta anterior como argumento de `./crackme2`. O ramo de sucesso imprime uma flag; copie a saída sem a mensagem adicional do programa.

Resposta: `fla...`

### Pergunta 4 - Crackme3, flag

Em `strings crackme3`, localize a sequência Base64 usada pela rotina de validação. Decodifique-a com `printf '%s' '<TEXTO_BASE64>' | base64 -d` e copie o texto resultante.

Resposta: `f0r...`

### Pergunta 5 - Crackme4, senha

Abra `crackme4` no GDB com `gdb -q ./crackme4`, coloque um breakpoint em `strcmp` e execute o programa com uma entrada de teste. Na parada, inspecione os argumentos da comparação (`x/s $rdi` e `x/s $rsi` em x86-64; na pilha em x86 de 32 bits). A string construída em memória pelo programa é a senha pedida.

Resposta: `my_...`

### Pergunta 6 - Crackme5, entrada

No `crackme5`, pare em `strncmp` usando GDB ou intercepte a função com uma biblioteca local via `LD_PRELOAD`. Compare os dois buffers passados à função e anote a entrada esperada, inclusive maiúsculas e pontuação. Se o ELF for de 32 bits, use os argumentos na pilha em vez dos registradores de x86-64.

Resposta: `Ofd...`

### Pergunta 7 - Crackme6, senha

Desmonte `my_secure_test` com `objdump -d crackme6` ou Ghidra. Leia os operandos imediatos das instruções `cmp` em ordem e converta cada byte hexadecimal para ASCII; a sequência forma a senha.

Resposta: `133...`

### Pergunta 8 - Crackme7, flag

Use `r2 -A crackme7`, `afl`, `axt sym.giveFlag` e `pdf @ main` para localizar a condição que chama `giveFlag`. Converta a constante comparada de hexadecimal para decimal e use esse número na opção de menu do programa. A saída do ramo liberado contém a flag.

Resposta: `fla...`

### Pergunta 9 - Crackme8, flag

Localize em Ghidra ou radare2 a comparação que protege `giveFlag`. No GDB, pare imediatamente antes dela e atribua ao registrador da comparação o valor imediato esperado (`set $eax = VALOR`, após confirmar o registrador na instrução). Continue a execução e leia a flag impressa.

Resposta: `fla...`

Confira 100% na sala e remova os downloads temporários.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referência

- [Análise técnica de Reversing ELF](https://www.burso.eu/docs/academy/thm/reversing-elf/).
