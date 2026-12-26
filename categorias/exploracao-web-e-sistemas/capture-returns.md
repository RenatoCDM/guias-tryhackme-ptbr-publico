# Capture Returns

Sala: [Capture Returns](https://tryhackme.com/room/capturereturns) · Challenge · Hard

O desafio entrega `usernames.txt` e `passwords.txt` e pede o conteúdo de `flag.txt` após o login. A aplicação devolve a mesma mensagem para usuário e senha errados. Após algumas tentativas, exige três CAPTCHAs consecutivos antes de voltar a avaliar credenciais. Use a Kali local pela VPN; a **AttackBox** não é necessária.

## 1. Obter os arquivos e reconhecer o fluxo

Na tarefa 1, baixe `capturereturns.zip`, extraia as duas listas e confirme a pergunta sem digitar resposta. Inicie a **Lab Machine** da tarefa 2, aguarde o IP e confirme que `/` redireciona a `/login`.

```bash
unzip capturereturns.zip -d capture-returns
cd capture-returns
wc -l usernames.txt passwords.txt
T=MACHINE_IP
curl -i "http://$T/"
```

O formulário envia `username` e `password` por `POST /login`. Respostas inválidas mostram `Invalid username or password`, sem diferenciar as duas causas. Quando o bloqueio entra em vigor, a página apresenta uma imagem em base64 e um campo `captcha`. A imagem alterna entre **círculo, quadrado, triângulo** e uma **expressão aritmética**. Enviar respostas incorretas ao CAPTCHA reinicia a sequência; depois de três acertos, é necessário repetir a tentativa de login que encontrou o bloqueio.

## 2. Automatizar o CAPTCHA e as listas

O [solver auxiliar](scripts/capture_returns_solver.py) preserva a sessão HTTP e percorre o produto das duas listas. Para as três formas, ele identifica padrões constantes dos dados da imagem; para a expressão, decodifica o PNG e usa o Tesseract. A operação é limitada por uma expressão regular e uma tabela de operadores, sem executar o texto reconhecido como código Python. O programa só avança para o próximo par quando a aplicação responde explicitamente que as credenciais estão erradas. Se encontrar o gate, resolve os três desafios e reenvia o mesmo par.

Na Kali, instale as dependências usuais se faltarem. Salve o script auxiliar vinculado abaixo no diretório `capture-returns` e execute-o com o IP da máquina desta instância:

```bash
sudo apt update
sudo apt install -y tesseract-ocr python3-requests python3-bs4
python3 capture_returns_solver.py "http://$T" \
  --users usernames.txt --passwords passwords.txt
```

O programa mostra progresso a cada 25 pares e para no primeiro login cujo painel contém uma flag `THM{...}`. As credenciais e a flag são impressas no terminal; confirme o valor de `flag.txt` no painel autenticado e use a flag na pergunta da tarefa 2. Se o OCR falhar por uma imagem específica, o script interrompe com o texto observado para que você ajuste a leitura e retome os testes. Ao concluir, desligue a Lab Machine e remova os arquivos temporários que não pretende guardar.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | I have downloaded the capturereturns.zip file. | Sem resposta; clique em **Check** |
| 2 | 1 | What is the value of flag.txt? | `THM{7af...}` |

## Arquivos auxiliares

| Arquivo | Uso |
| --- | --- |
| [capture_returns_solver.py](scripts/capture_returns_solver.py) | Percorre as listas fornecidas pela sala, resolve os CAPTCHAs de forma e aritmética e mostra a flag do login válido. |
