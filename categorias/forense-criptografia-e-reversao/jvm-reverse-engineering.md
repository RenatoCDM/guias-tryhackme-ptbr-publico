# JVM Reverse Engineering

[Sala na TryHackMe](https://tryhackme.com/room/jvmreverseengineering) · Challenge · bytecode Java, `javap`, ASM e ofuscação

## Preparação

Baixe os arquivos `.class` e `.jar` de cada tarefa e trabalhe na Kali local com um JDK. Não é preciso iniciar Lab Machine. Se `javap` não estiver no `PATH`, invoque-o por `java -m jdk.jdeps/com.sun.tools.javap.Main`. Execute os programas originais apenas para validar uma senha obtida pela análise.

## Resolução

### Tarefa 1, pergunta 1 - Read the above text

Leia os conceitos de pilha e bytecode apresentados na introdução. Este campo só registra a leitura.

Resposta: sem entrada; clique em **Check**.

### Tarefa 1, pergunta 2 - Consider the following bytecode: LDC 0 LDC 3 SWAP POP INEG Which value is now at the top of the stack?

Trace uma pilha de inteiros, instrução por instrução: cada `LDC` empilha, `SWAP` troca os dois valores superiores, `POP` descarta o topo e `INEG` inverte o sinal do inteiro que restou. Leia o valor final no topo e envie-o em decimal.

Resposta: `-...`

### Tarefa 1, pergunta 3 - Which opcode is used to get the XOR of two longs? (answer in lowercase)

Na [especificação de opcodes JVM](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-6.html), localize a operação XOR para operandos do tipo `long`. Diferencie-a da variante para `int` e copie o mnemônico em minúsculas.

Resposta: `l...`

### Tarefa 1, pergunta 4 - What does the -v flag on javap stand for? (answer in lowercase)

Execute `javap -help` e localize a descrição da opção `-v`. Envie somente a palavra inglesa usada para a saída detalhada, em minúsculas.

Resposta: `ver...`

### Tarefa 2, pergunta 1 - Find the name of the file that this class was compiled from (AKA Source File)

Execute `javap -v -c -p Main.class`. No fim da saída, leia o atributo `SourceFile`; copie o nome com extensão `.java`, não o nome do arquivo `.class` baixado.

Resposta: `Sec...`

### Tarefa 2, pergunta 2 - What is the super class of the Main class? (Using internal name format, i.e. /)

Na mesma saída de `javap -v`, localize `super_class` e resolva sua referência no constant pool. Use o nome interno da JVM, com barras `/` em vez de pontos entre os componentes.

Resposta: `jav...`

### Tarefa 2, pergunta 3 - What is the value of the local variable in slot 1 when the method returns? (In decimal format)

No bytecode de `Main.class`, acompanhe o controle de fluxo até `return`. Registre cada `istore_1` e `iinc` que afeta o slot 1, respeitando saltos e laços; o último valor armazenado antes do retorno é a resposta decimal.

Resposta: `...`

### Tarefa 3, pergunta 1 - What is the correct password

Execute `javap -c -v -p PasswordProtectedApplication.class` e siga a chamada a `String.equals`. A referência no constant pool identifica a constante comparada com a entrada; copie a string e confirme executando a classe com ela.

Resposta: `yxv...`

### Tarefa 4, pergunta 1 - What is the correct password?

Em `BasicStringObfuscation.class`, encontre a constante passada ao método `xor` e o ponto em que o resultado é comparado à entrada. Para cada caractere da constante, aplique XOR com `índice % 3` na ordem de leitura; teste a senha obtida no programa original.

Resposta: `aSc...`

### Tarefa 5, pergunta 1 - Read the above

Leia a explicação de manipulação avançada de bytecode. A tarefa não solicita texto; ela prepara as análises dos JARs seguintes.

Resposta: sem entrada; clique em **Check**.

### Tarefa 6, pergunta 1 - Find the correct password

Renomeie o download para `Advanced.jar`. Use `javap -c -p -classpath Advanced.jar 0` e `... 1` para examinar as duas classes. A classe `1` guarda strings cifradas no array estático `a`; `0.main` escolhe índice e chave. O método `1.a` aplica XOR baseado em `índice % 5` e nos hashes Java do nome da classe e do método chamador; `0.c` acrescenta outra camada. O [auxiliar AnalyzeAdvanced.java](scripts/jvm-reverse-engineering/AnalyzeAdvanced.java) reproduz essas etapas a partir do JAR:

```bash
java -cp Advanced.jar scripts/jvm-reverse-engineering/AnalyzeAdvanced.java
java -jar Advanced.jar '<SENHA_OBTIDA>'
```

Confirme a mensagem `Correct!` antes de enviar a senha.

Resposta: `Yaf...`

### Tarefa 7, pergunta 1 - What is the correct password?

Renomeie o download para `Extreme.jar`. O ZIP contém entradas duplicadas e CRCs falsos; use [inspect_extreme.py](scripts/jvm-reverse-engineering/inspect_extreme.py) para extrair apenas as classes reais. Compare o bytecode com o JAR anterior; chaves e transformações XOR mudaram. O [AnalyzeExtreme.java](scripts/jvm-reverse-engineering/AnalyzeExtreme.java) aplica as transformações da nova amostra:

```bash
python3 scripts/jvm-reverse-engineering/inspect_extreme.py Extreme.jar
java -m jdk.jdeps/com.sun.tools.javap.Main -c -p extreme_extract/4_0.class
java -m jdk.jdeps/com.sun.tools.javap.Main -c -p extreme_extract/7_1.class
java -cp Extreme.jar scripts/jvm-reverse-engineering/AnalyzeExtreme.java
java -jar Extreme.jar '<SENHA_OBTIDA>'
```

Use a senha que gera `Correct!`, não uma string intermediária.

Resposta: `TsV...`

Os comandos dos JARs pressupõem o diretório deste guia como diretório de trabalho. Apague downloads e classes extraídas ao terminar.

## Arquivos auxiliares

- [AnalyzeAdvanced.java](scripts/jvm-reverse-engineering/AnalyzeAdvanced.java) - decifra as duas camadas da tarefa 6 a partir do JAR.
- [inspect_extreme.py](scripts/jvm-reverse-engineering/inspect_extreme.py) - extrai as classes reais do ZIP adulterado.
- [AnalyzeExtreme.java](scripts/jvm-reverse-engineering/AnalyzeExtreme.java) - decifra a senha da tarefa 7 a partir do JAR.

## Referências complementares

- [Especificação dos opcodes JVM](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-6.html).
- [Análise por tarefa](https://siunam321.github.io/ctf/tryhackme/JVM-Reverse-Engineering/).
