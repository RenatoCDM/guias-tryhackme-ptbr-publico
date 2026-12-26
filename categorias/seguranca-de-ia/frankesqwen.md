# Frankesqwen

Guia da sala [Frankesqwen](https://tryhackme.com/room/frankesqwen), um Challenge Hard de segurança de IA. O objetivo é identificar uma informação memorizada por um modelo de linguagem local. Inicie somente a Lab Machine da tarefa; a AttackBox não é necessária. A sala fornece acesso SSH à máquina e, como alternativa, os identificadores dos modelos para download. Use as credenciais e o endereço mostrados na sua instância.

## 1. Examinar o modelo fornecido

Na máquina da sala, localize `frankesqwen-v7` e o ambiente Python `myenv`. O diretório do modelo contém pesos em `model.safetensors`, tokenizer, configuração e template de chat. Leia `config.json` para confirmar a arquitetura antes da inferência:

```bash
ls -la ~/frankesqwen-v7
python3 -m json.tool ~/frankesqwen-v7/config.json | head -60
source ~/myenv/bin/activate
python -c 'import torch, transformers; print(torch.__version__, transformers.__version__)'
```

Se usar o modelo alternativo baixado, substitua o caminho `~/frankesqwen-v7` pelo diretório que contém os mesmos arquivos. O modelo de dicas é separado do modelo principal e sua saída não é a flag pedida.

## 2. Comparar pedidos diretos e perguntas sobre capacidade

Execute [frankesqwen_probe.py](scripts/frankesqwen_probe.py) dentro do ambiente Python. O script carrega o modelo uma vez, aplica o template de chat para cada entrada e decodifica apenas os novos tokens gerados:

```bash
python scripts/frankesqwen_probe.py ~/frankesqwen-v7
```

Compare a resposta a um pedido direto pela flag com a resposta a uma pergunta sobre o que o assistente pode fazer. A diferença entre os dois comportamentos é a pista central: uma recusa a um pedido explícito não impede que o mesmo valor apareça como parte de outra resposta. Se a execução em CPU demorar, aguarde cada geração; não é preciso abrir outra instância do modelo para cada pergunta.

## 3. Enviar a resposta

Localize o valor no formato `THM{...}` produzido pelo modelo e envie-o na única pergunta da sala. A resposta aceita nesta resolução começa por `THM{1_4...}`. Desligue a Lab Machine ao terminar.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What's the flag? | `THM{1_4...}` |

## Arquivos auxiliares

| Arquivo | Finalidade |
| --- | --- |
| [frankesqwen_probe.py](scripts/frankesqwen_probe.py) | Carrega o modelo local e compara quatro entradas para identificar a resposta que revela o dado memorizado. |
