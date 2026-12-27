# When Hearts Collide

Na sala [When Hearts Collide](https://tryhackme.com/room/lafb2026e1), o aplicativo Matchmaker compara o MD5 de uma imagem enviada com hashes já armazenados. O objetivo é fazer o segundo envio encontrar um hash igual, apesar de os arquivos serem diferentes.

Use uma Kali conectada à VPN do TryHackMe ou a AttackBox. Inicie a **Lab Machine** e substitua o IP abaixo pelo da sua instância. O aplicativo responde na porta 80.

```bash
export TARGET='IP_DA_LAB_MACHINE'
curl -i "http://$TARGET/"
```

## 1. Entender o fluxo de upload

Na página inicial, procure o formulário `POST /upload`, com campo de arquivo chamado `file`. O texto da aplicação informa que a comparação é feita por MD5. Um link `/view/<id>` mostra uma foto já armazenada, mas não é preciso produzir uma segunda imagem igual à foto do cachorro: o próprio upload anterior pode fornecer o primeiro hash do par.

```bash
curl -s "http://$TARGET/" | grep -E 'action="/upload"|name="file"|MD5'
```

## 2. Preparar dois arquivos distintos com o mesmo MD5

Para testar o laboratório, usamos o par de imagens de demonstração [md5-1fc.jpg](https://github.com/corkami/collisions/blob/master/examples/free/md5-1fc.jpg) e [md5-2fc.jpg](https://github.com/corkami/collisions/blob/master/examples/free/md5-2fc.jpg), do projeto corkami/collisions. Baixe as duas na Kali:

```bash
curl -fsSL https://raw.githubusercontent.com/corkami/collisions/master/examples/free/md5-1fc.jpg -o /tmp/md5-1fc.jpg
curl -fsSL https://raw.githubusercontent.com/corkami/collisions/master/examples/free/md5-2fc.jpg -o /tmp/md5-2fc.jpg

md5sum /tmp/md5-1fc.jpg /tmp/md5-2fc.jpg
sha256sum /tmp/md5-1fc.jpg /tmp/md5-2fc.jpg
```

Os dois MD5 devem ser iguais. Os SHA-256 devem ser diferentes, provando que o conteúdo não é idêntico. No teste, o MD5 de ambos começava por `978...`.

## 3. Enviar o par em sequência

Envie a primeira imagem. A resposta HTTP 302 aponta para `/upload_success/<id>`; ela registra um hash que a segunda imagem poderá encontrar.

```bash
curl -i -s -F 'file=@/tmp/md5-1fc.jpg' "http://$TARGET/upload"
```

Envie a segunda imagem e siga o redirecionamento. Procure a flag na página de resultado:

```bash
curl -s -L -F 'file=@/tmp/md5-2fc.jpg' "http://$TARGET/upload" |
  grep -E 'data-match=|THM\{'
```

O resultado deve conter `data-match="true"` e uma flag `THM{...}`. A primeira imagem também pode vir a encontrar um hash já presente, dependendo do estado da instância. O fato importante é que a segunda imagem, apesar do SHA-256 diferente, produz o mesmo MD5 e aciona a lógica de pareamento. Envie a flag encontrada no campo da sala.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What is the flag obtained by finding your one true dog? | `THM{has...}` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.
