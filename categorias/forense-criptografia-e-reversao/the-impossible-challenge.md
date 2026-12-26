# The Impossible Challenge

Sala: [The Impossible Challenge](https://tryhackme.com/room/theimpossiblechallenge) · Challenge · Medium

A sala combina uma pista com várias codificações e texto Unicode invisível. Não é preciso iniciar AttackBox ou Lab Machine. Faça o download do ZIP em **Download Task Files**; ele contém `flag.txt`, protegido por senha.

## 1. Decodificar a pista visível

Copie a sequência que aparece depois de “Download the file, and find the Flag!”. No [CyberChef](https://gchq.github.io/CyberChef/), aplique nesta ordem:

1. **ROT13**;
2. **ROT47**;
3. **From Hex**, tratando os pares como bytes;
4. **From Base64**.

A mensagem final aponta para o próprio texto visível na página. Observe a descrição curta da sala, perto de `Hmm`. Ela contém caracteres Unicode sem largura antes e depois dessas três letras. Uma seleção feita apenas com o mouse pode deixar parte deles de fora.

## 2. Extrair os caracteres invisíveis

Na página da sala, abra o console das ferramentas de desenvolvedor do navegador e execute o trecho abaixo. Ele encontra o menor elemento de texto que contém `Hmm` e os caracteres ocultos, então copia seu conteúdo integral. O número esperado na versão analisada é **163 caracteres**: três visíveis e 160 invisíveis.

```javascript
const descricao = [...document.querySelectorAll('*')]
  .filter((el) => el.childElementCount === 0)
  .map((el) => el.textContent ?? '')
  .find((texto) => texto.includes('Hmm') && /[\u200c\u200d\u202c\ufeff]/u.test(texto));

if (!descricao) throw new Error('Descrição com caracteres ocultos não encontrada');
console.log(`Caracteres na descrição: ${descricao.length}`);
copy(descricao);
```

Na Kali local, crie uma pasta de trabalho fora do repositório e coloque nela o ZIP baixado. Execute `cat > descricao.txt`, cole o texto copiado e pressione **Ctrl+D**; isso grava os caracteres sem depender da visualização do editor. Os caracteres invisíveis se perdem se um editor normalizar ou limpar o texto; se o decodificador reclamar da quantidade, copie novamente diretamente do navegador. Na pasta de trabalho, use o [script auxiliar](scripts/decodificar_the_impossible.py) do clone do repositório para interpretar a mensagem, ajustando `REPO` ao seu caminho:

```bash
REPO="$HOME/guias-tryhackme-ptbr-publico"
python3 "$REPO/categorias/forense-criptografia-e-reversao/scripts/decodificar_the_impossible.py" descricao.txt
```

O script reconhece `U+200C`, `U+200D`, `U+202C` e `U+FEFF` como dígitos 0 a 3, respectivamente. Cada grupo de oito dígitos em base 4 forma um caractere UTF-16. A saída informa a senha do ZIP após o texto `password is`; anote somente a parte da senha.

## 3. Ler o arquivo e enviar a flag

Confira o nome do ZIP baixado e liste seu conteúdo sem extrair arquivos:

```bash
unzip -l Impossible_*.zip
```

Leia `flag.txt` usando a senha obtida na etapa anterior. A opção `-p` envia o conteúdo para a tela, sem criar uma cópia do arquivo:

```bash
unzip -p -P '<SENHA_OBTIDA>' Impossible_*.zip flag.txt
```

Envie apenas a flag encontrada na pergunta da tarefa 1. Confirme que a sala foi concluída e apague o ZIP e `descricao.txt` quando terminar.

## Resposta

Flag: `THM{Zer...}` (valor de `flag.txt`).

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | flag is in the format THM{} | `THM{Zer...}` |

## Arquivos auxiliares

| Arquivo | Finalidade |
| --- | --- |
| [decodificar_the_impossible.py](scripts/decodificar_the_impossible.py) | Lê a descrição preservada em UTF-8 e converte os caracteres de largura zero em uma mensagem. |
