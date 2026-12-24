# Dia 24 - Merry Christmas, Ya Filthy Animal

- **Sala:** [Merry Christmas, Ya Filthy Animal](https://tryhackme.com/room/finalstand-aoc2026-3bt1fjyqaz)
- **Tipo:** walkthrough interativa
- **Objetivo:** concluir as quatro rotas do jogo de pinos e revelar a flag final.

## Como concluir a sala

1. Entre na sala e abra **View Site**. O jogo apresenta quatro rotas, uma para cada semana do Advent of Cyber 2026.
2. Mova o mouse para ajustar a mira. A linha pontilhada mostra a trajetória prevista; clique no tabuleiro ou em **Fire** para lançar a bola.
3. Quando aparecer uma pergunta, acerte o pino com a **resposta escrita correta**. As posições e letras das alternativas podem mudar. Uma resposta correta elimina também pinos próximos; se errar, o jogo mostra a resposta e a explicação.
4. Elimine todos os pinos para bloquear a rota e avance com **Next route**. Se acabarem as bolas, responda à pergunta bônus para ganhar outra.
5. Depois de bloquear as quatro rotas, clique em **Reveal the flag** e envie a flag exibida na pergunta da sala.

As perguntas são selecionadas pelo jogo. A tabela abaixo reúne **31 perguntas únicas observadas** em duas tentativas; outras perguntas podem aparecer. A coluna de respostas mostra apenas o início mascarado para ajudar a reconhecer a alternativa. As letras das alternativas podem variar. Não é necessário iniciar Lab Machine nem AttackBox.

## Perguntas observadas e dicas de resposta

### Semana 1 - The Phishing Pier

| Pergunta exibida | Início da resposta |
| --- | --- |
| Hidden information stored inside a file (author, creation date, GPS) is called what? | `Met...` |
| Which attack reuses stolen username/password pairs across multiple services? | `Cre...` |
| Phishing tricks people rather than breaking software. What category of attack is it? | `Soc...` |
| On a desktop, how do you check a link's real destination without clicking it? | `Hov...` |
| An email comes from @wareviIle.thm (capital I instead of l). What is this? | `A l...` |
| Which public file asks search engines not to index certain pages? | `rob...` |
| What is it called when an LLM produces something that sounds correct but is wrong? | `Hal...` |
| Which command prints the whole contents of a short file to the terminal? | `c...` |
| Which command shows the directory you are currently in? | `p...` |

### Semana 2 - The Web Portal Tunnel

| Pergunta exibida | Início da resposta |
| --- | --- |
| What does -- do in a SQL query? | `Sta...` |
| Which HTTP method is used when you submit a form or log in? | `PO...` |
| When an attacker types malicious instructions straight into the chat, what type of prompt injection is it? | `Dir...` |
| What is the "context window"? | `Eve...` |
| How many investigation tokens should one report generate? | `O...` |
| What does HTTP status code 403 mean in the scan results? | `Fou...` |
| Which language defines the structure of a web page using tags like `<p>` and `<h1>`? | `HT...` |

### Semana 3 - The SOC Blind Spot

| Pergunta exibida | Início da resposta |
| --- | --- |
| Which log entry shows a successful SSH password login? | `Acc...` |
| What is a single "envelope" of data sent across a network called? | `A p...` |
| What is the fake-CAPTCHA "copy, paste and run" social-engineering technique called? | `Cli...` |
| What are the first few bytes that identify a file's real type called? | `Mag...` |
| What is a saved recording of network traffic called? | `A P...` |
| Where is it safer to store your passwords instead of the browser? | `A p...` |

### Semana 4 - The Cloud Uplink

| Pergunta exibida | Início da resposta |
| --- | --- |
| What do we call gathering information before any active testing? | `Rec...` |
| Which AWS service stores files as objects inside buckets? | `S...` |
| Which Nmap flag detects service names and version numbers? | `-...` |
| Moving from an ordinary account straight up to the admin account is called what? | `Ver...` |
| How is an IAM role different from a user? | `It ...` |
| Which of these helps defend against indirect prompt injection? | `Tre...` |
| Which Nmap flag scans all 65535 TCP ports? | `-...` |
| In AWS, what is an IAM user? | `An ...` |
| Which attack was prompt injection deliberately named after? | `SQL...` |

## Resposta da sala

A flag final aparece somente após jogar e bloquear as quatro rotas. Copie o valor revelado pelo próprio jogo e envie na pergunta da sala.

Resposta: `THM{A0C...}`
