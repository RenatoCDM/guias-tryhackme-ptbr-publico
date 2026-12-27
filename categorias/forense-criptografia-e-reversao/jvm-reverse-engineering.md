# JVM Reverse Engineering

[Sala na TryHackMe](https://tryhackme.com/room/jvmreverseengineering) · Challenge · bytecode Java, `javap`, ASM e ofuscação

As tarefas usam arquivos `.class` e `.jar` para download; não é preciso iniciar máquina de laboratório. Trabalhe na Kali local com um JDK. O comando `javap` pode ser chamado por `java -m jdk.jdeps/com.sun.tools.javap.Main` quando o executável não estiver no `PATH`. Remova as cópias dos arquivos quando concluir a análise.

## Pilha e estrutura de classe

Na primeira tarefa, simule cada instrução da JVM em uma tabela: `LDC` empilha, `SWAP` troca os dois valores superiores, `POP` descarta o topo e `INEG` troca o sinal do inteiro. Consulte a lista de opcodes para achar a operação XOR de valores `long` e use `javap -help` para a opção de saída detalhada.

Descompile a classe da segunda tarefa com `javap -v -c -p Main.class`. O atributo `SourceFile` fornece o nome do fonte; o campo `super_class` está no formato interno com barras `/`. Para a variável local do slot 1, percorra o bytecode na ordem dos saltos e aplique cada `istore_1` e `iinc` até o `return`.

## Senhas e ofuscação

Na terceira tarefa, `javap -c -v -p PasswordProtectedApplication.class` expõe a constante passada a `String.equals`. Na quarta, `BasicStringObfuscation.class` compara a entrada com uma string transformada pelo método `xor`: para cada caractere da constante, aplique XOR com `índice % 3`. Execute o programa original com o resultado para verificar a mensagem de sucesso.

Nas tarefas 6 e 7, renomeie os downloads para `Advanced.jar` e `Extreme.jar`. Use `javap -c -p -classpath Advanced.jar 0` e `javap -c -p -classpath Advanced.jar 1` para entender a primeira amostra. A classe `1` guarda strings cifradas no array estático `a`; a chamada em `0.main` escolhe o índice e a chave. O método `1.a` aplica XOR conforme `índice % 5`, usando também o hash Java do nome da classe e do método chamador. A função `0.c` adiciona uma segunda camada baseada no índice. O auxiliar `AnalyzeAdvanced.java` lê o array e reproduz ambas as etapas sem incorporar a senha pronta:

```bash
java -cp Advanced.jar scripts/jvm-reverse-engineering/AnalyzeAdvanced.java
java -jar Advanced.jar '<SENHA_OBTIDA>'
```

O `Extreme.jar` contém entradas ZIP duplicadas e CRCs falsos nas classes; extração comum pode falhar. `inspect_extreme.py` lê os cabeçalhos locais e extrai apenas as classes reais para análise. Compare o bytecode de `0` e `1` com o primeiro JAR: a lógica de XOR e as chaves mudaram. O segundo auxiliar aplica as transformações dessa amostra:

```bash
python3 scripts/jvm-reverse-engineering/inspect_extreme.py Extreme.jar
java -m jdk.jdeps/com.sun.tools.javap.Main -c -p extreme_extract/4_0.class
java -m jdk.jdeps/com.sun.tools.javap.Main -c -p extreme_extract/7_1.class
java -cp Extreme.jar scripts/jvm-reverse-engineering/AnalyzeExtreme.java
java -jar Extreme.jar '<SENHA_OBTIDA>'
```

Os comandos acima pressupõem que você esteja no diretório deste guia e que os JARs baixados estejam ali. As senhas devem produzir `Correct!` no respectivo programa. Exclua os downloads e as classes extraídas depois da análise.

Valide cada candidato executando o programa original em ambiente isolado. As tarefas 1 e 5 têm apenas o botão **Check**, sem resposta textual.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Read the above text | Sem resposta; clicar **Check** |
| 1 | 2 | Consider the following bytecode: LDC 0 LDC 3 SWAP POP INEG Which value is now at the top of the stack? | `...` |
| 1 | 3 | Which opcode is used to get the XOR of two longs? (answer in lowercase) | `lx...` |
| 1 | 4 | What does the -v flag on javap stand for? (answer in lowercase) | `ver...` |
| 2 | 1 | Find the name of the file that this class was compiled from (AKA Source File) | `Sec...` |
| 2 | 2 | What is the super class of the Main class? (Using internal name format, i.e. /) | `jav...` |
| 2 | 3 | What is the value of the local variable in slot 1 when the method returns? (In decimal format) | `...` |
| 3 | 1 | What is the correct password | `yxv...` |
| 4 | 1 | What is the correct password? | `aSc...` |
| 5 | 1 | Read the above | Sem resposta; clicar **Check** |
| 6 | 1 | Find the correct password | `Yaf...` |
| 7 | 1 | What is the correct password? | `TsV...` |

## Arquivos auxiliares

- [`AnalyzeAdvanced.java`](scripts/jvm-reverse-engineering/AnalyzeAdvanced.java) — decifra as duas camadas da tarefa 6 a partir do JAR fornecido.
- [`inspect_extreme.py`](scripts/jvm-reverse-engineering/inspect_extreme.py) — extrai com segurança as classes reais do ZIP adulterado da tarefa 7.
- [`AnalyzeExtreme.java`](scripts/jvm-reverse-engineering/AnalyzeExtreme.java) — decifra a senha da tarefa 7 a partir do JAR fornecido.

## Referências complementares

- [Especificação dos opcodes JVM](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-6.html).
- [Análise por tarefa](https://siunam321.github.io/ctf/tryhackme/JVM-Reverse-Engineering/).
