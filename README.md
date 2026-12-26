# Guias de resolução do TryHackMe em português do Brasil

![Coruja cibernética sobre uma nuvem de dados](assets/cyber-owl-social-preview.jpg)

Este repositório ajuda pessoas no Brasil a resolver as tarefas das salas do TryHackMe em português do Brasil. Comandos, mensagens, avisos e saídas dos sistemas permanecem em inglês, como aparecem nos laboratórios.

## Guias

[Challenges pendentes](PENDENTES.md)

- [Série Advent of Cyber](series/advent-of-cyber/README.md) - guias dos desafios de dezembro do TryHackMe, de 2019 a 2026, incluindo as Side Quests e a sala extra 25 Days of Cyber Security.
- [Incognito 2.0 CTF 2021](series/incognito-2-ctf/README.md) - exploração web, desserialização Python e elevação de privilégios nas salas do evento.
- [Hackfinity Battle 2025](series/hackfinity-battle-2025/README.md) - desafios de IoT, forense, exploração web e criptografia do evento.
- [Hacker Holidays 2026](series/hacker-holidays-2026/README.md) - desafios do resort Byte Lotus, com OSINT, aplicações web, nuvem, IA e forense.
- [First Shift CTF 2026](series/first-shift-ctf-2026/README.md) - investigação de ameaças e incidentes em seis desafios de SOC.
- [B2C2B 2026 Oct CTF](series/b2c2b-2026-oct-ctf/README.md) - investigação de imagem de disco e recuperação de dados cifrados.
- [2026: An AI Odyssey](series/an-ai-odyssey-2026/README.md) - guias das salas do evento de segurança de IA.
- [Love at First Breach 2026](series/love-at-first-breach-2026/README.md) - guias dos desafios de aplicações web e criptografia do evento.
- [Honeynet Collapse](series/honeynet-collapse/README.md) - investigação forense e resposta aos incidentes da DeceptiTech.
- [Windcorp](series/windcorp/README.md) - guias dos laboratórios da organização fictícia Windcorp.
- [New Year](series/new-year/README.md) - desafios independentes de exploração do módulo New Year.
- [TryHack3M Special](series/tryhack3m-special/README.md) - desafios do módulo comemorativo de três milhões de usuários do TryHackMe.
- [Azure Security Challenges (Defending Azure)](series/azure-security-challenges/README.md) - guias dos desafios práticos de investigação e exploração em Azure.
- [SuitGuy](series/suitguy/README.md) - desafios de exploração web, binários e deslocamento por uma rede interna.
- [Exploração web e sistemas](categorias/exploracao-web-e-sistemas/README.md) - guias de salas independentes sobre exploração de aplicações, sistemas e contêineres.
- [Forense, criptografia e engenharia reversa](categorias/forense-criptografia-e-reversao/README.md) - guias de desafios com arquivos de rede, esteganografia, cifras e análise de programas.
- [Segurança de IA](categorias/seguranca-de-ia/README.md) - guias de desafios sobre modelos de linguagem e vazamento de dados.

## Como usar

Abra a página da série e escolha a sala (room) para acessar o seu guia. Substitua `<IP>` pelo endereço da máquina do seu laboratório. Os guias mostram os procedimentos e máscaras de resposta com dicas entre parênteses. Execute os procedimentos apenas em ambientes autorizados.

## Máquina local conectada à VPN

Você pode usar a **AttackBox do TryHackMe** ou uma máquina Linux própria conectada à VPN como máquina de ataque. Recomendamos a máquina própria quando a atividade envolve muitos comandos, ferramentas instaladas ou arquivos que você quer manter: o histórico e o trabalho ficam disponíveis entre sessões e não dependem do tempo de duração da AttackBox. A AttackBox comum também resolve os exercícios, mas, se expirar, arquivos e configurações salvos nela podem ser perdidos. O plano MAX oferece uma [AttackBox persistente](https://help.tryhackme.com/en/articles/6721845-the-attackbox-explained), que retoma arquivos e ferramentas. No plano gratuito, o tempo diário da AttackBox é limitado. Em qualquer opção, inicie a máquina **alvo** quando a tarefa pedir e execute nela os comandos que a sala precisa observar.

Se escolher a máquina própria:

1. Baixe o perfil `.ovpn` da sua região na [página Access do TryHackMe](https://tryhackme.com/access). Conecte uma VM Linux com OpenVPN ou importe o perfil no cliente OpenVPN do Windows. Salas de rede privada podem fornecer um perfil próprio; use o perfil indicado pela sala.
2. Inicie a **Lab Machine** da tarefa e copie o IP exibido nela. Abra um terminal na máquina Linux, confira a rota e teste as portas pertinentes ao exercício (22, 80 e 443 são apenas exemplos):

```bash
export IP=10.x.x.x  # troque pelo IP da Lab Machine
ip route get "$IP"
nmap -Pn -sT -p22,80,443 "$IP"
```

3. Execute cada comando no ambiente indicado pelo guia. Quando a sala precisar observar comandos na máquina alvo, acesse essa máquina e execute-os nela. Para sites internos, use um navegador na máquina que alcança a VPN. Termine a Lab Machine ao concluir a tarefa.

No nosso ambiente, usamos Kali Linux em WSL2 com a VPN conectada no Windows e confirmamos o acesso aos alvos dos exercícios que exigiam rede interna. Essa rota depende da configuração de rede do Windows e do WSL; se não funcionar, use uma VM Linux com OpenVPN diretamente ou a AttackBox do TryHackMe. O [guia oficial de conexão](https://help.tryhackme.com/en/articles/6611809-getting-started-with-openvpn) e as [orientações sobre máquina própria](https://help.tryhackme.com/en/articles/8991559-q-a-common-questions-after-connecting-to-the-vpn) ajudam na configuração. Usar sua VPN não libera salas que exigem assinatura.

Este repositório não é afiliado ao TryHackMe.

## Comunidade e contribuições

Sugestões e correções são bem-vindas por meio dos [relatos](https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/issues). Leia [Como contribuir](CONTRIBUTING.md) e o [Código de conduta](CODE_OF_CONDUCT.md) antes de participar. Somente o proprietário publica alterações na ramificação `main`; abrir um relato ou uma proposta de alteração não concede acesso de escrita ao repositório.

Para relatar uma falha em um script, consulte a [Política de segurança](SECURITY.md). Barreiras de leitura podem ser relatadas conforme a [Declaração de acessibilidade](ACCESSIBILITY.md).

## Licenças

Os textos originais dos guias e da documentação estão sob [Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0): é permitida a reutilização e adaptação com crédito e indicação de mudanças. Os scripts originais nas pastas `scripts/` estão sob a [licença MIT](LICENSE-SCRIPTS).

Essas licenças não abrangem marcas, logotipos, capturas de tela, arquivos ou outros materiais de terceiros, incluindo conteúdos do TryHackMe. Cada titular conserva os direitos sobre seus próprios materiais.
