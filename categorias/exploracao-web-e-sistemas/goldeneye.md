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

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | conectar e iniciar máquina | Sem resposta; clique em **Check** |
| 1 | 2 | portas abertas | `...` |
| 1 | 3 | inspecionar site e scripts | Sem resposta; clique em **Check** |
| 1 | 4 | usuário com senha padrão | `bor...` |
| 1 | 5 | senha | `Inv...` |
| 1 | 6 | entrar no site | Sem resposta; clique em **Check** |
| 2 | 1 | reutilização da senha | Sem resposta; clique em **Check** |
| 2 | 2 | nova senha de Boris | `sec...` |
| 2 | 3 | serviço na porta 55007 | `tel...` |
| 2 | 4 | entrar no serviço | Sem resposta; clique em **Check** |
| 2 | 5 | conteúdo encontrado | `ema...` |
| 2 | 6 | usuário que decifra Boris | `nat...` |
| 2 | 7 | obter outras senhas | Sem resposta; clique em **Check** |
| 2 | 8 | continuar enumeração | Sem resposta; clique em **Check** |
| 3 | 1 | configurar hosts | Sem resposta; clique em **Check** |
| 3 | 2 | abrir Moodle | Sem resposta; clique em **Check** |
| 3 | 3 | usuário com acesso | `xen...` |
| 3 | 4 | outro usuário | `do...` |
| 3 | 5 | senha de Doak | `go...` |
| 3 | 6 | explorar serviços e e-mails | Sem resposta; clique em **Check** |
| 3 | 7 | usuário encontrado por Doak | `dr_...` |
| 3 | 8 | Senha do usuário encontrado na pergunta anterior | `4En...` |
| 3 | 9 | explorar arquivos Moodle | Sem resposta; clique em **Check** |
| 3 | 10 | examinar anexo | Sem resposta; clique em **Check** |
| 3 | 11 | entrar como administrador | Sem resposta; clique em **Check** |
| 3 | 12 | obter shell | Sem resposta; clique em **Check** |
| 4 | 1 | enumerar ferramentas | Sem resposta; clique em **Check** |
| 4 | 2 | versão do kernel | `3.1...` |
| 4 | 3 | obter exploit OverlayFS | Sem resposta; clique em **Check** |
| 4 | 4 | ferramenta de desenvolvimento | Sem resposta; clique em **Check** (compilador disponível: `...`) |
| 4 | 5 | flag root | `568...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
