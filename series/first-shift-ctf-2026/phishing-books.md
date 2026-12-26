# Phishing Books

Guia da sala [Phishing Books](https://tryhackme.com/room/phishingbooks). O desafio liga um e-mail de phishing, um anexo HTML ofuscado e inteligência sobre o grupo responsável.

## 1. Examinar a mensagem na VM

Inicie a **Lab Machine** e abra, no desktop da VM, o arquivo `.eml` e o `EML-Analysis-Report.html`. Compare o domínio do remetente com o da destinatária, caractere por caractere. A semelhança visual é a pista da técnica de domínio. No cabeçalho de autenticação, identifique o resultado de DMARC: SPF e DKIM informam verificações, enquanto a política DMARC determina a ação do destinatário.

Anote a extensão **real** do anexo, pois o nome contém outra extensão antes dela. No relatório HTML há um vínculo de consulta pelo MD5 do arquivo anexado; use o hash do anexo, não o do `.eml`.

## 2. Analisar o anexo sem executar conteúdo suspeito fora da VM

Abra o HTML em um editor de texto na VM. As cadeias JavaScript usam sequências Unicode `\uXXXX` e texto invertido. Identifique a linha que aplica `split`, `reverse` e `join`, e reconstrua a mensagem e o primeiro destino. A técnica corresponde a **Obfuscated Files or Information** no MITRE ATT&CK.

Para observar a cadeia de redirecionamento, abra o anexo no navegador da VM com as ferramentas de desenvolvedor já abertas na aba **Network**. Faça uma primeira carga sem cache e examine `Referer` e os endereços `Location`. Um host iniciado por `xn--` usa Punycode; converta-o para conferir possíveis caracteres parecidos de outro alfabeto.

## 3. Enriquecer os indicadores

Pesquise o domínio da página de destino no **TryDetectThis** indicado pela sala. Se a URL completa não produzir resultado, pesquise somente o domínio. Siga a atribuição do ator e consulte sua página no [MITRE ATT&CK](https://attack.mitre.org/) para identificar o alvo principal. Envie as respostas e confirme o progresso da sala; ao terminar, encerre a Lab Machine.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Which specific check within the headers explains the bypass of email filters? | `DMA...` |
| 1 | 2 | What technique did the attacker use to make the message seem legitimate? | `Typ...` |
| 1 | 3 | Which MITRE technique and sub-technique ID best fit this sender address trick? | `T15...` |
| 1 | 4 | What is the file extension of the attached file? | `.HT...` |
| 1 | 5 | What is the MD5 hash of the .HTML file? | `442...` |
| 1 | 6 | What is the landing page of the phishing attack? | `htt...` |
| 1 | 7 | Which MITRE technique ID was used inside the attached file? | `T10...` |
| 1 | 8 | What is the hidden message the attacker left in the file? | `I l...` |
| 1 | 9 | Which line in the attached file is responsible for decoding the URL redirect? | `var...` |
| 1 | 10 | What is the first URL in the redirect chain? | `htt...` |
| 1 | 11 | What is the Threat Actor associated with this malicious file and/or URL? | `Cob...` |
| 1 | 12 | What is the main target of this Threat Actor according to MITRE? | `res...` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice First Shift](README.md)
