# GoldenEye

Guia da sala [GoldenEye](https://tryhackme.com/room/goldeneye). Inicie somente a Lab Machine e use a Kali local conectada à VPN. O caminho passa por enumeração web e POP3, acesso ao Moodle, execução de comando no corretor ortográfico e elevação local de privilégio. As credenciais e a flag ficam fora do guia.

## 1. Portas e aplicação web

Faça uma varredura TCP completa e identifique os serviços:

```bash
nmap -Pn -sT -sV -p- <IP>
curl -s http://<IP>/
curl -s http://<IP>/terminal.js
```

O JavaScript contém comentários com o nome de uma conta e a senha codificada como entidades HTML numéricas. Decodifique as entidades, sem executar o script, e use as credenciais no caminho indicado pela própria página. Inspecione também os comentários HTML desse caminho: eles apontam outros usuários relevantes.

## 2. Correio POP3

O serviço POP3 usa uma porta alta, identificada na varredura. A senha da página web não é reutilizada no correio. Teste um dicionário pequeno antes de listas grandes; a sala sugere Hydra e a Kali inclui `fasttrack.txt`:

```bash
hydra -l <USUARIO> -P /usr/share/wordlists/fasttrack.txt -s <PORTA_POP3> -t 8 -f <IP> pop3
curl -u '<USUARIO>:<SENHA>' pop3://<IP>:<PORTA_POP3>/
curl -u '<USUARIO>:<SENHA>' pop3://<IP>:<PORTA_POP3>/1
```

Leia todas as mensagens das caixas encontradas. Elas revelam o endereço interno do Moodle, novas contas e senhas. Registre a origem de cada credencial, pois um usuário pode ter senhas diferentes na web e no POP3.

## 3. Moodle e conta administrativa

O Moodle exige um nome de host específico. Na Kali, adicione `<IP> <DOMINIO>` ao `/etc/hosts`; para consultas por `curl`, a alternativa pontual é `--resolve <DOMINIO>:80:<IP> --noproxy '*'`. Evite acessar o domínio público sem apontá-lo para a Lab Machine.

Entre com a conta obtida no POP3 e examine mensagens, perfis e arquivos privados. Uma segunda caixa de correio leva a outra conta do Moodle; seus arquivos apresentam um anexo JPEG. Inspecione os metadados com `exiftool` e decodifique o campo Base64 de descrição para chegar à senha administrativa. Valide a autenticação antes de alterar a configuração.

## 4. Execução de comando pelo corretor

Na administração do Moodle, procure por `spell`. Ajuste `Spell engine` para `PSpellShell` e inspecione `Path to aspell`. A versão do laboratório constrói um comando de shell a partir desse caminho; um valor com substituição de comando pode executar código quando o serviço de correção é chamado. Acione o corretor no editor ou envie uma requisição JSON ao endpoint do plugin:

```text
POST /gnocertdir/lib/editor/tinymce/tiny_mce/3.4.9/plugins/spellchecker/rpc.php
Content-Type: application/json

{"id":"c0","method":"checkWords","params":["en",["teh"]]}
```

Receba a conexão reversa em uma porta que o alvo consiga alcançar. Confirme com `id` que a shell é do usuário do servidor web. A [análise da Cisco Talos](https://talos.talosintelligence.com/vulnerability_reports/TALOS-2021-1277) documenta o mecanismo de injeção da configuração `aspellpath`; a sala usa uma versão antiga do Moodle.

## 5. Elevação local e prova

Na shell, confira `uname -r`, `id` e o compilador disponível. A sala aponta um exploit local de OverlayFS, [Exploit-DB 37292](https://www.exploit-db.com/exploits/37292). Copie o código para a máquina alvo e revise as chamadas ao compilador embutidas no arquivo: o laboratório pode oferecer `cc` em vez de `gcc`. Compile e execute somente na Lab Machine. Depois de confirmar `uid=0`, procure o arquivo oculto de flag em `/root`.

Responda às perguntas em ordem e confira 100% na sala. Encerre a Lab Machine e apague as cópias temporárias, cookies de sessão e scripts usados na Kali. O guia preserva os métodos, sem publicar as respostas completas.

Na pergunta sobre a porta 55007, confirme o banner do serviço na sua instância: algumas análises confundem o cliente usado na conexão com o protocolo servido.

## Etapas por pergunta

### Tarefa 1, pergunta 1 - conectar e iniciar máquina

Inicie a Lab Machine, anote o IP e confirme conectividade da Kali pela VPN antes da varredura.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 1, pergunta 2 - portas abertas

Conte as linhas `open` da varredura `nmap -Pn -sT -sV -p- <IP>`; a porta POP3 alta também entra na contagem.

Resposta: `...`

### Tarefa 1, pergunta 3 - inspecionar site e scripts

Abra a página HTTP e leia `terminal.js` com o `curl` indicado. A etapa só pede confirmação da análise.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 1, pergunta 4 - usuário com senha padrão

Nos comentários de `terminal.js`, identifique a conta para acesso ao terminal web. Confira o nome na tela de autenticação antes de copiá-lo.

Resposta: `bor...`

### Tarefa 1, pergunta 5 - senha

No mesmo JavaScript, extraia as entidades HTML numéricas da senha e decodifique-as localmente. Valide a sequência resultante no login web.

Resposta: `Inv...`

### Tarefa 1, pergunta 6 - entrar no site

Use o usuário e a senha decodificada no caminho indicado pela página inicial; confirme que a área protegida abriu.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 2, pergunta 1 - reutilização da senha

Teste a credencial web na porta POP3 da varredura e compare o resultado. A pergunta só pede confirmar essa verificação.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 2, pergunta 2 - nova senha de Boris

Teste uma lista pequena para a conta POP3 identificada usando o Hydra acima. Valide a senha retornada lendo a caixa com `curl -u` ou cliente POP3.

Resposta: `sec...`

### Tarefa 2, pergunta 3 - serviço na porta 55007

Confira o banner da porta com `nmap -sV -p55007 <IP>` e uma conexão ao serviço. Anote separadamente o protocolo servido e o cliente usado para acessá-lo; os registros privados divergem sobre qual a sala aceita.

Resposta: Pendente

### Tarefa 2, pergunta 4 - entrar no serviço

Autentique na porta POP3 alta com a senha recuperada e liste as mensagens da caixa para confirmar o acesso.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 2, pergunta 5 - conteúdo encontrado

Leia todas as mensagens retornadas pela caixa POP3. A resposta é o tipo de conteúdo encontrado, e não uma senha ou endereço.

Resposta: `ema...`

### Tarefa 2, pergunta 6 - usuário que decifra Boris

Compare os remetentes e os textos das mensagens da primeira caixa. A mensagem que descreve a decifração identifica outra usuária.

Resposta: `nat...`

### Tarefa 2, pergunta 7 - obter outras senhas

Teste a conta revelada pelas mensagens no POP3 com a lista apropriada e leia sua caixa. Confirme a etapa após recuperar as novas pistas.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 2, pergunta 8 - continuar enumeração

Registre o endereço interno do Moodle e as contas citadas nas mensagens; só então avance ao acesso web.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 3, pergunta 1 - configurar hosts

Mapeie `<IP> <DOMINIO>` no `/etc/hosts` da Kali ou use `curl --resolve <DOMINIO>:80:<IP>`. Confirme que o hostname chega à Lab Machine.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 3, pergunta 2 - abrir Moodle

Abra o endereço interno encontrado no POP3 com o hostname mapeado e confira a tela de login do Moodle.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 3, pergunta 3 - usuário com acesso

Na mensagem POP3 que apresenta o Moodle, copie a conta indicada e confirme seu login na aplicação.

Resposta: `xen...`

### Tarefa 3, pergunta 4 - outro usuário

Leia as mensagens e perfis acessíveis no Moodle para identificar a segunda conta mencionada no fluxo.

Resposta: `d...`

### Tarefa 3, pergunta 5 - senha de Doak

Recupere a senha dessa segunda conta na mensagem POP3 correspondente e valide-a ao entrar no Moodle.

Resposta: `g...`

### Tarefa 3, pergunta 6 - explorar serviços e e-mails

Examine os e-mails e o perfil da segunda conta após autenticar; a etapa apenas confirma a exploração.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 3, pergunta 7 - usuário encontrado por Doak

Leia os arquivos ou mensagens privados da segunda conta no Moodle. Eles nomeiam o usuário administrativo que aparece na pergunta.

Resposta: `dr_...`

### Tarefa 3, pergunta 8 - senha do usuário anterior

Baixe o JPEG anexado, execute `exiftool <IMAGEM>` e decodifique o campo Base64 de descrição. Teste a senha extraída no login administrativo.

Resposta: `4En...`

### Tarefa 3, pergunta 9 - explorar arquivos Moodle

Abra o perfil e os arquivos privados da conta obtida; confirme que o anexo JPEG está disponível.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 3, pergunta 10 - examinar anexo

Inspecione os metadados do JPEG com `exiftool` e decodifique o Base64. Esta pergunta é apenas uma confirmação.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 3, pergunta 11 - entrar como administrador

Valide no Moodle a senha recuperada dos metadados antes de alterar as opções de correção ortográfica.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 3, pergunta 12 - obter shell

Configure `PSpellShell`, ajuste `Path to aspell`, acione `checkWords` e confirme `id` na shell do usuário web.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 4, pergunta 1 - enumerar ferramentas

Na shell web, execute `id`, `uname -r` e verifique quais compiladores estão instalados. Confirme a etapa de enumeração.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 4, pergunta 2 - versão do kernel

Copie a cadeia completa emitida por `uname -r` na Lab Machine antes de escolher a versão do exploit OverlayFS.

Resposta: `3.1...`

### Tarefa 4, pergunta 3 - obter exploit OverlayFS

Leia o aviso do Exploit-DB 37292, transfira o código para a Lab Machine e verifique seu conteúdo antes de compilar.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 4, pergunta 4 - ferramenta de desenvolvimento

Execute `command -v cc gcc` e confirme qual compilador existe no alvo; adapte as chamadas no código local. O campo da sala só pede confirmar essa etapa.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 4, pergunta 5 - flag root

Compile e execute o exploit somente na Lab Machine, confirme `uid=0` com `id` e localize o arquivo oculto de flag em `/root` com `ls -la /root`. Leia-o e copie o valor completo.

Resposta: `568...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
