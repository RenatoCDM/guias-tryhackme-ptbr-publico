# Como contribuir

Obrigado por ajudar a melhorar os guias. O repositório é público para leitura e sugestões. Somente o proprietário mantém e publica alterações na ramificação `main`.

## Envie uma sugestão

1. Verifique se já existe um relato para o mesmo assunto.
2. Abra um relato usando o modelo de correção ou de sugestão.
3. Indique o guia, o dia e a seção. Descreva o que observou e, quando possível, os passos para reproduzir no laboratório.
4. Para propor texto ou código, você também pode enviar uma proposta de alteração a partir de uma cópia do repositório. A proposta será revisada; o mantenedor poderá aplicá-la em um registro próprio. Enviar uma proposta não concede acesso de escrita à ramificação `main`.

## Critérios para guias

- Escreva em português do Brasil. Preserve em inglês os comandos, nomes de arquivos e mensagens exibidas pelos sistemas.
- Explique os passos necessários para encontrar a resposta no ambiente autorizado, com comandos reproduzíveis e contexto suficiente.
- Em cada guia de sala **Challenge**, organize o procedimento na sequência técnica mais eficiente; ela pode diferir da ordem das perguntas na sala. Identifique cada pergunta por tarefa e número quando existirem. Coloque a preparação comum antes das etapas que a usam; para cada pergunta, explique as evidências, os comandos e a conferência necessários para obter aquela resposta. Termine cada questão com um parágrafo independente `Resposta: ` seguido do valor mascarado. Não concentre perguntas e máscaras em uma tabela separada. Não invente perguntas ou respostas ausentes: use `Pendente` quando necessário.
- Mascare uma resposta longa iniciada por `THM{` como `THM{abc...}`, preservando apenas os três primeiros caracteres reais após a chave. Para outras respostas de cinco caracteres ou mais, inclusive flags com outro prefixo e valores com vários campos, preserve apenas os três primeiros caracteres reais e acrescente `...`. Para respostas de dois a quatro caracteres, preserve só o primeiro caractere e acrescente `...`. Para respostas de um caractere, publique apenas `...`.
- Não publique flags ou respostas completas em nenhuma parte do guia, inclusive texto explicativo, comandos e scripts auxiliares. Quando um valor exato for necessário para executar um procedimento, ensine o leitor a descobri-lo no laboratório e a preenchê-lo em uma variável ou template.
- Inclua `## Arquivos auxiliares` ao final do guia: liste cada arquivo usado com link relativo e uma descrição breve. Se não houver arquivos, diga isso expressamente.
- Identifique pré-requisitos e substitua IPs temporários por marcadores como `<IP>`.
- Publique apenas material que você criou ou tem direito de compartilhar. Não inclua arquivos do laboratório, credenciais reais nem dados pessoais.
- Teste scripts novos em um ambiente isolado e explique como executá-los.

## Revisão e publicação

Ao adicionar, renomear ou remover um guia em `categorias/` ou `series/`, atualize `guide-manifest.json` com o caminho e o tipo (`challenge` ou `walkthrough`). Antes de publicar, execute a verificação local, que usa apenas este repositório público:

```bash
python3 scripts/check-guide-format.py
```

A mesma verificação é executada automaticamente em propostas de alteração e envios para `main` que modifiquem guias ou o manifesto.

O mantenedor decide quais sugestões incorporar e é a única pessoa autorizada a publicar mudanças na ramificação principal. Comentários e relatos podem ser abertos por outros usuários; eles não alteram os arquivos do repositório.
