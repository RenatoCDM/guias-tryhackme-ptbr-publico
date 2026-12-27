# Chrome

Sala: [Chrome](https://tryhackme.com/room/chrome) · Challenge · Hard

O ZIP da tarefa contém uma captura de rede. Toda a análise pode ser feita na Kali local, sem iniciar AttackBox ou Lab Machine. Confirme primeiro o MD5 do arquivo baixado com o valor exibido na sala. Trate o executável extraído como amostra de análise: leia seu código, mas não o execute.

## Preparação dos artefatos

Extraia `traffic.pcapng` de `chromefiles.zip`. O tráfego SMB contém um executável .NET chamado `transfer.exe` e o arquivo `encrypted_files`. Exporte os objetos SMB com o TShark:

```bash
mkdir -p "$HOME/chrome-lab/smb"
unzip -p chromefiles.zip traffic.pcapng > "$HOME/chrome-lab/traffic.pcapng"
tshark -r "$HOME/chrome-lab/traffic.pcapng" \
  --export-objects "smb,$HOME/chrome-lab/smb"
find "$HOME/chrome-lab/smb" -maxdepth 1 -type f -printf '%f\n'
```

Os nomes exportados podem conter `%5c`, representação da barra invertida do caminho SMB. Identifique os dois arquivos pelo sufixo. Examine o executável com `file` e `monodis`:

```bash
TRANSFER=$(find "$HOME/chrome-lab/smb" -maxdepth 1 -type f -name '*transfer.exe' -print -quit)
ENCRYPTED=$(find "$HOME/chrome-lab/smb" -maxdepth 1 -type f -name '*encrypted_files' -print -quit)
file "$TRANSFER" "$ENCRYPTED"
monodis "$TRANSFER" | grep -n -E 'ldstr|Aes::Create|set_Key|set_IV'
```

No método `Main`, as duas primeiras strings carregadas por `ldstr` são a chave de 32 caracteres e o IV de 16 caracteres. O programa os converte em bytes UTF-8, cria um objeto AES com modo padrão CBC e grava o resultado em `encrypted_files`. Copie as duas strings para variáveis e decifre o arquivo; os valores hexadecimais abaixo são calculados a partir das strings encontradas na amostra, não são valores para adivinhar:

```bash
read -r -p 'Chave de 32 caracteres: ' KEY_ASCII
read -r -p 'IV de 16 caracteres: ' IV_ASCII
KEY_HEX=$(printf %s "$KEY_ASCII" | xxd -p -c 256)
IV_HEX=$(printf %s "$IV_ASCII" | xxd -p -c 256)
openssl enc -aes-256-cbc -d -K "$KEY_HEX" -iv "$IV_HEX" \
  -in "$ENCRYPTED" -out "$HOME/chrome-lab/files.zip"
file "$HOME/chrome-lab/files.zip"
unzip -oq "$HOME/chrome-lab/files.zip" -d "$HOME/chrome-lab/profile"
```

## Resolução

### Tarefa 1, pergunta 1 - What is the first password that we find?

O ZIP decifrado contém o perfil do Chrome, o banco `Default/Login Data`, o arquivo `Local State` e a chave mestra DPAPI em `AppData/Roaming/Microsoft/Protect/<SID>/`. A primeira pergunta pede a senha que protege essa chave mestra. Gere seu hash com `DPAPImk2john` usando o SID do diretório e teste a lista de palavras da Kali:

```bash
PROTECT="$HOME/chrome-lab/profile/AppData/Roaming/Microsoft/Protect"
SID=$(find "$PROTECT" -mindepth 1 -maxdepth 1 -type d -printf '%f\n' | head -1)
MASTERKEY_FILE=$(find "$PROTECT/$SID" -maxdepth 1 -type f -print -quit)
DPAPImk2john -S "$SID" -mk "$MASTERKEY_FILE" -c local \
  > "$HOME/chrome-lab/masterkey.hash"
gzip -dc /usr/share/wordlists/rockyou.txt.gz | \
  john --format=DPAPImk --stdin "$HOME/chrome-lab/masterkey.hash"
john --show --format=DPAPImk "$HOME/chrome-lab/masterkey.hash"
```

Anote a senha descoberta. Use-a para obter a chave mestra DPAPI em hexadecimal:

```bash
read -r -s -p 'Senha da chave mestra: ' MASTER_PASSWORD; echo
impacket-dpapi masterkey -file "$MASTERKEY_FILE" -sid "$SID" \
  -password "$MASTER_PASSWORD"
unset MASTER_PASSWORD
```

Copie somente a sequência após `Decrypted key:` da saída. Ela começa com `0x` e pode ser passada diretamente ao script auxiliar da próxima etapa. A senha de autenticação SMB, se analisada à parte, não é a senha da primeira pergunta.

Resposta: `bub...`

### Tarefa 1, pergunta 2 - What is the URL found in the first index? Fully defang the URL

O `Local State` guarda a chave AES do Chrome como um blob DPAPI. O [script auxiliar](scripts/chrome_decrypt_logins.py) retira o prefixo `DPAPI`, usa a chave mestra recuperada para decifrar esse blob e abre `Default/Login Data`. As senhas das duas linhas são decifradas com AES-GCM; os endereços saem defangados no formato aceito pela sala.

```bash
REPO="$HOME/guias-tryhackme-ptbr-publico"
PROFILE="$HOME/chrome-lab/profile/AppData/Local/Google/Chrome/User Data"
read -r -p 'Decrypted key (hexadecimal): ' MASTERKEY_HEX
python3 "$REPO/categorias/forense-criptografia-e-reversao/scripts/chrome_decrypt_logins.py" \
  "$PROFILE" "$MASTERKEY_HEX"
unset MASTERKEY_HEX
```

Na saída do script, selecione a primeira linha do banco `Login Data` e leia `origin_url`. Aplique o formato defangado pedido pela sala (`http` → `hxxp`, `.` → `[.]`), preservando caminho e esquema.

Resposta: `hxx...`

### Tarefa 1, pergunta 3 - What is the password found in the first index?

Na mesma primeira linha, leia a coluna de senha decifrada pelo script a partir de `password_value`. A chave AES vem de `Local State` e foi aberta com a chave mestra DPAPI da pergunta 1. Copie o valor exibido sem espaços adicionais.

Resposta: `Sup...`

### Tarefa 1, pergunta 4 - What is the URL found in the second index? Fully defang the URL

Selecione a segunda linha de `Login Data`, leia seu `origin_url` e aplique a mesma defangização usada na pergunta 2. Confira o índice para não enviar novamente o primeiro endereço.

Resposta: `hxx...`

### Tarefa 1, pergunta 5 - What is the password found in the second index?

Leia a senha decifrada da segunda linha do script e confira que ela corresponde ao `origin_url` da pergunta 4. Envie exatamente o texto de `password_value` após a decifragem AES-GCM.

Resposta: `Sup...`

Confirme **Correct Answer** em cada pergunta e apague as cópias locais do ZIP e dos arquivos extraídos depois da análise.

## Arquivos auxiliares

- [chrome_decrypt_logins.py](scripts/chrome_decrypt_logins.py) - Decifra o blob DPAPI do `Local State`, lê o banco `Login Data` e mostra as duas credenciais com URLs defangadas.
