# kiba

Sala: [kiba](https://tryhackme.com/room/kiba) · Categoria: Challenge

## Kibana e execução

Inicie a Lab Machine, aguarde os serviços e enumere as portas. O Kibana fica na porta `5601`.

### Pergunta 1 - técnica

Pesquise os avisos da versão observada do Kibana e identifique a falha da interface Timelion que executa código. A descrição do aviso nomeia a técnica explorada; confirme-a no payload de prova de conceito.

Resposta: `pro...`

### Pergunta 2 - versão

Abra o painel Kibana ou examine seus arquivos de instalação e copie a versão completa exibida. Compare-a com a faixa afetada no aviso antes de executar qualquer payload.

Resposta: `6.5...`

### Pergunta 3 - CVE

Na mesma pesquisa de avisos para a interface Timelion, copie o identificador CVE da falha de execução de código correspondente à versão local.

Resposta: `CVE...`

Revise o payload de prova de conceito e configure o endereço da interface VPN da Kali para receber uma shell. Confirme o usuário do processo com `id` após a conexão.

### Pergunta 4 - flag do usuário

Na shell da aplicação, localize `user.txt` no diretório pessoal do usuário e leia o arquivo. Copie a flag inteira antes de tentar elevação.

Resposta: `THM{1s_...}`

## Capabilities e root

### Pergunta 5 - estudar capabilities

Leia `man capabilities` e confira como capabilities de arquivo podem conceder troca de UID a um executável. A etapa da sala só pede confirmação dessa leitura.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 6 - comando

Consulte a ajuda de `getcap` para achar sua opção recursiva e execute `getcap -r / 2>/dev/null`. Localize o Python em `.hackmeplease` com `cap_setuid` e copie o nome do comando utilizado na enumeração.

Resposta: `get...`

### Pergunta 7 - flag de root

Invoque o Python encontrado para executar `os.setuid(0)` e abrir uma shell. Confirme `id` como root, leia `/root/root.txt`, encerre a VM e limpe os arquivos temporários.

Resposta: `THM{pr1...}`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
