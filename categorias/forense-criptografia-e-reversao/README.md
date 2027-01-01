# Forense, criptografia e engenharia reversa

Guias e referências de salas que combinam análise de artefatos, decodificação de dados e estudo do funcionamento de programas. Nas salas walkthrough, as instruções da própria sala bastam para encontrar as respostas.

| Sala | Assuntos principais |
| --- | --- |
| [Accessing a Compromised Network](https://tryhackme.com/room/accessingacompromisednetwork) | Acesso para DFIR via VPN, RustDesk, RDP, WinRM, WMI e análise de web shell e persistência; os procedimentos da sala bastam para as respostas. |
| [Advanced NTFS Analysis](https://tryhackme.com/room/advancedntfsanalysis) | MFT, diário USN, LogFile, ADS, timestomping e reconstrução de exclusões em NTFS. |
| [Advanced Velociraptor](https://tryhackme.com/room/advancedvelociraptor) | Hunt em múltiplos hosts, VQL, análise de $MFT e Prefetch, coleta offline e remapeamento KAPE. |
| [Analysing Data Collection](https://tryhackme.com/room/analysingdatacollection) | Coleta de dados, xcopy, compressão com WinRAR e análise de MFT, Prefetch e Sysmon. |
| [Block](block.md) | PCAP SMB3, dump LSASS, NTLMv2 e decifração AES-GCM. |
| [Break it](break-it.md) | Bases 32/58/64/85/91, ROT13/47, Vigenère e deslocamentos de bits. |
| [Breaking RSA](breaking-rsa.md) | Chave RSA pública, fatoração de Fermat e reconstrução da chave privada. |
| [c4ptur3-th3-fl4g](c4ptur3-th3-fl4g.md) | Base32/64, ROT13/47, Morse, espectrograma, steghide e arquivos embutidos. |
| [Carnage](carnage.md) | Análise de PCAP, HTTP, TLS, DNS, SMTP e identificação de infraestrutura Cobalt Strike. |
| [CCT2019](cct2019.md) | Captura USB e TCP, cryptcat, engenharia reversa .NET, esteganografia, Enigma e cifras clássicas. |
| [CherryBlossom](cherryblossom.md) | SMB, esteganografia em PNG, ZIP e 7z, CherryTree, hashes e sudo. |
| [Chrome](chrome.md) | PCAP SMB, executável .NET, AES-CBC, DPAPI e credenciais armazenadas pelo Chrome. |
| [Conti](conti.md) | Splunk, Sysmon, IIS, web shell Exchange e ransomware. |
| [Crack the hash](crack-the-hash.md) | Identificação de hashes, Rockyou, regras, bcrypt e sal. |
| [Crack The Hash Level 2](crack-the-hash-level-2.md) | Identificação de hashes, wordlists temáticas, regras de mutação, John e Hashcat. |
| [Critical Condition](critical-condition.md) | Splunk, Sigma, Detection as Code, DCSync, SMBexec e ransomware. |
| [CTF collection Vol.1](ctf-collection-vol-1.md) | Base64 e Base58, EXIF, esteganografia, cifras, QR, OSINT, reparo de PNG e análise de PCAP. |
| [Day-O](day-o.md) | Volatility 3, VAD, shellcode, PowerShell codificado e recuperação de conteúdo cifrado com AES. |
| [Dead End?](dead-end.md) | Volatility 3, FTK Imager, BAM, hives SYSTEM/SOFTWARE e Base64. |
| [Detecting Exfiltration Methods](https://tryhackme.com/room/detectingexfilmethods) | Detecção de exfiltração por rclone/MEGA, repositórios, mensageiros e blockchain; Sysmon e logs de autenticação. |
| [Detecting External Remote Services](https://tryhackme.com/room/externalremoteserviceswinir) | Ferramentas RMM, instaladores, eventos Windows e artefatos de acesso remoto; os procedimentos da sala bastam para as respostas. |
| [Detecting LSA Secrets Dumping](https://tryhackme.com/room/detectinglsasecretsdumping) | Segredos LSA, Mimikatz e NetExec; correlação de eventos 4624/5140, Sysmon e artefatos de execução. |
| [Detecting NTDS Database Dumping](https://tryhackme.com/room/detectingntdsdatabasedumping) | Detecção de cópias de NTDS e DCSync por logs VSS/ESENT/Security, histórico de comandos e MFT. |
| [Detecting Persistent Account Manipulation](https://tryhackme.com/room/accountmanipulationwinir) | Contas e grupos locais e de domínio, eventos de segurança, artefatos Windows e persistência por tarefa agendada; os procedimentos da sala bastam para as respostas. |
| [Detecting Persistent AutoStart Run Keys](https://tryhackme.com/room/detectingpersistentautostartrunkeys) | Chaves Run, artefatos de registro Windows, origem de arquivo e alteração da porta RDP; os procedimentos da sala bastam para as respostas. |
| [Detecting Persistent Malicious Services](https://tryhackme.com/room/detectingpersistentmaliciousservices) | Serviços Windows, logs de eventos, hive SYSTEM, conta de execução e binário; os procedimentos da sala bastam para as respostas. |
| [Detecting Persistent Scheduled Tasks](https://tryhackme.com/room/detectingpersistentscheduledtasks) | XML de tarefas, logs de execução, TaskCache e scripts de persistência; os procedimentos da sala bastam para as respostas. |
| [Detecting Persistent WMI Consumers](https://tryhackme.com/room/detectingwmipersistence) | Persistência por consumidores WMI, eventos Windows, histórico PowerShell e recuperação de MOF; os procedimentos da sala bastam para as respostas. |
| [Detecting SAM Hive Dumping](https://tryhackme.com/room/detectingsamhivedumping) | Credenciais locais no SAM; detecção por eventos Security/Sysmon, MFT, USN e AppCompatCache. |
| [DetectMare](detectmare.md) | Splunk, Sigma, Detection as Code e validação de cinco regras de detecção. |
| [Directory](directory.md) | PCAP de Active Directory, AS-REP roast e WinRM selado por NTLM. |
| [Disk Analysis & Autopsy](disk-analysis-autopsy.md) | Imagem E01, Autopsy, artefatos Windows, registro, histórico PowerShell e YARA. |
| [DiskFiltration](diskfiltration.md) | Autopsy, registro Windows, ShellBags, Prefetch, diário USN e histórico PowerShell. |
| [Diskrupt](diskrupt.md) | Reparo de MBR, NTFS e FAT32, MFT, diário USN e recuperação de ZIP por offset. |
| [DLL Injections and Hollowing Analysis](https://tryhackme.com/room/dllinjectionsandhollowinganalysis) | MemProcFS, análise de VAD/PTE, DLL injection, process hollowing, reflective loading e correlação de Registro, usuários e linha do tempo. |
| [Dunkle Materie](dunkle-materie.md) | ProcDOT, Procmon, PCAP, IOCs e atribuição de ransomware. |
| [Event Horizon](event-horizon.md) | PCAP, POP3/SMTP, dump de PowerShell e decifração de tráfego Covenant. |
| [Forensics](forensics.md) | Dump de memória Windows, Volatility, ShellBags, VADs e IOCs. |
| [h4cked](h4cked.md) | PCAP, FTP, shell reverso PHP e escalada Linux. |
| [Identifying Access Token Escalation](https://tryhackme.com/room/identifyingaccesstokenescalation) | Abuso de tokens e SeImpersonatePrivilege em serviços Windows; correlação de Security/Sysmon, Amcache e diário USN. |
| [Identifying DLL Hijacking Escalation](https://tryhackme.com/room/privilegeescalationviadllsoh) | Hijacking de DLL, eventos Sysmon, MFT, USN, timestomping e classificação entre search order, phantom e side-loading. |
| [Identifying Ransomware Operations](https://tryhackme.com/room/identifyransomops) | Ransomware, negociação, análise de binário, logs Windows e investigação de movimentação lateral e GPO. |
| [Identifying UAC Escalation Bypass](https://tryhackme.com/room/detectinguacbypass) | Bypass de UAC por chaves HKCU e tarefas agendadas; correlação de Sysmon, hives e triagem KAPE. |
| [Identifying Windows Service Escalation](https://tryhackme.com/room/privilegeescalationusingwindowsservices) | Escalada por configuração insegura de serviços Windows; correlação de Sysmon e System, hives de registro e MFT. |
| [Investigating Data Discovery](https://tryhackme.com/room/investigatingdatadiscovery) | Descoberta de Active Directory e arquivos, AdFind, Snaffler, Sysmon, Prefetch e MFT; o procedimento da sala é suficiente para encontrar as respostas. |
| [Investigating Executables Evidence](https://tryhackme.com/room/investigatingexecutablesevidence) | Correlação de logs Security e Sysmon, Prefetch, UserAssist, SRUM e WER para investigar executáveis maliciosos; os procedimentos da sala bastam para as respostas. |
| [Investigating Lateral Movement via WMI](https://tryhackme.com/room/investigatinglateralmovementviawmi) | Movimento lateral via WMI e Impacket, correlação de Security e Sysmon entre origem e destino, Prefetch e triagem KAPE. |
| [Investigating LOLBin and Fileless](https://tryhackme.com/room/investigatinglolbinandfileless) | Uso de regsvr32, scripts SCT e PowerShell, persistência no Registro e tarefas agendadas; os procedimentos da sala orientam a análise. |
| [Investigating PowerShell Execution](https://tryhackme.com/room/investigatingpowershell) | Eventos 400/4104, histórico PSReadLine, transcrições, BAM, CLM, AMSI e persistência no registro; os procedimentos da sala orientam a investigação. |
| [Investigating Public-Facing Exploitation](https://tryhackme.com/room/detectingpublicfacingexploitation) | Exploração de IIS e Exchange, logs HTTP, Autodiscover e Cmdlet, Sysmon, web shells e contenção; os procedimentos da sala bastam para as respostas. |
| [Investigating Script-Based Executions](https://tryhackme.com/room/scriptexecutionwinir) | Análise de macros Office, DLLs, logs Sysmon/PowerShell, execução por LOLBin, chaves Run e comandos codificados; os procedimentos da sala bastam para as respostas. |
| [Investigating Valid Credentials Abuse](https://tryhackme.com/room/investigatingvalidcredentialsabuse) | Correlação de NPS/RADIUS, Security 4624, VPN e RDP, SessionID e LogonGUID, ProfileList e NTUSER.DAT; os procedimentos da sala orientam a análise. |
| [Investigating Windows](investigating-windows.md) | Análise de contas, tarefas, eventos de segurança, webshell, firewall e arquivo hosts. |
| [Investigating Windows 2.0](investigating-windows-2.md) | Persistência no registro, tarefas e WMI, Procmon, Loki e criação de regra YARA. |
| [Investigating Windows 3.x](investigating-windows-3.md) | Autoruns, Sysmon, payload PowerShell, Procmon, cadeia de impressão e injeção de processo. |
| [IR Process at Scale](https://tryhackme.com/room/irprocessatscale) | Resposta a incidentes em escala, coleta direcionada e triagem de múltiplos hosts. |
| [Juicy Details](juicy-details.md) | Correlação de logs HTTP, FTP e SSH, brute force e SQL injection. |
| [JVM Reverse Engineering](jvm-reverse-engineering.md) | Bytecode Java, pilha JVM, javap, ASM e ofuscação. |
| [Kansa Live Triage](https://tryhackme.com/room/kansalivetriage) | Coleta em múltiplos hosts com módulos PowerShell do Kansa, análise por WinRM e criação de módulos próprios; os procedimentos da sala orientam as respostas. |
| [KAPE Data Triage](https://tryhackme.com/room/kapedatatriage) | Coleta e triagem KAPE de artefatos Windows; os procedimentos da sala bastam para as respostas. |
| [Key Artifacts for DFIR](https://tryhackme.com/room/keyartifactsfordfir) | Artefatos fundamentais de DFIR em Windows, logs de eventos e correlação de evidências; os procedimentos da sala bastam para as respostas. |
| [Live Detection With LOKI and THOR](https://tryhackme.com/room/livedetectionwithlokiandthor) | Varredura ao vivo com LOKI e THOR, regras YARA, IOCs de rede, web shell e persistência; os procedimentos da sala bastam para as respostas. |
| [Malicious Drivers and Rootkits Analysis](https://tryhackme.com/room/maliciousdriversandrootkitsanalysis) | MemProcFS, Volatility 3, BYOVD, DKOM, callbacks de kernel e hooks SSDT/IRP; o procedimento da sala é suficiente para encontrar as respostas. |
| [Masterminds](masterminds.md) | Análise de PCAPs em Brim, DNS, HTTP, Suricata e inteligência de ameaças. |
| [Mayhem](mayhem.md) | PCAP, agente Havoc Demon, AES-CTR e reconstrução de comandos C2. |
| [MemProcFS Overview](https://tryhackme.com/room/memprocfs-overview) | Montagem de dumps de memória com MemProcFS, VAD, DLL sideloading, conexões de rede, linha do tempo e eventos de domínio; o procedimento da sala é suficiente para encontrar as respostas. |
| [Microsoft ADCS Abuse Detection Challenge](microsoft-adcs-abuse-detection-challenge.md) | EVTX, Sysmon, Kerberoasting, templates AD CS, emissão, PKINIT e certificados forjados. |
| [OhSINT](ohsint.md) | EXIF, correlação de perfis, WiGLE e código-fonte web. |
| [Pass-the-Ticket Attack Detection](https://tryhackme.com/room/passtheticketattackdetection) | Detecção de pass-the-ticket com Sysmon, Security.evtx, MFT, Prefetch e análise de memória com Volatility 3. |
| [Phantom Fob](phantom-fob.md) | Captura de quadros CAN com socketcand, dedução do autenticador do chaveiro e desbloqueio do veículo em laboratório. |
| [Plaso Timeline Analysis](https://tryhackme.com/room/plasotimelineanalysis) | Construção e filtragem de super timeline com log2timeline, pinfo, psort e Timeline Explorer; o procedimento da sala é suficiente para encontrar as respostas. |
| [Process Objects Analysis](https://tryhackme.com/room/processobjectsanalysis) | Objetos e handles de processos no MemProcFS, conteúdo de heap, chaves de Registro, mutexes, semáforos e named pipes; o procedimento da sala é suficiente para encontrar as respostas. |
| [Profiles](profiles.md) | Volatility 3, histórico Bash, page cache, sockets e cron. |
| [PsExec Lateral Movement Analysis](https://tryhackme.com/room/psexeclateralmovement) | Movimento lateral com PsExec, eventos Security/System/Sysmon e diário USN; o procedimento da sala é suficiente para encontrar as respostas. |
| [PWN101](pwn101.md) | Buffer overflow, format string, canário, PIE, GOT, libc e ROP. |
| [Recovery](recovery.md) | Resposta a incidente Linux, cron, persistência, biblioteca alterada e reversão de XOR. |
| [REloaded](reloaded.md) | PE, strings, Ghidra, salto condicional, XOR e análise de memória. |
| [Reversing ELF](reversing-elf.md) | Oito binários, strings, Base64, GDB, LD_PRELOAD e comparações. |
| [REvil Corp](revil-corp.md) | Redline, histórico de downloads, ransomware, timeline e indicadores de comprometimento. |
| [RMM Tools Lateral Movement Analysis](https://tryhackme.com/room/rmmtoolslateralmovementanalysis) | Abuso de PDQ Deploy e MeshCentral, correlação de Security e Sysmon, análise de banco SQLite e logs de auditoria. |
| [Sakura Room](sakura-room.md) | OSINT em SVG, PGP, histórico Git, blockchain, Wi-Fi e geolocalização. |
| [Scheduled Task Lateral Movement Analysis](https://tryhackme.com/room/scheduledtasklateralmovementanalysis) | Movimento lateral por tarefas agendadas, logs Security/Sysmon, TaskCache, Prefetch e triagem KAPE. |
| [Searchlight – IMINT](searchlight-imint.md) | Investigação de imagens e vídeo, busca reversa, mapas e validação de fontes. |
| [SMB Lateral Movement Analysis](https://tryhackme.com/room/smblateralmovementanalysis) | Movimentação lateral por SMB, eventos Security/Sysmon, serviços temporários, reconhecimento de compartilhamentos e triagem KAPE. |
| [Squid Game](squid-game.md) | Análise estática de documentos OLE, macros VBA, PowerShell codificado, Gzip, XOR e shellcode Cobalt Strike. |
| [Strange & Unusual Activity](strange-and-unusual-activity.md) | Correlação de logs Zeek, tráfego de rede e identificação de atividade anômala. |
| [The Clean Exit](the-clean-exit.md) | Unidade removível, transferências, movimentação interna e limpeza de vestígios em artefatos KAPE. |
| [The Finance Trail](the-finance-trail.md) | Correlação de seis fontes no Splunk para reconstruir acesso indevido e movimentação de dados financeiros. |
| [The Hollow Process](the-hollow-process.md) | Coleta Kansa, correlação de processos, rede, tarefas, WMI, registro e recuperação de serviço. |
| [The Impossible Challenge](the-impossible-challenge.md) | ROT13/47, Hex, Base64, texto Unicode de largura zero e ZIP com senha. |
| [The Interview](the-interview.md) | Imagem E01, análise de projeto .NET, histórico do Defender, hash SHA-256 e engenharia reversa de payload. |
| [The O365 Intrusion](the-o365-intrusion.md) | Investigação de Microsoft 365 no Splunk, logins, regras de caixa de entrada, Teams e rastreio de emails. |
| [The Silverline Disclosure](the-silverline-disclosure.md) | Artefatos KAPE, ShellBags, Jump Lists, histórico e cookies do Chrome, USN e recuperação na Lixeira. |
| [The Waiting Room](the-waiting-room.md) | Análise de EML, OneNote, eventos Windows e PCAP para reconstruir a cadeia de infecção. |
| [Tracing Impact Actions](https://tryhackme.com/room/tracingimpactactions) | Rastreamento de ações de impacto, correlação de eventos Windows e linha do tempo forense. |
| [Uncovering Attacker Infrastructure](https://tryhackme.com/room/uncoveringattackerinfrastructure) | Redirectors, hospedagem de C2, análise de IP, cabeçalhos HTTP, PsExec e configuração Cobalt Strike. |
| [Velociraptor Basics](https://tryhackme.com/room/velociraptorbasics) | Coleta e busca de artefatos com Velociraptor em investigação de incidentes. |
| [Volt Typhoon](volt-typhoon.md) | Splunk, ADSelfService Plus, WMIC, PowerShell, persistência, coleta e C2. |
| [Windows Credentials](https://tryhackme.com/room/windowscredentials) | SIDs, LM e NT, SAM, NTDS, credenciais em cache, LSA Secrets e DPAPI; os procedimentos da sala bastam para as respostas. |
| [WinRM and WinRS Lateral Movement Analysis](https://tryhackme.com/room/winrmandwinrslateralmovementanalysis) | Movimento lateral via WinRM/WinRS, comandos PowerShell remotos, eventos de autenticação e cache de clientes; o procedimento da sala orienta a análise dos artefatos. |
| [XDR: Help Desk Hijack](https://tryhackme.com/room/xdrhuntthethreat) | Investigação de sequestro de help desk em XDR, pivôs de alertas e correlação de eventos. |

[Voltar aos guias](../../README.md)
