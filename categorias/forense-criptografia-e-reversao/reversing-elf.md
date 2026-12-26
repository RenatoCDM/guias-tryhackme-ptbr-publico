# Reversing ELF

- Sala: [TryHackMe — Reversing ELF](https://tryhackme.com/room/reverselfiles)
- Categoria: forense, criptografia e reversão
- Técnicas: `file`, `strings`, Base64, GDB, `LD_PRELOAD` e análise de comparações.

Baixe os oito executáveis da sala e analise-os na Kali local. Comece cada um com `file`, `strings`, `objdump -d` e uma execução controlada. Alguns são ELF de 32 bits e podem exigir bibliotecas de compatibilidade na Kali.

| Binário | Método para encontrar a resposta |
| --- | --- |
| `crackme1` | Execute o arquivo: ele imprime a flag diretamente. |
| `crackme2` | `strings` mostra a senha em texto puro; passe-a como argumento para imprimir a flag. |
| `crackme3` | `strings` revela um texto Base64; decodifique com `base64 -d`. |
| `crackme4` | A senha é montada em memória. Coloque breakpoint no `strcmp` com GDB e inspecione os argumentos (`x/s`). |
| `crackme5` | Intercepte `strncmp` com uma biblioteca local via `LD_PRELOAD` para imprimir os dois argumentos comparados. |
| `crackme6` | Desmonte `my_secure_test` e converta os operandos imediatos das instruções `cmp` de hexadecimal para ASCII. |
| `crackme7` | Localize a chamada de `giveFlag` em radare2 e converta a constante comparada antes dela para decimal; use esse número no menu. |
| `crackme8` | Localize a comparação que protege `giveFlag`. Em GDB, pare antes dela e atribua ao registrador `eax` a constante esperada para seguir o ramo de sucesso. |

Para os binários 4 e 8, use `gdb -q ./crackmeN`; para 7 e 8, `r2 -A crackmeN`, `afl`, `axt sym.giveFlag` e `pdf @ main` ajudam a seguir o fluxo. Guarde as respostas apenas no laboratório. Após conferir 100%, remova os downloads temporários.

Nesta rodada, as nove respostas foram aceitas na plataforma. Os métodos para os binários não executados localmente foram conferidos com a [análise técnica de Reversing ELF](https://www.burso.eu/docs/academy/thm/reversing-elf/).

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Crackme1, flag | `fla...` |
| - | 2 | Crackme2, senha | `sup...` |
| - | 3 | Crackme2, flag | `fla...` |
| - | 4 | Crackme3, flag | `f0r...` |
| - | 5 | Crackme4, senha | `my_...` |
| - | 6 | Crackme5, entrada | `Ofd...` |
| - | 7 | Crackme6, senha | `133...` |
| - | 8 | Crackme7, flag | `fla...` |
| - | 9 | Crackme8, flag | `fla...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
