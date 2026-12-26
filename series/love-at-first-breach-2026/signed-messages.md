# Signed Messages

Na sala [Signed Messages](https://tryhackme.com/room/lafb2026e8), a aplicação LoveNote afirma que suas mensagens são protegidas por assinatura RSA. Entretanto, um endpoint de depuração revela como o par de chaves de cada usuário é derivado de seu nome. Com essa informação, podemos reconstruir a chave privada de `admin` e assinar a mensagem pública dele.

Inicie a **Lab Machine**. Use uma Kali conectada à VPN do TryHackMe ou a AttackBox, substituindo o endereço da instância:

```bash
export TARGET='IP_DA_LAB_MACHINE'
curl -I "http://$TARGET:5000/"
curl -s "http://$TARGET:5000/debug" | grep -A25 'System Debug Logs'
```

O log informa a semente `{username}_lovenote_2026_valentine`. Primeiro calcula `SHA256(seed)` e procura o próximo primo para obter `p`; depois calcula `SHA256(seed + b"pki")` e procura o próximo primo para obter `q`. Assim, conhecer o nome de usuário é suficiente para recriar os fatores privados.

## 1. Obter a mensagem exata

Abra `http://$TARGET:5000/messages` e copie **todo** o texto da mensagem pública de `admin`, inclusive pontuação, apóstrofo e espaços. A assinatura criptográfica só valida quando os bytes da mensagem enviada ao verificador são idênticos aos bytes assinados. Na nossa instância, a mensagem começava com `Welcome to LoveNote!` e terminava com `digital signatures.`.

Confira também o formulário em `http://$TARGET:5000/verify`: ele usa os campos `username`, `message` e `signature` (esta última em hexadecimal).

## 2. Recriar a chave e verificar a falsificação

O [script original de reconstrução e assinatura](scripts/signed_messages_forge.py) automatiza o cálculo dos primos, do expoente privado e da assinatura RSA-PSS. Ele lê a mensagem diretamente da página `/messages`, para evitar erros de transcrição. Na Kali, instale as dependências se necessário e execute:

```bash
sudo apt update
sudo apt install -y python3-sympy python3-cryptography python3-requests python3-bs4
cd series/love-at-first-breach-2026
python3 scripts/signed_messages_forge.py "http://$TARGET:5000"
```

O script calcula `n = p × q`, `d = 65537⁻¹ mod ((p−1)(q−1))` e os parâmetros CRT, assina a mensagem com RSA-PSS/SHA-256 e envia os três campos a `/verify`. A página deve mostrar **Signature Valid** e a confirmação de que a assinatura de `admin` foi forjada. A flag exibida nessa resposta vai no campo da tarefa da sala.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What is the flag? | Pendente |

## Arquivos auxiliares

- [signed_messages_forge.py](scripts/signed_messages_forge.py) - Forja as mensagens assinadas do laboratório.
