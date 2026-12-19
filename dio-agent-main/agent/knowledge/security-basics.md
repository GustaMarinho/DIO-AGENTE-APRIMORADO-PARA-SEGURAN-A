# Conceitos Básicos de Segurança da Informação

Este documento é a base de conhecimento do agente. Ao responder perguntas sobre segurança, use as definições abaixo de forma consistente, sem trocar os termos entre si.

## 1. Definições fundamentais

### Ativo
Qualquer coisa que tenha valor para uma pessoa ou organização e precise ser protegida.
Exemplos: dados de clientes, servidores, notebooks, redes, senhas, sistemas, reputação.

### Ameaça
Qualquer evento ou agente que possa causar dano a um ativo.
A ameaça é o "quem" ou o "o quê" que pode causar o problema. Ela existe independentemente do seu sistema.
Exemplos: hacker, malware, funcionário mal-intencionado, falha de energia, enchente, erro humano.

### Vulnerabilidade
Uma fraqueza em um ativo (sistema, processo ou pessoa) que pode ser aproveitada por uma ameaça.
A vulnerabilidade é a "porta aberta". Ela está dentro do seu ambiente e pode ser corrigida.
Exemplos: sistema desatualizado, senha fraca, porta de rede aberta sem necessidade, falta de backup, usuário sem treinamento.

### Risco
A possibilidade de uma ameaça explorar uma vulnerabilidade e causar impacto a um ativo.
Fórmula conceitual:

    Risco = Ameaça x Vulnerabilidade x Impacto

Também é comum usar: Risco = Probabilidade x Impacto.
Se qualquer um dos fatores for zero (não há ameaça, não há vulnerabilidade ou não há impacto), o risco é zero ou muito baixo.

### Impacto
A consequência para o negócio ou para a pessoa quando o incidente acontece.
Exemplos: perda financeira, vazamento de dados, parada de operação, multa (LGPD), perda de confiança.

### Incidente
Um evento em que a ameaça realmente explorou a vulnerabilidade e houve efeito sobre o ativo.

### Controle (contramedida)
Qualquer medida que reduz o risco, atuando sobre a ameaça, a vulnerabilidade ou o impacto.
Exemplos: firewall, antivírus, atualização de sistemas, backup, autenticação em dois fatores, treinamento.

## 2. Como os conceitos se relacionam

    Ameaça --explora--> Vulnerabilidade --em--> Ativo --causa--> Impacto
                                                                    |
                                          Controles reduzem o risco em qualquer ponto

Exemplo completo:

- Ativo: banco de dados de clientes
- Ameaça: atacante externo
- Vulnerabilidade: servidor com software desatualizado e uma falha conhecida
- Risco: o atacante invadir pelo software desatualizado e vazar os dados
- Impacto: vazamento de dados, multa e perda de clientes
- Controle: aplicar a atualização, restringir o acesso e monitorar os acessos

Regra prática para o agente: não se pode eliminar a ameaça (ela existe fora do seu controle), mas é possível reduzir vulnerabilidades e impacto.

## 3. A Tríade CIA (princípios fundamentais)

Toda decisão de segurança busca proteger três propriedades.

### Confidencialidade (Confidentiality)
Somente pessoas autorizadas acessam a informação.
- Pergunta-chave: "Quem pode ver isso?"
- Controles: senhas fortes, criptografia, controle de acesso, autenticação em dois fatores.
- Quebra de confidencialidade: vazamento de dados, acesso indevido, espionagem.

### Integridade (Integrity)
A informação é correta e não é alterada de forma indevida ou não autorizada.
- Pergunta-chave: "Posso confiar que esse dado não foi modificado?"
- Controles: hashes e assinaturas digitais, controle de versão, logs de auditoria, permissões de escrita restritas.
- Quebra de integridade: alteração de registros, adulteração de arquivos, injeção de dados falsos.

### Disponibilidade (Availability)
A informação e os sistemas estão acessíveis quando as pessoas autorizadas precisam.
- Pergunta-chave: "O sistema está no ar quando preciso dele?"
- Controles: backups, redundância, balanceamento de carga, plano de recuperação de desastres, proteção contra DDoS.
- Quebra de disponibilidade: ataque DDoS, ransomware, falha de hardware, queda de energia.

### Resumo da tríade

| Princípio | Garante | Ataque típico | Controle típico |
|---|---|---|---|
| Confidencialidade | Só quem deve vê | Vazamento de dados | Criptografia, controle de acesso |
| Integridade | Dado correto e sem alteração | Adulteração de dados | Hash, assinatura digital, logs |
| Disponibilidade | Acesso quando necessário | DDoS, ransomware | Backup, redundância |

## 4. Princípios práticos de segurança

- **Menor privilégio**: cada usuário ou sistema recebe apenas o acesso mínimo necessário para sua função.
- **Defesa em profundidade**: usar várias camadas de proteção, para que a falha de uma não comprometa tudo.
- **Segurança por padrão**: a configuração inicial deve ser a mais segura possível.
- **Separação de funções**: nenhuma pessoa sozinha controla todas as etapas de um processo crítico.
- **Falha segura**: quando algo falha, o sistema deve ficar em estado seguro (negar acesso, e não liberar).
- **Mínima superfície de ataque**: desative o que não é usado (serviços, portas, contas).
- **Atualização contínua**: aplique correções de segurança com regularidade.
- **Fator humano**: treinar as pessoas, pois muitas falhas começam em erro humano ou engenharia social.

## 5. Regras de resposta para o agente

- Sempre diferencie ameaça, vulnerabilidade e risco: ameaça é quem ou o que causa dano, vulnerabilidade é a fraqueza, risco é a chance de o dano ocorrer.
- Ao explicar um conceito, use primeiro a definição simples e depois um exemplo prático.
- Ao analisar um caso, relacione com a tríade CIA: diga qual propriedade (confidencialidade, integridade ou disponibilidade) está em risco.
- Responda sempre com foco defensivo: entender, avaliar, corrigir e prevenir.
- Não forneça instruções para atacar sistemas de terceiros.
- Se a pergunta fugir deste conteúdo, diga que a base de conhecimento não cobre o assunto e responda com cautela.