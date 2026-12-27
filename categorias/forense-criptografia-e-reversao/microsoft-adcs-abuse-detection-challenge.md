# Microsoft ADCS Abuse Detection Challenge

Guia da sala [Microsoft ADCS Abuse Detection Challenge](https://tryhackme.com/room/microsoftadcsabusedetectionchallenge). A análise usa a coleção de triagem em `Artifacts` no compartilhamento SMB da IR-Storage. A Kali local conectada à VPN consegue ler essa coleção; não é necessário iniciar a DefenseBox quando as ferramentas locais estão disponíveis.

## 1. Preservar e organizar as evidências

Inicie a Lab Machine e anote seu IP. Acesse o compartilhamento com as credenciais fornecidas na sala. Mantenha a montagem em somente leitura, copie os artefatos que for analisar e separe-os por host: estação de marketing, estação de desenvolvimento, controlador de domínio e CA. Leia `ca-view.csv` como UTF-16. Compare as colunas de número de série, titular, autor efetivo da solicitação e horário de emissão; o nome exato de uma dessas colunas é uma pergunta da sala.

Para processar EVTX na Kali, `python-evtx` permite iterar registros e extrair `SystemTime`, `EventID` e campos `EventData`:

```python
from Evtx.Evtx import Evtx
from xml.etree import ElementTree as ET

with Evtx('Microsoft-Windows-Sysmon%254Operational.evtx') as log:
    for record in log.records():
        root = ET.fromstring(record.xml())
        event_id = root.find('{*}System/{*}EventID').text
        data = {x.attrib.get('Name'): x.text
                for x in root.findall('.//{*}EventData/{*}Data')}
        if event_id == '1':
            print(data.get('Image'), data.get('CommandLine'), data.get('User'))
```

## 2. Reconstruir a cadeia inicial

Na estação de marketing, filtre o Sysmon Event ID 1 para processos iniciados pelo usuário e examine a árvore de `ParentImage`. Um executável com extensão dupla em `Downloads` dispara consultas de conta, baixa ferramentas e executa Kerberoasting. O comando do Rubeus mostra a conta de serviço visada; a linha do PsExec mostra o host de destino da tentativa malsucedida. Correlacione os horários com os eventos de logon do host e do DC.

Ainda no Sysmon, decodifique os comandos PowerShell em Base64 como UTF-16LE. Eles mostram alterações na configuração de um template de certificado. Compare o template antes e depois da mudança, procurando permissões de inscrição, nomes alternativos fornecidos no pedido e mapeamento forte de identidade. O primeiro certificado com identidade privilegiada falha; um evento do KDC no log `System` do DC indica a rejeição. A emissão posterior incorpora o vínculo correto e permite autenticação baseada em certificado, cujo método deve ser identificado nos eventos.

## 3. Relacionar certificados e persistência

Cruze o certificado usado no primeiro logon privilegiado (`Security`, Event ID 4768) com o número de série na base da CA. Separe o nome do titular do campo que registra quem realmente fez a solicitação. Nos logs da CA, procure alterações de registro que afetem extensões de todos os certificados e eventos de início e conclusão do backup do Certificate Services. A mudança pode não produzir um evento de auditoria da própria CA; por isso, também consulte os hives de registro coletados.

Após o backup, examine outro 4768 do administrador vindo de IP incomum. Compare seu serial com **todos** os seriais em `ca-view.csv`. Um serial ausente da base da CA, apesar de aceito pelo KDC, aponta para certificado forjado com a chave da autoridade. O reset de senha não revoga esse certificado; é preciso investigar a cadeia de confiança e a chave da CA.

Se o parser EVTX omitir um registro, preserve o arquivo e procure strings UTF-16 no log bruto para confirmar a associação entre conta, IP, CA e serial. Uma string isolada não basta: use o contexto adjacente e o comprimento esperado para distinguir serial de thumbprint. Não publique seriais ou nomes de contas como respostas prontas.

## 4. Conferência

Monte a linha do tempo em UTC, validando cada resposta contra pelo menos dois artefatos quando possível. Verifique 100% de progresso e desligue a Lab Machine. Desmonte o compartilhamento e apague as cópias temporárias ao terminar.

## Tarefa 2 - Investigar o abuso de AD CS

### Tarefa 2, pergunta 1 - What is the full filename of the executable the user opened that gave the attacker their initial foothold?

Na estação de marketing, filtre Sysmon Event ID 1 para processos da conta interativa. Procure o executável em Downloads com extensão dupla e confirme no campo `Image` o nome completo, não só o nome do arquivo baixado.

Resposta: `Inv...`

### Tarefa 2, pergunta 2 - Which user account executed the payload?

No mesmo Event ID 1, leia `User` do processo de extensão dupla. Cruze com o logon contemporâneo da estação para distinguir a conta executora de contas impersonadas posteriormente.

Resposta: `der...`

### Tarefa 2, pergunta 3 - Which service account did the attacker target in order to crack its password offline?

Siga os processos filhos do payload até o Rubeus. Na linha de comando de Kerberoasting, extraia o identificador da conta de serviço visada; confirme o SPN no evento de solicitação de ticket do DC.

Resposta: `svc...`

### Tarefa 2, pergunta 4 - The attacker tried to reuse the cracked account to move to another host, but the attempt did not succeed. Which host were they trying to reach?

Na árvore do payload, localize a execução do PsExec com a conta de serviço. Leia o host de destino na linha de comando e confira no log de autenticação do host que a tentativa falhou.

Resposta: `THM...`

### Tarefa 2, pergunta 5 - Which certificate template did the attacker modify to make it abusable?

Decodifique o PowerShell `-EncodedCommand` como UTF-16LE. Compare os comandos que alteram o template de certificado com o estado anterior, procurando permissões de inscrição, nomes alternativos fornecidos no pedido e mapeamento de identidade. O nome do template no comando é a resposta.

Resposta: `MKT...`

### Tarefa 2, pergunta 6 - The attacker's first attempt to authenticate with a certificate as a privileged user was rejected. Which Event ID on the domain controller records that rejection?

No `System.evtx` do DC, filtre a janela do primeiro uso de certificado e o provedor KDC. O evento que relata rejeição do mapeamento de certificado fornece o ID pedido; não use o ID de emissão da CA.

Resposta: `...`

### Tarefa 2, pergunta 7 - Which privileged account did the attacker ultimately impersonate?

Após a correção do vínculo do certificado, consulte `Security.evtx` do DC para Event ID 4768 e identifique o logon por certificado aceito. O campo de conta desse evento revela a identidade privilegiada impersonada.

Resposta: `adm...`

### Tarefa 2, pergunta 8 - What is the serial number of the certificate the attacker used to first authenticate as the Domain Admin?

No primeiro Event ID 4768 aceito para a conta privilegiada, leia o serial do certificado. Cruze horário e serial com `ca-view.csv`, lido como UTF-16, e copie a cadeia hexadecimal completa.

Resposta: `410...`

### Tarefa 2, pergunta 9 - One certificate was issued in the Domain Admin’s name but was actually requested by someone else. Which CA-database field identifies the real requester?

Compare na linha de `ca-view.csv` o titular do certificado com a coluna que registra quem efetivamente fez a solicitação. Responda com o **nome da coluna**, não com o nome da pessoa.

Resposta: `Cal...`

### Tarefa 2, pergunta 10 - Before leaving, the attacker made a single CA registry change that weakened every certificate issued afterward and produced no CA audit event. Which registry value did they set?

Nos eventos Sysmon da CA, filtre `certutil -setreg`. Leia o nome do valor de registro alterado pelo comando e confirme-o no hive coletado; a mudança afeta extensões dos certificados futuros.

Resposta: `Dis...`

### Tarefa 2, pergunta 11 - Which Event ID marks the start of the Certificate Services backup on the CA?

Em `Security.evtx` da CA, filtre a sequência do backup de Certificate Services. Leia o Event ID do registro **inicial**, antes do evento de conclusão. Se o parser omitir chunks, itere também os inativos e confira o horário.

Resposta: `487...`

### Tarefa 2, pergunta 12 - Minutes after the backup, the Domain Admin authenticated again from an unfamiliar host. What is the serial number of the certificate that was used?

Localize o Event ID 4768 posterior ao backup no DC e identifique o IP de origem incomum. Copie seu serial e compare com **todos** os seriais de `ca-view.csv`; a ausência da base da CA ajuda a confirmar o certificado forjado.

Resposta: `577...`

### Tarefa 2, pergunta 13 - The responders reset the compromised Domain Admin's password, yet the attacker keeps authenticating as that account. Which authentication method makes this possible?

Nos Event ID 4768 do DC, observe que a conta continua obtendo tickets por certificado após a troca da senha. Identifique o método de autenticação que usa a chave do certificado e a confiança da CA, sem depender da senha da conta.

Resposta: `PKI...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; o trecho de processamento EVTX está no próprio texto.