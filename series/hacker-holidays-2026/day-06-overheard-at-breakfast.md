# Dia 6 - Overheard at Breakfast

Guia da sala [Overheard at Breakfast](https://tryhackme.com/room/hh-overheardatbreakfast-6f01793c). Uma captura de conversa revela um endereço de e-mail e uma pista sobre um serviço de perfil. O caminho usa o hash MD5 normalizado do e-mail para localizar um perfil Gravatar e decodificar a mensagem encontrada nele. Não há Lab Machine.

## Tarefa 1, pergunta 1 - What is the flag?

### Ler a conversa

Baixe **Download Task Files**, extraia `conversation.png` e leia as mensagens com atenção. Um dos participantes menciona uma ferramenta gratuita de perfil que começa com **G** e deixa um endereço de e-mail para contato. A pista indica o Gravatar.

### Consultar o perfil

O Gravatar usa o MD5 do e-mail em minúsculas e sem espaços nas bordas. Substitua o endereço abaixo pelo que está na imagem:

```bash
EMAIL='COLE_AQUI_O_EMAIL_DA_CONVERSA'
HASH=$(printf '%s' "$(printf '%s' "$EMAIL" | tr '[:upper:]' '[:lower:]' | xargs)" | md5sum | cut -d' ' -f1)
curl -sSL "https://gravatar.com/$HASH.json" > profile.json
python3 - <<'PY'
import json
profile = json.load(open('profile.json'))['entry'][0]
print(profile['displayName'])
print(profile['aboutMe'])
PY
```

Confirme que o nome do perfil corresponde à conversa. O campo `aboutMe` termina com um texto codificado em Base64.

### Decodificar a prova

Copie somente a sequência codificada, sem o restante da descrição:

```bash
printf '%s' 'COLE_AQUI_O_TEXTO_BASE64' | base64 -d
```

O valor decodificado resolve a pergunta da sala.

Resposta: `THM{S3c...}`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice Hacker Holidays 2026](README.md)
