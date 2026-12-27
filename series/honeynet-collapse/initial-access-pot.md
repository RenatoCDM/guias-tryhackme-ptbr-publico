# Initial Access Pot

[Abrir a sala no TryHackMe](https://tryhackme.com/room/initialaccesspot)

O primeiro dia da investigação ocorre no servidor Linux `deceptipot-demo`. Inicie a Lab Machine, copie seu IP e conecte-se por SSH com as credenciais mostradas na tarefa. Os comandos abaixo são executados **no servidor alvo**. Uma máquina local conectada à VPN ou a AttackBox do TryHackMe servem para estabelecer o SSH.

```bash
ssh ubuntu@<IP_DA_LAB_MACHINE>
```

## Tarefa 1, pergunta 1 - Which web page did the attacker attempt to brute force?

Conte os caminhos requisitados no log do Apache. O volume anormal de requisições de autenticação destaca a página sobre a qual houve tentativa de força bruta. Inspecione também as linhas correspondentes para ver a origem e o período do ataque.

```bash
cut -d' ' -f7 /var/log/apache2/access.log | sort | uniq -c | sort -nr | head -25
grep 'wp-login' /var/log/apache2/access.log | head
```

Resposta: `/wp...`

## Tarefa 1, pergunta 2 - What is the absolute path to the backdoored PHP file?

No mesmo log, procure as requisições ao editor de temas do WordPress. Elas mostram qual tema e qual arquivo o invasor editou. Localize o arquivo no diretório da instalação e procure trechos PHP que executam um comando recebido numa requisição HTTP.

```bash
grep 'theme-editor' /var/log/apache2/access.log | tail -25
find /var/www/html/wordpress/wp-content/themes -name '*.php' -type f -printf '%TY-%Tm-%Td %TH:%TM %p\n' | sort -r | head -30
grep -nE 'system\(|\$_POST|\$_GET' <CAMINHO_PHP_MODIFICADO>
```

O bloco adicionado ao template invoca `system()` com o parâmetro `cmd`, protegido apenas por um parâmetro de consulta. Esse é o backdoor a identificar na pergunta.

Resposta: `/va...`

## Tarefa 1, pergunta 3 - Which file path allowed the attacker to escalate to root?

A sala informa que o Auditd possui regras fora do padrão. Leia-as e depois examine a trilha de processos e acessos a arquivos. Os registros mostram a leitura de uma chave privada de SSH guardada em `/etc/ssh` e, em seguida, uma conexão SSH para `root@localhost` com essa chave.

```bash
sudo cat /etc/audit/rules.d/audit.rules
sudo grep -E 'id_ed25519|root@localhost|/tmp/key' /var/log/audit/audit.log
sudo ls -l <CAMINHO_DA_CHAVE>
```

Resposta: `/et...`

## Tarefa 1, pergunta 4 - Which IP was port-scanned after the privilege escalation?

Depois da escalada, o histórico de comandos do administrador registra uma varredura de endereços internos. O `ping` descobre um host ativo e chamadas `nc` testam portas desse mesmo IP.

```bash
sudo grep -E 'for ip|ping|nc ' /root/.bash_history
```

Resposta: `172...`

## Tarefa 1, pergunta 5 - What is the MD5 hash of the malware persisting on the host?

O histórico também mostra a transferência de um arquivo compactado e a execução de seu script de instalação. Examine os serviços do systemd para localizar a persistência. Um serviço que se apresenta como processo de trabalho do kernel executa um binário em `/usr/sbin`; confirme seu tipo e calcule o hash do **binário**, não do arquivo `.service`.

```bash
sudo grep -E 'scp |tar |run.sh' /root/.bash_history
sudo cat /etc/systemd/system/kworker.service
sudo file /usr/sbin/kworker
sudo md5sum /usr/sbin/kworker
```

Resposta: `d6f...`

## Tarefa 1, pergunta 6 - Can you access the DeceptiPot in recovery mode?

O arquivo de configuração original foi deixado no diretório do administrador, apesar do aviso explícito no README para removê-lo. Leia-o e localize o parâmetro `reckey` na seção `[security]`. A ajuda do executável revela a opção `-r` para usar a chave de recuperação. Execute a opção com o valor obtido no laboratório.

```bash
sudo cat /root/deceptipot/README.md
sudo cat /root/deceptipot/deceptipot.conf
sudo /usr/bin/deceptipot --help
sudo /usr/bin/deceptipot -r '<VALOR_DE_RECKEY>'
```

Resposta: `THM{acc...}`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.
