# Forensics

[Sala na TryHackMe](https://tryhackme.com/room/forensics) · Challenge · Volatility e análise de memória Windows

## Preparar a imagem

Baixe `victim.zip` da Task 1 e extraia `victim.raw` na Kali local. Confira o MD5 do arquivo **descompactado** com o valor mostrado na sala antes da análise. A sala não exige iniciar Lab Machine.

```bash
unzip victim.zip
md5sum victim.raw
```

## Sistema, processos e diretórios

Use Volatility 3 para identificar o sistema operacional e enumerar processos. Consulte `vol -h` e substitua `<FAMILIA>` nos exemplos pelo prefixo da família de plugins que corresponde à imagem; esse prefixo é uma resposta da sala. Encontre o PID de `SearchIndexer.exe` na lista. A última pasta acessada é obtida dos ShellBags; se o plugin não estiver disponível na instalação atual do Volatility 3, use Volatility 2 com o perfil que `imageinfo` indicar.

```bash
vol -f victim.raw <FAMILIA>.info
vol -f victim.raw <FAMILIA>.pslist
volatility -f victim.raw imageinfo
volatility -f victim.raw --profile=<PERFIL> shellbags
```

Para as perguntas da Task 2, compare as conexões e portas no plugin `netscan` da família escolhida; a resposta pede `protocolo:porta`. Depois, use `malfind` da mesma família e anote os três PIDs com regiões VAD executáveis suspeitas, na ordem solicitada pela pergunta.

```bash
vol -f victim.raw <FAMILIA>.netscan
vol -f victim.raw <FAMILIA>.malfind
```

## Extrair indicadores

Faça dump da memória dos processos suspeitos com `memmap` da família escolhida. Pesquise strings ASCII e Unicode para os domínios e IPs parcialmente mascarados na Task 3. Antes de concluir que uma string é indicador, confira o contexto do processo e a repetição em outras regiões. Para a última pergunta, examine as variáveis de ambiente do PID indicado na sala.

```bash
vol -f victim.raw <FAMILIA>.memmap --pid <PID> --dump
strings -a pid.<PID>.dmp | less
strings -a -el pid.<PID>.dmp | less
vol -f victim.raw <FAMILIA>.envars --pid <PID>
```

Envie os valores completos, sem aspas, confirme os 100% e apague o ZIP e os dumps temporários após encerrar a análise.

## Referência complementar

- [Análise de Forensics por z3f1r0](https://z3f1r0.github.io/posts/forensics/) — cobre os plugins de Volatility usados em cada tarefa.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Baixar victim.zip | Sem resposta; clique em **Check** |
| - | 2 | Sistema operacional do dump | `win...` |
| - | 3 | PID de SearchIndexer | `21...` |
| - | 4 | Último diretório acessado | `del...` |
| - | 5 | Porta suspeita | `UDP...` |
| - | 6 | PIDs com VAD suspeita | `186...` |
| - | 7 | Domínio `.ru` | `www...` |
| - | 8 | Primeiro domínio `.com` | `www...` |
| - | 9 | Segundo domínio `.com` | `www...` |
| - | 10 | Primeiro IP | `202...` |
| - | 11 | Segundo IP | `209...` |
| - | 12 | Terceiro IP | `209...` |
| - | 13 | Variável exclusiva do PID 2464 | `OAN...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
