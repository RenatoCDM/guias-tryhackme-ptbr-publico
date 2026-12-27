# Dia 14 - Management Wants a Word

Guia da sala [Management Wants a Word](https://tryhackme.com/room/hh-managementwantsaword-6bf3cc41). A triagem KAPE contém os hives do Windows, uma chave DPAPI, o perfil Chrome de Vera e um volume VeraCrypt. A senha salva no navegador abre o volume; um PDF em imagem contém a flag.

## Tarefa 1, pergunta 1 - What is the flag?

### Mapear os artefatos

Marque a história da sala como concluída e baixe **Task Files**. Extraia o ZIP na Kali local. Não há Lab Machine neste dia. O diretório `KAPE/C/` reproduz a árvore do Windows. Identifique:

- `Windows/System32/config/{SAM,SYSTEM,SECURITY}`;
- `Users/vera/AppData/Roaming/Microsoft/Protect/<SID>/<GUID>`;
- `Users/vera/AppData/Local/Google/Chrome For Testing/User Data/Local State`;
- `Users/vera/AppData/Local/Google/Chrome For Testing/User Data/Default/Login Data`;
- `Users/vera/Documents/backup`.

O arquivo `backup` não tem extensão nem assinatura reconhecida e mede cerca de 100 MB. A pista `1.26.29` aponta para VeraCrypt.

### Recuperar a senha de Vera e a chave DPAPI

O hive `SECURITY` contém um segredo de autologon `DefaultPassword`. Use a ferramenta Impacket instalada na Kali:

```bash
CFG='KAPE/C/Windows/System32/config'
impacket-secretsdump -sam "$CFG/SAM" -system "$CFG/SYSTEM" \
  -security "$CFG/SECURITY" LOCAL
```

Guarde a senha encontrada localmente. Com `dpapick3` instalado em um ambiente virtual Python, decifre a masterkey usando o SID do diretório `Protect` e a senha de autologon:

```python
from pathlib import Path
from dpapick3 import masterkey

vera = Path('KAPE/C/Users/vera')
sid_dir = next((vera / 'AppData/Roaming/Microsoft/Protect').glob('S-1-*'))
mk_path = next(p for p in sid_dir.iterdir() if '-' in p.name)
mkf = masterkey.MasterKeyFile(mk_path.read_bytes())
mkf.decryptWithPassword(sid_dir.name, 'SENHA_ENCONTRADA_NO_HIVE')
master = mkf.masterkey.key
print(len(master))  # 64 bytes no teste
```

### Abrir a senha salva no Chrome

`Local State` guarda a chave AES do Chrome dentro de um blob DPAPI codificado em Base64. Remova os cinco bytes `DPAPI` e decifre com a masterkey. Execute este bloco Python **na mesma sessão ou no mesmo arquivo** do bloco anterior, pois ele usa as variáveis `vera` e `master`. Em seguida, leia `Login Data` com SQLite e decifre `password_value` com AES GCM; o formato começa por `v10`, seguido por nonce de 12 bytes, ciphertext e tag de 16 bytes:

```python
import base64
import json
import sqlite3
from Crypto.Cipher import AES
from dpapick3 import blob

chrome = vera / 'AppData/Local/Google/Chrome For Testing/User Data'
state = json.loads((chrome / 'Local State').read_text())
raw = base64.b64decode(state['os_crypt']['encrypted_key'])
assert raw.startswith(b'DPAPI')
wrapped = blob.DPAPIBlob(raw[5:])
wrapped.decrypt(masterkey=master)
chrome_key = wrapped.cleartext

db = sqlite3.connect('file:' + str(chrome / 'Default/Login Data') + '?mode=ro', uri=True)
for origin, user, value in db.execute(
    'SELECT origin_url, username_value, password_value FROM logins'
):
    if value[:3] != b'v10':
        continue
    cipher = AES.new(chrome_key, AES.MODE_GCM, nonce=value[3:15])
    password = cipher.decrypt_and_verify(value[15:-16], value[-16:]).decode()
    print(origin, user, password)
```

No teste, a credencial salva era de `VeraSecretVault`. Guarde a senha apenas no ambiente de análise. O endereço `bytelotus.thm:8080` no registro é contexto do navegador; o artefato que ela abre está no próprio ZIP.

### Montar o volume e examinar o PDF

Na Kali, use a senha recuperada no prompt de `cryptsetup`. O arquivo não exige uma máquina Windows nem AttackBox:

```bash
sudo cryptsetup open --type tcrypt --veracrypt 'KAPE/C/Users/vera/Documents/backup' vera_vault
sudo mkdir -p /mnt/vera_vault
sudo mount -o ro /dev/mapper/vera_vault /mnt/vera_vault
find /mnt/vera_vault/secret_financial_documents -maxdepth 1 -type f
```

O CSV `transactions_q3.csv` contém uma linha de ajuste de imagem por valor zero. O outro arquivo é uma fatura PDF sem texto selecionável. Renderize a primeira página e examine visualmente a primeira linha da tabela:

```bash
pdftoppm -f 1 -singlefile -png -r 150 \
  '/mnt/vera_vault/secret_financial_documents/important_invoice_byte_lotus.pdf' invoice
```

Transcreva a resposta com atenção aos caracteres `1` e `l`.

Resposta: `THM{1t_...}`

Ao terminar, desmonte o volume:

```bash
sudo umount /mnt/vera_vault
sudo cryptsetup close vera_vault
```

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice Hacker Holidays 2026](README.md)
