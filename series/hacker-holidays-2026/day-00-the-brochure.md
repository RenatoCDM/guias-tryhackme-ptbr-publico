# Dia 0 - The Brochure

Guia da sala [The Brochure](https://tryhackme.com/room/hh-thebrochure-081f3e36), introdução do Hacker Holidays 2026. A tarefa é seguir uma pista visual de um folheto até uma conta em rede social e recuperar uma mensagem codificada. Não há Lab Machine.

## 1. Examinar o folheto

Entre na sala, marque a tarefa da história como concluída e baixe **Download Task Files**. O ZIP contém `thebrochure.png`. Extraia e abra a imagem:

```bash
unzip attachments-*.zip -d brochure
file brochure/thebrochure.png
```

Observe o nome do resort, a indicação para procurá-lo no Instagram e a menção à concierge Vera. Esses elementos orientam a busca; o texto da flag não aparece na imagem. No teste, a inspeção de metadados do PNG não revelou uma pista adicional útil.

## 2. Seguir os perfis

Pesquise o nome do resort no Instagram e identifique o perfil oficial. Verifique as contas que esse perfil segue. A ligação com a concierge citada no folheto leva a outro perfil. Examine as três publicações desse segundo perfil e reúna os trechos codificados na ordem em que são apresentados.

O preenchimento com `=` no final indica Base64. Depois de concatenar os trechos, decodifique localmente:

```bash
printf '%s' 'COLE_AQUI_OS_TRECHOS_CONCATENADOS' | base64 -d
```

O resultado deve seguir o padrão `THM{...}`. Envie-o na pergunta **What is the flag?** e confirme a conclusão da sala.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What is the flag? | `THM{V3r...}` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice Hacker Holidays 2026](README.md)
