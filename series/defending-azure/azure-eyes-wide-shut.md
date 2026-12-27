# Azure: Eyes Wide Shut

Este guia resolve a sala [Azure: Eyes Wide Shut](https://tryhackme.com/room/eyeswideshut) do path Defending Azure. O objetivo é descobrir como uma VM exposta permite usar sua identidade gerenciada para acessar um segredo no Azure Key Vault.

Você pode usar uma máquina Linux própria ou a AttackBox para o acesso SSH. A máquina própria é recomendada quando você quer conservar o histórico e os arquivos depois da sessão; a AttackBox também funciona. O acesso ao portal Azure e à VM pública deste exercício não depende da VPN do TryHackMe.

## 1. Iniciar o laboratório e localizar a VM

Na tarefa 1, abra **Cloud Details**, selecione **Join Lab** e, em **Actions**, clique em **Deploy Lab**. Aguarde o estado `success`. Na aba **Credentials**, copie o usuário e a **Temporary Access Pass**. Abra o [portal Azure](https://portal.azure.com/) e entre com esses dados temporários. Não é necessário criar uma conta pessoal.

Em **All resources**, identifique a VM `LinuxVM` e seu endereço IP público. Se a lista não mostrar todos os recursos, o reconhecimento poderá continuar dentro da própria VM, depois de obter o token da identidade gerenciada. Abra a VM e consulte **Connect** para confirmar o usuário SSH, normalmente `azureuser`.

A tarefa 4 fornece uma senha obtida durante o reconhecimento. Use essa senha **somente** no prompt SSH da VM indicada pela sua instância:

```bash
ssh azureuser@<IP_PUBLICO_DA_LINUXVM>
```

Confirme que está na VM do Azure e observe a identidade do usuário:

```bash
hostname
id
```

## 2. Reconhecer a identidade gerenciada

O endereço `169.254.169.254` oferece o serviço de metadados da instância (IMDS) dentro da VM. Peça os metadados da instância e um token para o Azure Resource Manager:

```bash
curl -s -H 'Metadata: true' \
  'http://169.254.169.254/metadata/instance?api-version=2021-02-01' \
  | python3 -m json.tool

curl -s -H 'Metadata: true' \
  'http://169.254.169.254/metadata/identity/oauth2/token?api-version=2018-02-01&resource=https%3A%2F%2Fmanagement.azure.com%2F' \
  | python3 -c 'import json,sys; j=json.load(sys.stdin); print("Token recebido:", bool(j.get("access_token")))'
```

O token é uma credencial da identidade da VM. Não o cole em páginas públicas nem o inclua no guia. No laboratório, a identidade possui privilégios excessivos no grupo de recursos. O Azure Resource Manager lista um Key Vault da mesma instância, embora ele possa não aparecer no inventário exibido para o usuário temporário do portal.

Na pergunta da tarefa 3, informe apenas o nome por extenso do serviço de metadados, sem acrescentar a sigla entre parênteses.

## 3. Acessar o segredo e desfazer a permissão

O Key Vault da sala usa autorização por Azure RBAC. A função `Owner` da identidade da VM permite gerenciar atribuições de funções, mas não permite ler segredos diretamente. Uma consulta inicial à API de segredos retorna `403 Forbidden`. Para demonstrar o impacto, atribua temporariamente **Key Vault Secrets User** à própria identidade, restrito ao Key Vault do laboratório. Leia o segredo e remova imediatamente a atribuição.

O [script criado para esta sala](scripts/eyes_wide_shut.py) faz as consultas com Python 3 e usa `finally` para remover a atribuição mesmo se a leitura falhar. Ele descobre o grupo de recursos pelos metadados da VM e encontra o Key Vault pelo Azure Resource Manager. Na máquina Linux que contém o clone do repositório, envie o script à VM do desafio:

```bash
scp series/defending-azure/scripts/eyes_wide_shut.py \
  azureuser@<IP_PUBLICO_DA_LINUXVM>:/tmp/eyes_wide_shut.py

ssh azureuser@<IP_PUBLICO_DA_LINUXVM>
python3 /tmp/eyes_wide_shut.py
```

Se estiver usando apenas o navegador e o terminal da AttackBox, você também pode copiar o conteúdo do script para `/tmp/eyes_wide_shut.py` na VM via um editor de texto. O script mostra o nome do Key Vault, o estado das tentativas durante a propagação da função e o valor do segredo chamado `flag`. Ao final, deve mostrar `Atribuição removida`. Caso a leitura não seja liberada imediatamente, a rotina aguarda e tenta novamente. Execute esta etapa somente na instância da sala.

O resultado da exploração é uma identidade gerenciada com permissões excessivas. A resposta da primeira pergunta da tarefa 4 descreve essa configuração em inglês e usa o plural para as identidades. A segunda é o valor do segredo `flag`. Depois de conferir as duas respostas na sala, encerre o laboratório em **Cloud Details > Leave Lab**.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | I have initiated the challenge deployment. | Sem resposta (Check) |
| 2 | 1 | What type of managed identity's life cycle is independent from the resource? | `Use...` |
| 3 | 1 | Where can the attackers obtain a token of managed identity if a resource is compromised? | `Ins...` |
| 4 | 1 | Which misconfiguration did you abuse? | `Ove...` |
| 4 | 2 | What is the flag? | `THM{323...}` |

## Arquivos auxiliares

- [eyes_wide_shut.py](scripts/eyes_wide_shut.py) - Automatiza as consultas Azure da investigação.
