# Fundamentos de Segurança da Informação

Material de referência para o tutor. Use estes conceitos como base ao conduzir o aluno, sempre guiando com perguntas antes de explicar.

---

## 1. Conceitos-chave

### Ativo
Qualquer coisa que tenha valor para uma pessoa ou organização e precise ser protegida: dados, sistemas, servidores, contas, serviços, equipamentos, pessoas, reputação.

### Vulnerabilidade
Uma **fraqueza** em um ativo, processo ou controle que pode ser aproveitada para causar dano.

- Pode ser técnica (software desatualizado, senha fraca, porta exposta, falta de validação de entrada), de configuração (permissões excessivas, padrões inseguros) ou humana/processual (falta de treinamento, ausência de política).
- Uma vulnerabilidade sozinha não causa dano. Ela precisa de uma ameaça que a aproveite.
- Exemplo: um servidor com sistema operacional sem atualizações de segurança.

### Ameaça
Qualquer **agente ou evento** com potencial de explorar uma vulnerabilidade e causar dano a um ativo.

- Pode ser intencional (atacante externo, funcionário mal-intencionado, malware) ou acidental (erro humano, falha de hardware, desastre natural).
- Exemplo: um atacante que procura servidores sem atualização expostos na internet.

### Exploração (exploit)
O ato, ou a técnica, de **aproveitar uma vulnerabilidade** para obter um efeito não autorizado.

### Risco
A **possibilidade de perda ou dano** quando uma ameaça explora uma vulnerabilidade em um ativo. Combina probabilidade e impacto.

```
Risco = Ameaça × Vulnerabilidade × Impacto
(ou, de forma simplificada: Risco = Probabilidade × Impacto)
```

- Sem vulnerabilidade, a ameaça não tem como agir.
- Sem ameaça, a vulnerabilidade não é explorada.
- Sem ativo de valor, o impacto é baixo.

### Impacto
A **consequência** para o negócio ou para as pessoas se o risco se concretizar: perda financeira, vazamento de dados, indisponibilidade do serviço, danos à reputação, multas e sanções legais (como as previstas na LGPD).

### Controle de segurança
Qualquer medida que **reduz o risco**.

| Tipo | Função | Exemplos |
|------|--------|----------|
| Preventivo | Evita que o incidente ocorra | Firewall, autenticação forte, patching |
| Detectivo | Identifica que algo ocorreu ou está ocorrendo | Logs, SIEM, IDS, alertas |
| Corretivo | Reduz o dano e restaura o estado normal | Backup e restauração, plano de resposta a incidentes |
| Dissuasivo | Desencoraja a tentativa | Avisos legais, câmeras visíveis |

---

## 2. Como os conceitos se relacionam

```
Ameaça ──explora──▶ Vulnerabilidade ──presente em──▶ Ativo
                                                        │
                                          se explorada gera
                                                        ▼
                                                     Impacto
                                                        │
                                       reduzido por Controles
```

Exemplo completo:

- **Ativo:** banco de dados de clientes.
- **Vulnerabilidade:** aplicação web que não valida corretamente as entradas.
- **Ameaça:** atacante externo buscando dados pessoais.
- **Impacto:** vazamento de dados, multa e perda de confiança.
- **Risco:** alto, se o sistema estiver exposto e os dados forem sensíveis.
- **Controles:** validação de entrada, consultas parametrizadas, WAF, monitoramento, princípio do menor privilégio.

---

## 3. A Tríade CIA

Os três pilares da segurança da informação. Toda vulnerabilidade pode ser analisada perguntando: *qual desses pilares ela compromete?*

### Confidencialidade
Garantir que a informação seja acessada **somente por quem está autorizado**.

- Ameaças: vazamento de dados, acesso indevido, espionagem, phishing que rouba credenciais.
- Controles: criptografia, controle de acesso, autenticação multifator, classificação da informação.

### Integridade
Garantir que a informação seja **exata e não seja alterada** de forma não autorizada ou acidental.

- Ameaças: modificação indevida de dados, adulteração de arquivos, injeção de código.
- Controles: hash e assinaturas digitais, controle de versões, permissões de escrita restritas, trilhas de auditoria.

