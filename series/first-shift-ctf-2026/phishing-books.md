# Phishing Books

Guia da sala [Phishing Books](https://tryhackme.com/room/phishingbooks). O desafio liga um e-mail de phishing, um anexo HTML ofuscado e inteligência sobre o grupo responsável.

## Preparação: examinar a mensagem e os indicadores

Inicie a **Lab Machine** e abra, no desktop da VM, o arquivo `.eml` e o `EML-Analysis-Report.html`. Compare o domínio do remetente com o da destinatária, caractere por caractere. A semelhança visual é a pista da técnica de domínio. No cabeçalho de autenticação, identifique o resultado de DMARC: SPF e DKIM informam verificações, enquanto a política DMARC determina a ação do destinatário.

Anote a extensão **real** do anexo, pois o nome contém outra extensão antes dela. No relatório HTML há um vínculo de consulta pelo MD5 do arquivo anexado; use o hash do anexo, não o do `.eml`.

### Analisar o anexo sem executar conteúdo suspeito fora da VM

Abra o HTML em um editor de texto na VM. As cadeias JavaScript usam sequências Unicode `\uXXXX` e texto invertido. Identifique a linha que aplica `split`, `reverse` e `join`, e reconstrua a mensagem e o primeiro destino. A técnica corresponde a **Obfuscated Files or Information** no MITRE ATT&CK.

Para observar a cadeia de redirecionamento, abra o anexo no navegador da VM com as ferramentas de desenvolvedor já abertas na aba **Network**. Faça uma primeira carga sem cache e examine `Referer` e os endereços `Location`. Um host iniciado por `xn--` usa Punycode; converta-o para conferir possíveis caracteres parecidos de outro alfabeto.

### Enriquecer os indicadores

Pesquise o domínio da página de destino no **TryDetectThis** indicado pela sala. Se a URL completa não produzir resultado, pesquise somente o domínio. Siga a atribuição do ator e consulte sua página no [MITRE ATT&CK](https://attack.mitre.org/) para identificar o alvo principal.

## Tarefa 1, pergunta 1 - Which specific check within the headers explains the bypass of email filters?

Abra o `.eml` da VM e localize os cabeçalhos de autenticação. Leia o resultado e a política de `DMARC`, distinguindo-os dos resultados SPF e DKIM; o nome da verificação que explica o filtro é a resposta.

Resposta: `DMA...`

## Tarefa 1, pergunta 2 - What technique did the attacker use to make the message seem legitimate?

Compare o domínio do remetente no `.eml` com o domínio verdadeiro da destinatária, caractere por caractere. Classifique a troca visual encontrada no endereço de origem.

Resposta: `Typ...`

## Tarefa 1, pergunta 3 - Which MITRE technique and sub-technique ID best fit this sender address trick?

Na matriz ATT&CK, procure a subtécnica que cobre a aquisição de um domínio parecido com o legítimo. Leia o identificador completo na página da subtécnica, incluindo a parte após o ponto.

Resposta: `T15...`

## Tarefa 1, pergunta 4 - What is the file extension of the attached file?

No `.eml`, inspecione o nome real do anexo em `Content-Disposition` ou no relatório de análise. Use a extensão final do arquivo, pois há outra extensão antes dela.

Resposta: `.HT...`

## Tarefa 1, pergunta 5 - What is the MD5 hash of the .HTML file?

No `EML-Analysis-Report.html`, abra o vínculo de consulta referente ao anexo e copie o MD5 dele. Se exportar o anexo, confirme o mesmo valor calculando o hash do HTML, sem usar o hash do `.eml`.

Resposta: `442...`

## Tarefa 1, pergunta 6 - What is the landing page of the phishing attack?

Abra o anexo no navegador da VM com **Network** já visível. Siga os redirecionamentos até a página final e copie a URL integral da landing page, não a URL intermediária.

Resposta: `htt...`

## Tarefa 1, pergunta 7 - Which MITRE technique ID was used inside the attached file?

Inspecione as cadeias JavaScript do anexo: sequências Unicode `\uXXXX` e texto invertido ocultam os destinos. Na ATT&CK, leia o ID da técnica **Obfuscated Files or Information**.

Resposta: `T10...`

## Tarefa 1, pergunta 8 - What is the hidden message the attacker left in the file?

No editor de texto, localize a cadeia Unicode invertida. Converta as sequências `\uXXXX` em caracteres e aplique a inversão indicada pelo script; a frase legível é a resposta.

Resposta: `I l...`

## Tarefa 1, pergunta 9 - Which line in the attached file is responsible for decoding the URL redirect?

Localize no JavaScript do HTML a atribuição que usa `split`, `reverse` e `join` para reconstruir o destino. Transcreva a linha completa, preservando nomes de variáveis e pontuação.

Resposta: `var...`

## Tarefa 1, pergunta 10 - What is the first URL in the redirect chain?

Na aba **Network**, observe a primeira navegação disparada pelo anexo antes dos demais `Location`. Registre essa URL integral e examine `Referer` para confirmar que ela partiu do HTML.

Resposta: `htt...`

## Tarefa 1, pergunta 11 - What is the Threat Actor associated with this malicious file and/or URL?

Pesquise o domínio da landing page no **TryDetectThis** e leia o campo de atribuição do ator no resultado do indicador. Confirme a relação com o arquivo pelo MD5 da pergunta 5.

Resposta: `Cob...`

## Tarefa 1, pergunta 12 - What is the main target of this Threat Actor according to MITRE?

Abra a página do ator identificado na pergunta 11 no MITRE ATT&CK e leia a descrição dos setores ou entidades que ele costuma atingir. Use o alvo principal descrito ali.

Resposta: `res...`

Envie as respostas e confirme o progresso da sala; ao terminar, encerre a Lab Machine.

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice First Shift](README.md)
