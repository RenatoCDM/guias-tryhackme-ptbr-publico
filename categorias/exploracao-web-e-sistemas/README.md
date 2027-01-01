# Exploração web e sistemas

Guias e referências de salas e Networks independentes sobre exploração de aplicações, serviços, sistemas e contêineres. Nos Challenges, cada guia reúne as etapas de reconhecimento, exploração e obtenção das provas; nas salas walkthrough, as instruções da própria sala bastam para encontrar as respostas.

| Sala | Assuntos principais |
| --- | --- |
| [ADCS: NTLM Relay](https://tryhackme.com/room/adcsntlmrelay) | Enumeração AD CS, coerção NTLM pelo Print Spooler, relay ESC8 para Web Enrollment, PKINIT e acesso SMB; os procedimentos da sala bastam para as respostas. |
| [Advanced Container Escape Techniques](https://tryhackme.com/room/advancedcontainerattacks) | Escalada via volume compartilhado, montagem de disco do host, leitura de dispositivo e `CAP_SYS_MODULE`; os procedimentos da sala bastam para as respostas. |
| [Adventure Time](adventure-time.md) | FTP, EXIF, cifras, Spoon, steghide, SSH e Exim. |
| [Agent Sudo](agent-sudo.md) | User-Agent, FTP, ZIP em PNG, steghide, SSH e sudo. |
| [Anonymous](anonymous.md) | FTP anônimo, script agendado, SMB e elevação via SUID/env. |
| [Anonymous Playground](anonymous-playground.md) | Cookie, cifra de pares de letras, overflow SUID e tar em cron. |
| [Anthem](anthem.md) | Umbraco, pistas em HTML, RDP e permissões NTFS. |
| [Archangel](archangel.md) | Hospedagem virtual, LFI, log poisoning, cron e PATH hijacking. |
| [Attacking Legacy Wi-Fi](https://tryhackme.com/room/attackinglegacywifi) | WEP, captura de IVs, recuperação de chave, falsificação de tráfego e WPS. |
| [Attacking Open and WPA2-PSK Networks](https://tryhackme.com/room/attackingopenandwpa2psknetworks) | Captura de handshakes, análise de redes abertas, WPA2-PSK e testes de autenticação; os procedimentos da sala bastam para as respostas. |
| [Azure: Privilege Escalation](https://tryhackme.com/room/azureprivesc) | Investigação de alerta no Azure, disco de VM, papéis e elevação de privilégios. |
| [Bandit](bandit.md) | ATS request smuggling, XSS, upload PHP, SSH, WinRM restrito e injeção em PowerShell. |
| [Basic Pentesting](basic-pentesting.md) | Enumeração web e SMB, Hydra, SSH e John para chave privada. |
| [Biohazard](biohazard.md) | Enumeração web, cifras e codificações, esteganografia, FTP, SSH e elevação de privilégios. |
| [Boiler CTF](boiler-ctf.md) | FTP anônimo, Joomla, credenciais em backup, SSH e SUID find. |
| [Borderlands](borderlands.md) | Git exposto, APK e Vigenère, SQLi, pivô por vsftpd e sequestro de rotas BGP. |
| [Brainpan 1](brainpan-1.md) | Buffer overflow em PE executado no Wine, shellcode Linux x86 e sudo no paginador. |
| [Brute It](brute-it.md) | Login web, Hydra, chave SSH, John e leitura privilegiada com sudo. |
| [Carpe Diem 1](carpe-diem-1.md) | Vazamento de memória, XSS cego, GraphQL interno, decriptação e KeePass. |
| [Capture Returns](capture-returns.md) | Automação de CAPTCHAs, enumeração de credenciais e sessão autenticada. |
| [Clocky](clocky.md) | Token de reset por horário, SSRF, MySQL e hashes de senha. |
| [CMSpit](cmspit.md) | Cockpit CMS, injeção NoSQL, MongoDB, ExifTool e DJVU. |
| [Constrained Language Mode Bypass](https://tryhackme.com/room/constrainedlanguagemodebypass) | PowerShell CLM, runspace via InstallUtil, caminho confiável gravável, CLMFlip em memória e telemetria Windows; os procedimentos da sala bastam para as respostas. |
| [Contrabando](contrabando.md) | Leitura de arquivo, divisão de requisição HTTP, SSRF, SSTI em Jinja e escalada pelo `sudo` com Python 2. |
| [ConvertMyVideo](convertmyvideo.md) | Injeção de comando em `yt_url`, Basic Auth e cron gravável. |
| [Couch](couch.md) | CouchDB exposto, credenciais em JSON, SSH e API Docker local. |
| [Crocc Crew](crocc-crew.md) | SMB, LDAP, Kerberoasting, delegação Kerberos, DCSync e WinRM. |
| [Cross-Forest Trust Exploitation](cross-forest-trust-exploitation.md) | AD CS ESC1, autenticação por certificado, grupos estrangeiros, shadow principals, Kerberoasting e DCSync entre florestas. |
| [CTF collection Vol.2](ctf-collection-vol-2.md) | Enumeração web, SQL injection, cabeçalhos HTTP, cookies, JavaScript e decodificação de dados. |
| [CyberCrafted](cybercrafted.md) | Virtual hosts, SQLi, hash SHA-1, plugin Minecraft, SSH e GNU Screen. |
| [Daily Bugle](daily-bugle.md) | Joomla, SQL injection, hash bcrypt, edição de template e plugin sudo do yum. |
| [Dave's Blog](daves-blog.md) | NoSQL injection, JWT, execução no Node.js, MongoDB e overflow em binário sudo. |
| [Different CTF](different-ctf.md) | WordPress, esteganografia, FTP, hospedagem virtual, autenticação local e SUID. |
| [DX2: Hell's Kitchen](dx2-hells-kitchen.md) | Cookie Base58, SQLi SQLite, WebSocket, troca de usuários e NFS via VPN. |
| [dogcat](dogcat.md) | LFI, log poisoning, sudo/env e escape de contêiner via backup. |
| [Dotwut's ModelForge](dotwuts-modelforge.md) | PickleScan, desserialização Python, escape de contêiner por hooks e escalada via sudo/rsync. |
| [Drupal Commerce: CVE-2026-118539](https://tryhackme.com/room/drupalcve2026118539) | Rotas e acesso a entidades no Drupal Commerce, exploração e correção da CVE. |
| [Easy Peasy](easy-peasy.md) | Enumeração de duas portas web, Base64/62, steganografia, SSH e cron. |
| [El Bandito](el-bandito.md) | Normalização de caminho entre Nginx e Spring Boot, H2.CL, captura de requisição de bot e cookie. |
| [Enterprise](enterprise.md) | GitHub e histórico Git, Kerberoasting, RDP e serviço Windows com caminho sem aspas. |
| [EnterPrize](enterprize.md) | TYPO3, desserialização, HMAC, biblioteca compartilhada, SSH e NFS sem root squash. |
| [envizon](envizon.md) | Notas Hashids, upload de NSE, contêiner, backup Borg e SSH. |
| [Exfilibur](exfilibur.md) | BlogEngine.NET, travessia de diretórios, XXE, execução ASP.NET e `SeImpersonatePrivilege`. |
| [Extract](extract.md) | SSRF, gopher, aplicação Next.js interna, cabeçalho de middleware e cookie PHP serializado. |
| [For Business Reasons](for-business-reasons.md) | WordPress, pivô entre contêiner e host, túnel Chisel e LXD. |
| [Fusion Corp](fusion-corp.md) | IIS, planilha ODS, AS-REP roasting, LDAP, WinRM e `SeBackupPrivilege`. |
| [GoldenEye](goldeneye.md) | Enumeração web e POP3, Moodle, injeção em Aspell e elevação local via OverlayFS. |
| [HA Joker CTF](ha-joker-ctf.md) | Enumeração HTTP, Basic Auth, backup Joomla, hash bcrypt e LXD. |
| [Hack Back](hack-back.md) | Engenharia reversa de binário Windows, automação de e-mail e contrato Solidity. |
| [hc0n Christmas CTF](hc0n-christmas-ctf.md) | Cookie CBC, cifra AES, SSH e ROP em binário SUID. |
| [Hamlet](hamlet.md) | FTP, WebAnno, arquivos PHP em repositório, yescrypt e escape de contêiner. |
| [Holo](holo.md) | Vhosts, LFI, RCE, Docker, pivô, reset de senha, PrintNightmare e NoPac. |
| [IIS2Bleed: CVE-2026-145705](https://tryhackme.com/room/iis2bleedcve2026145705) | IIS, nomes curtos, cache de configuração e análise da CVE. |
| [Internal](internal.md) | WordPress, editor de tema, SSH, túnel local e console Groovy do Jenkins. |
| [Iron Corp](iron-corp.md) | DNS, autenticação HTTP, SSRF, injeção de comando e token Windows. |
| [IronHold](ironhold.md) | Actuator, vazamento de credencial, SQLi, alteração de papel e desserialização Java. |
| [Jack](jack.md) | WordPress, User Role Editor, editor de plugin, chave SSH e módulo Python gravável. |
| [Jackpot](jackpot.md) | Ponte XFS de caixa eletrônico, análise de ELF, código de supervisor e dispensador simulado. |
| [Jurassic Park](jurassic-park.md) | SQL injection na loja, enumeração de banco, SSH, pistas locais e sudo/scp. |
| [K2](k2.md) | XSS cego, SQLi, senhas em logs, Active Directory, Backup Operators, tarefa agendada e RBCD. |
| [Kerberos Tickets](https://tryhackme.com/room/kerberostickets) | KDC, TGT, tickets de serviço e análise de autenticação Kerberos. |
| [Kernel Blackout](kernel-blackout.md) | Driver Windows, `_EPROCESS`, WinDbg, DKOM e ocultação de processo no laboratório. |
| [kiba](kiba.md) | Kibana, prototype pollution, CVE-2019-7609 e capabilities. |
| [Ledger](ledger.md) | LDAP anônimo, senha em descrição, RDP, AD CS ESC1 e Kerberos. |
| [Lian_Yu](lian-yu.md) | Diretórios web, Base58, FTP, esteganografia, SSH e pkexec. |
| [Looking Glass](looking-glass.md) | Busca binária espelhada, Vigenère, cron no reboot, pivô entre usuários e sudo por host. |
| [Lunizz CTF](lunizz-ctf.md) | MySQL, executor web, Base64 e bcrypt, pista OSINT e serviço local privilegiado. |
| [M4tr1x: Exit Denied](m4tr1x-exit-denied.md) | MyBB, GPG, MySQL, SSH-TOTP, SUID Pandoc e provas locais. |
| [Misguided Ghosts](misguided-ghosts.md) | Port knocking, XSS, injeção de comando, RSA, SMB e socket tmux. |
| [Mnemonic](mnemonic.md) | FTP, ZIP e SSH, Base64, senha em imagem e execução privilegiada em Python. |
| [Moebius](moebius.md) | SQL injection aninhada, HMAC, filtros PHP, escape de contêiner e MariaDB. |
| [Motunui](motunui.md) | SMB, PCAP, API de tarefas agendadas, Packet Tracer e segredos de sessão TLS. |
| [Mountaineer](mountaineer.md) | Travessia em alias nginx, Roundcube, plugin WordPress, KeePass e histórico. |
| [n8n: CVE-2026-119408](https://tryhackme.com/room/n8ncve2026119408) | Nós de código no n8n, escape de vm2, detecção e correção. |
| [NahamStore](nahamstore.md) | XSS, redirecionamento, CSRF, IDOR, LFI, SSRF, XXE, RCE e SQLi. |
| [Nax](nax.md) | Elementos químicos, Piet, Nagios XI e execução remota autenticada. |
| [NemesIIS - CVE-2026-142748](https://tryhackme.com/room/nemesiiscve2026142748) | IIS e ASP.NET, tratamento de caminhos, configuração web e análise da CVE. |
| [Ninja Skills](ninja-skills.md) | Busca de arquivos, metadados, regex IPv4, SHA-1 e permissões Linux. |
| [Node2Shell: CVE-2026-111497](https://tryhackme.com/room/brotlicve2026111497) | Compressão Brotli malformada no Node.js, execução de código, validação da CVE e leitura da flag; os procedimentos da sala bastam para as respostas. |
| [One Piece](one-piece.md) | FTP anônimo, esteganografia, pistas web, cookies, decodificação e sudo/less. |
| [Operation Endgame](operation-endgame.md) | Kerberoasting, BloodHound, GenericWrite, RDP e execução administrativa no AD. |
| [Operation Reroute](operation-reroute.md) | BGP, prefixo mais específico, roteamento e captura de consultas DNS. |
| [Plant Photographer](plant-photographer.md) | Traceback Flask, SSRF, leitura de arquivo local, PDF interno e console Werkzeug. |
| [Plotted-EMR](plotted-emr.md) | OpenEMR, MariaDB sem senha, execução autenticada, injeção em `rsync` pelo cron e capabilities. |
| [Plotted-LMS](plotted-lms.md) | Moodle, CVE-2020-14321, injeção em tarefa cron e logrotate; a rota depende de PHP funcional na Lab Machine. |
| [Poster](poster.md) | PostgreSQL exposto, módulos Metasploit, leitura de arquivos e sudo. |
| [Python Playground](python-playground.md) | Login validado em JavaScript, execução Python em contêiner e montagem de logs com SUID. |
| [Rabbit Hole](rabbit-hole.md) | SQL injection de segunda ordem, `information_schema.processlist`, captura de consulta de login e SSH. |
| [Racetrack Bank](racetrack-bank.md) | Condição de corrida em transferências, calculadora Node.js e cron de limpeza. |
| [RazorBlack](razorblack.md) | NFS, Kerberos, WinRM, SeBackupPrivilege e extração de hives. |
| [Red Team Capstone Challenge](red-team-capstone-challenge.md) | VPNs, Active Directory, Kerberoasting, DCSync, trust entre domínios, pivôs SOCKS e fluxo SWIFT. |
| [Reset](reset.md) | SMB/RID, AS-REP roasting, redefinições de senha em cadeia e delegação Kerberos para CIFS. |
| [Retro](retro.md) | IIS, WordPress, RDP, credencial em comentário e elevação no Windows. |
| [Return of the Wizard: CVE-2019-10149](https://tryhackme.com/room/returnofthewizardcve201910149) | Exim, execução remota, versões vulneráveis e exploração da CVE. |
| [Robots](robots.md) | XSS armazenado, sessão administrativa, inclusão `data://`, MD5 duplo e regras sudo para curl e Apache. |
| [Rocket](rocket.md) | Rocket.Chat, mongo-express, Bolt CMS, AppArmor e Ruby com `cap_setuid`. |
| [RootMe](rootme.md) | Enumeração HTTP, bypass de extensão no upload e Python SUID. |
| [Rubber Stamp](rubber-stamp.md) | IIS, exposição de machineKey, ViewState, AD CS e ESC1. |
| [Sea Surfer](sea-surfer.md) | Geração de PDF, leitura local via redirecionamento, WordPress, tar e agente SSH. |
| [Second](second.md) | SQL injection de segunda ordem, SSTI em Jinja2, `/etc/hosts` e captura de login HTTP. |
| [Shoplift: CVE-2015-1397](https://tryhackme.com/room/shopliftcve20151397) | Magento Shoplift, injeção SQL e análise da CVE. |
| [Sigma Potato](https://tryhackme.com/room/sigmapotato) | Escalada de privilégios no Windows por token de serviço e técnica Potato. |
| [Simple CTF](simple-ctf.md) | CMS Made Simple, SQL injection, quebra de hash, SSH e sudo/Vim. |
| [Smurf: CVE-1999-0513](https://tryhackme.com/room/smurfcve19990513) | Amplificação ICMP, broadcast direcionado e mitigação de ataque Smurf. |
| [Spring](spring.md) | Git exposto, Spring Actuator, H2, reutilização de senha e logs gravados como root. |
| [Sweettooth Inc.](sweettooth-inc.md) | InfluxDB, JWT com segredo vazio, Docker API e acesso ao disco do host. |
| [Tempus Fugit Durius](tempus-fugit-durius.md) | Injeção no nome do upload, FTP interno, Batflat, `ispell` SGID e log de autenticação. |
| [Temple](temple.md) | SSTI em Jinja2, execução no Flask e pipeline Logstash gravável. |
| [Tokyo Ghoul](tokyo-ghoul.md) | FTP anônimo, steghide, Morse, LFI, John e escape de Python. |
| [tomghost](tomghost.md) | Ghostcat no AJP, GPG, SSH e sudo/zip. |
| [Tony the Tiger](tony-the-tiger.md) | JBoss, desserialização Java, CVE-2015-7501, `sudo find` e hash. |
| [TryPwnMe Two](trypwnme-two.md) | Shellcode automodificável, format string, use-after-free e ROP em serviços de exploração binária. |
| [UltraTech](ultratech.md) | API Node.js, injeção de comandos, SQLite, hash, SSH e Docker. |
| [Unstable Twin](unstable-twin.md) | API, injeção SQL em SQLite, notas, esteganografia e Base62. |
| [Uranium CTF](uranium-ctf.md) | Phishing por SMTP, análise de PCAP, chat, sudo, `dd` SUID e monitoramento web. |
| [Watcher](watcher.md) | LFI, FTP, cron, importação Python e chave SSH em backup. |
| [WordPress: CVE-2021-29447](wordpress-cve-2021-29447.md) | XXE em WAV, `wp-config.php`, MySQL, phpass e plugin. |
| [You're in a cave](youre-in-a-cave.md) | XXE, desserialização Java, SSH, GPG, escalada de privilégios e escape de contêiner. |

[Voltar aos guias](../../README.md)
