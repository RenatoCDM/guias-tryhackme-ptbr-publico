# Dead Endpoint

Sala: [Dead Endpoint](https://tryhackme.com/room/deadendpoint) · [B2C2B 2026 Oct CTF](https://tryhackme.com/module/b2c2b-2026-oct-22-ctf) · Challenge · Hard

A Lab Machine desta sala contém a imagem Linux em `~/Desktop/artifacts/disk.img`, as ferramentas em `~/Desktop/artifacts/tools/` e a biblioteca Python `cryptography`. Não é necessário iniciar a AttackBox. Faça a análise da imagem sem alterar o volume e **não execute** o binário suspeito.

## 1. Montagem e investigação da galeria

Use `mmls` para identificar o início da partição Linux. Na imagem analisada, ela começa no setor 2.099.200, com setores de 512 bytes. Monte-a em somente leitura:

```bash
mmls ~/Desktop/artifacts/disk.img
sudo mkdir -p /mnt/dead
sudo mount -o ro,noload,loop,offset=$((2099200 * 512)) \
  ~/Desktop/artifacts/disk.img /mnt/dead
```

Examine o código da aplicação e os registros do Nginx:

```bash
grep -nE 'export|selection|subprocess' /mnt/dead/srv/gallery/app/gallery.py
grep -n 'POST /api/albums/' /mnt/dead/var/log/nginx/gallery-access.log
```

A rota de exportação do álbum recebe `selection`, interpola esse valor no comando `tar` e chama `subprocess.run(..., shell=True)`. Os POSTs no registro apontam para a instância explorada da rota. Copie o caminho completo dessa instância para a primeira pergunta.

## 2. Binário e método criptográfico

Localize o executável oculto e calcule seu hash sem executá-lo:

```bash
BIN=$(find /mnt/dead/srv/gallery -type f -name '.indexd' -print -quit)
if [ -f "$BIN" ]; then
  printf 'Binário: %s\n' "$BIN"
  sha256sum "$BIN"
  file "$BIN"
  strings "$BIN" | grep -E 'EVP_|RAND_bytes|GPH1'
else
  printf 'Executável .indexd não encontrado\n' >&2
fi
```

Abra uma **cópia** do ELF no Ghidra, faça a análise automática e decompile a rotina principal e a função que processa os JPEGs. A chamada `EVP_aes_256_gcm` identifica o algoritmo e o modo. A rotina monta uma chave de 32 bytes a partir de quatro saídas consecutivas de **SplitMix64**. O estado inicial é `clock_gettime(CLOCK_REALTIME)` convertido em milissegundos desde a época Unix: `tv_sec * 1000 + tv_nsec / 1000000`.

O arquivo `.locked` começa com o marcador `GPH1`. O nonce ocupa os bytes 16 a 27; a tag GCM, 28 a 43; o texto cifrado começa no byte 48. Os primeiros 28 bytes são os dados autenticados adicionais. A análise estática também mostra que a chave é produzida antes de criptografar as imagens.

## 3. Recuperação das imagens

Compare o horário de alteração do inode dos JPEGs bloqueados com o horário de criação da nota de resgate:

```bash
stat -c '%z %n' /mnt/dead/srv/gallery/media/originals/*.locked \
  /mnt/dead/srv/gallery/media/originals/RESTORE.txt
```

O seed foi criado poucos milissegundos antes da alteração dos arquivos. Baixe o arquivo auxiliar [dead_endpoint_recover.py](scripts/dead_endpoint_recover.py) para a máquina de análise. Ele testa uma janela em torno do `ctime` preservado no volume, confirma cada candidato pela tag GCM e recupera os JPEGs. Execute-o diretamente sobre o diretório **montado**, sem copiar antes os arquivos `.locked`, pois a cópia muda o `ctime`:

```bash
python3 dead_endpoint_recover.py \
  /mnt/dead/srv/gallery/media/originals \
  --output /tmp/dead_recovered
```

O programa imprime o seed encontrado. Abra a imagem recuperada da checklist de inspeção e leia a flag no rodapé:

```bash
file /tmp/dead_recovered/*.jpg
xdg-open /tmp/dead_recovered/yard_0152.jpg
```

Ao terminar, desmonte a imagem e encerre a Lab Machine:

```bash
sudo umount /mnt/dead
```

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Which application endpoint was abused to execute commands on the server? | `/ap...` |
| - | 2 | What was the full path of the executable responsible for encrypting the images? | `/sr...` |
| - | 3 | What is the SHA-256 hash of that executable? | `6a0...` |
| - | 4 | Which encryption algorithm and mode protected the images? | `AES...` |
| - | 5 | What initial seed value was used to generate the encryption key? | `179...` |
| - | 6 | What flag appears in the recovered inspection checklist? | `THM{R4n...}` |

## Arquivos auxiliares

- [dead_endpoint_recover.py](scripts/dead_endpoint_recover.py) — reproduz a geração da chave SplitMix64, testa o seed pela autenticação AES-GCM e salva os três JPEGs recuperados.