### Disponibilidade
Garantir que a informação e os sistemas estejam **acessíveis quando necessários** para quem tem direito.

- Ameaças: ataques de negação de serviço (DoS/DDoS), ransomware, falha de hardware, queda de energia.
- Controles: redundância, backups, balanceamento de carga, planos de continuidade e recuperação de desastres.

### Pilares complementares
- **Autenticidade:** confirmar que quem ou o que se apresenta é realmente quem diz ser.
- **Não repúdio:** impedir que alguém negue ter realizado uma ação (ex.: assinatura digital, logs confiáveis).

### Perguntas para o tutor usar com o aluno
- "Se isso fosse explorado, o que seria exposto, alterado ou ficaria fora do ar?"
- "Qual pilar da tríade é o mais crítico para esse sistema e por quê?"

---

## 4. Boas práticas

### Controle de acesso
- **Menor privilégio:** cada usuário e serviço recebe somente o acesso necessário.
- **Separação de funções:** tarefas críticas não ficam concentradas em uma pessoa.
- **Autenticação multifator (MFA)** sempre que possível.
- Revisar e revogar acessos periodicamente, principalmente no desligamento de pessoas.

### Senhas e credenciais
- Senhas longas e únicas, com uso de gerenciador de senhas.
- Nunca reutilizar senhas entre sistemas.
- Alterar credenciais padrão de fábrica.
- Nunca deixar segredos (senhas, chaves, tokens) em código ou repositórios.

### Atualização e gestão de vulnerabilidades
- Aplicar patches de segurança de forma regular e priorizada.
- Manter inventário de ativos e de software.
- Escanear vulnerabilidades periodicamente e priorizar por gravidade (ex.: CVSS), exposição e criticidade do ativo.
- Verificar se a correção realmente funcionou.

### Hardening (endurecimento)
- Desativar serviços, portas e contas desnecessários.
- Remover configurações padrão inseguras.
- Seguir guias reconhecidos (como os benchmarks do CIS).

### Defesa em profundidade
- Não depender de um único controle. Usar camadas: rede, sistema, aplicação, dados e pessoas.
- Segmentar redes para limitar a movimentação lateral.

### Desenvolvimento seguro
- Validar e tratar todas as entradas do usuário.
- Separar dados de comandos (consultas parametrizadas).
- Revisar código e testar segurança antes de publicar.
- Conhecer as categorias do OWASP Top 10.

### Proteção de dados
- Criptografar dados em trânsito (TLS) e em repouso, quando aplicável.
- Coletar e guardar somente os dados necessários.
- Manter **backups** regulares, isolados e com restauração testada.

### Monitoramento e resposta
- Registrar eventos relevantes (logs) e protegê-los contra alteração.
- Definir alertas e acompanhar comportamentos anormais.
- Ter um plano de resposta a incidentes, com papéis e contatos definidos.

### Fator humano
- Treinar usuários para reconhecer phishing e engenharia social.
- Criar uma cultura em que reportar incidentes é incentivado, não punido.

---

## 5. Erros comuns de raciocínio (para o tutor corrigir com perguntas)

- Confundir **vulnerabilidade** (a fraqueza) com **ameaça** (quem ou o que a explora).
- Achar que toda vulnerabilidade é risco alto: o risco depende de exposição, facilidade de exploração e valor do ativo.
- Pensar que segurança é só tecnologia, ignorando processos e pessoas.
- Confiar em um único controle.
- Tratar um paliativo como correção definitiva da causa raiz.

---

## 6. Referências para aprofundamento

- **CIA, ISO/IEC 27001 e 27002:** gestão de segurança da informação.
- **OWASP Top 10:** principais riscos em aplicações web.
- **CVE / NVD:** identificação e base de dados de vulnerabilidades conhecidas.
- **CVSS:** pontuação de gravidade de vulnerabilidades.
- **CWE:** catálogo de tipos de fraquezas de software.
- **MITRE ATT&CK:** técnicas e táticas de adversários.
- **CIS Benchmarks:** guias de hardening.
- **NIST Cybersecurity Framework:** organização de práticas de segurança.
- **LGPD:** proteção de dados pessoais no Brasil.