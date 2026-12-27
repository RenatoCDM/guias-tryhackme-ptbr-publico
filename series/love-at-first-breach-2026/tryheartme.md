# TryHeartMe

Na sala [TryHeartMe](https://tryhackme.com/room/lafb2026e5), o objetivo é comprar o produto oculto **ValenFlag**. A loja guarda o papel do usuário e seus créditos dentro de um cookie JWT. O servidor aceita o conteúdo alterado mesmo quando a assinatura original deixa de corresponder aos dados do token.

Use uma Kali conectada à VPN do TryHackMe ou a AttackBox e inicie a **Lab Machine**. A loja da instância responde na porta `5000`.

```bash
export TARGET='IP_DA_LAB_MACHINE'
curl -i "http://$TARGET:5000/"
```

## 1. Criar uma conta e examinar o cookie

Abra `/register`. O formulário usa os campos `email` e `password`. Crie uma conta de teste, guardando o cookie em um arquivo:

```bash
export EMAIL='usuario-unico@lab.local'
export PASSWORD='senha-de-teste'
export COOKIE="$(mktemp)"

curl -i -s -c "$COOKIE" \
  -d "email=$EMAIL" -d "password=$PASSWORD" \
  "http://$TARGET:5000/register"

grep 'tryheartme_jwt' "$COOKIE"
```

O JWT tem três partes separadas por pontos: cabeçalho, payload e assinatura. Decodifique a segunda parte com Base64 URL-safe. Ela contém, entre outros valores, `role: user` e `credits: 0`. A loja mostra esses créditos na página inicial, e a página de conta informa que não há recarga disponível.

```bash
curl -s -b "$COOKIE" "http://$TARGET:5000/" | grep -E 'Credits:|valenflag'
```

## 2. Alterar os campos do JWT

Troque `role` por `admin` e `credits` por um valor acima do preço do produto. Codifique novamente o payload em Base64 URL-safe, sem os caracteres `=` finais. Monte o token com o cabeçalho e a assinatura **originais**. A assinatura agora é inválida; se o servidor aceitar o token, a validação de integridade está ausente.

O [script que usamos no laboratório](scripts/tryheartme_jwt.py) executa essa transformação, verifica se o item oculto apareceu e faz a compra:

```bash
python3 scripts/tryheartme_jwt.py "http://$TARGET:5000" "$COOKIE"
```

O teste deve mostrar `/product/valenflag` no catálogo, papel `admin` e créditos suficientes. O produto custa 777 créditos. O script envia `POST /buy/valenflag`; a resposta redireciona para `/receipt/valenflag`, onde aparece a flag. Copie-a do recibo para o campo da sala.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What is the flag? | `THM{v4l...}` |

## Arquivos auxiliares

- [tryheartme_jwt.py](scripts/tryheartme_jwt.py) - Monta e testa tokens JWT para a exploração.
