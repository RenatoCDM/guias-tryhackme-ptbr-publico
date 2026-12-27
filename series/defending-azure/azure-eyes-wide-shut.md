# Azure: Eyes Wide Shut

Este guia acompanha [Azure: Eyes Wide Shut](https://tryhackme.com/room/eyeswideshut), do path Defending Azure. A investigação usa uma VM exposta, sua identidade gerenciada e um segredo do Azure Key Vault. Use a máquina Linux própria para SSH; os endereços e credenciais temporários aparecem na sua instância. O acesso ao portal e à VM pública não depende da VPN do TryHackMe.

## Tarefa 1, pergunta 1 - I have initiated the challenge deployment.

Em **Cloud Details**, selecione **Join Lab** e, em **Actions**, clique em **Deploy Lab**. Aguarde o estado `success` antes de marcar a pergunta. A aba **Credentials** apresenta o usuário e a **Temporary Access Pass** do portal. Não é preciso criar uma conta pessoal.

Resposta: sem entrada; clique em **Check**.

## Preparação para as demais perguntas

Entre no [portal Azure](https://portal.azure.com/) com os dados temporários. Em **All resources**, identifique a VM `LinuxVM` e seu IP público. Se a lista não mostrar todos os recursos, continue o reconhecimento dentro da VM. Abra **Connect** para confirmar o usuário SSH, normalmente `azureuser`. A tarefa 4 fornece uma senha obtida durante o reconhecimento; use-a somente na VM indicada pela sala.

```bash
ssh azureuser@<IP_PUBLICO_DA_LINUXVM>
hostname
id
```

## Tarefa 2, pergunta 1 - What type of managed identity's life cycle is independent from the resource?

No portal, abra a página **Identity** da VM e compare os dois tipos de identidade gerenciada. A identidade de sistema nasce e desaparece com o recurso; a identidade atribuída pelo usuário é um recurso Azure separado e pode continuar existindo após a remoção da VM. Responda com o nome desse segundo tipo, em inglês.

Resposta: `Use...`

## Tarefa 3, pergunta 1 - Where can the attackers obtain a token of managed identity if a resource is compromised?

Dentro da VM, consulte o endereço de metadados `169.254.169.254`. O cabeçalho `Metadata: true` é exigido. A primeira consulta revela os metadados da instância; a segunda confirma que o serviço fornece um token da identidade gerenciada para o Azure Resource Manager, sem imprimir o token:

```bash
curl -s -H 'Metadata: true' \
  'http://169.254.169.254/metadata/instance?api-version=2021-02-01' \
  | python3 -m json.tool

curl -s -H 'Metadata: true' \
  'http://169.254.169.254/metadata/identity/oauth2/token?api-version=2018-02-01&resource=https%3A%2F%2Fmanagement.azure.com%2F' \
  | python3 -c 'import json,sys; j=json.load(sys.stdin); print("Token recebido:", bool(j.get("access_token")))'
```

O nome por extenso do serviço de metadados é a resposta. Não acrescente a sigla entre parênteses.

Resposta: `Ins...`

## Tarefa 4, pergunta 1 - Which misconfiguration did you abuse?

Use o token da VM para listar recursos e atribuições de função no grupo de recursos. O Azure Resource Manager revela um Key Vault da mesma instância, embora ele possa não aparecer no inventário do usuário temporário do portal. Compare a identidade da VM, o escopo e a função em **Access control (IAM)**. A função `Owner` permite gerenciar atribuições, mas uma leitura inicial do segredo retorna `403 Forbidden`: a identidade não possui acesso direto a segredos.

A possibilidade de a própria identidade ampliar sua permissão no Key Vault demonstra a configuração inadequada. Descreva-a em inglês com o plural usado pela pergunta, a partir da evidência da função e da tentativa inicial negada.

Resposta: `Ove...`

## Tarefa 4, pergunta 2 - What is the flag?

Para comprovar o impacto, atribua temporariamente **Key Vault Secrets User** à identidade da VM, restrita ao Key Vault do laboratório; leia o segredo `flag` e remova a atribuição em seguida. O [script da sala](scripts/eyes_wide_shut.py) descobre o grupo de recursos nos metadados, encontra o Key Vault pelo ARM, faz a atribuição, aguarda sua propagação, lê o segredo e usa `finally` para remover a permissão mesmo se ocorrer erro.

Na máquina com o clone do repositório, envie o script à VM e execute-o pela sessão SSH:

```bash
scp series/defending-azure/scripts/eyes_wide_shut.py \
  azureuser@<IP_PUBLICO_DA_LINUXVM>:/tmp/eyes_wide_shut.py
ssh azureuser@<IP_PUBLICO_DA_LINUXVM>
python3 /tmp/eyes_wide_shut.py
```

Confira na saída o valor do segredo e a mensagem `Atribuição removida`. Se a leitura não for liberada imediatamente, o script aguarda e tenta novamente. Envie somente o valor do segredo à sala e termine em **Cloud Details > Leave Lab**.

Resposta: `THM{323...}`

## Arquivos auxiliares

- [eyes_wide_shut.py](scripts/eyes_wide_shut.py) - consulta a identidade e o Key Vault, lê o segredo e remove a atribuição temporária.