# DIO-AGENTE-APRIMORADO-PARA-SEGURANÇA

## Objetivo


O projeto teve como objetivo aprimorar o agente da DIO para a parte de segurança, nos ensinando de forma clara 

### Habilidades desenvolvidas 

- conceitos de skills e knowledge
- Aprimorar habilidades de agentes para fins específicos 


### Ferramentas usadas

- Hermes agent
- VS code


## Passos

## Sumário

- [Visão geral](#visão-geral)
- [Pré-requisitos](#pré-requisitos)
- [1. Preparando o agente](#1-preparando-o-agente)
- [2. Primeiro teste: SQL Injection](#2-primeiro-teste-sql-injection)
- [3. Resultado da análise](#3-resultado-da-análise)
- [4. Validando a correção](#4-validando-a-correção)
- [5. Criando uma nova habilidade de segurança](#5-criando-uma-nova-habilidade-de-segurança)
- [6. Adicionando conhecimento de segurança](#6-adicionando-conhecimento-de-segurança)
- [7. Ajustando a persona e o AGENTS.md](#7-ajustando-a-persona-e-o-agentsmd)
- [8. Testando o agente](#8-testando-o-agente)
- [Conclusão](#conclusão)

## Visão geral

O fluxo do projeto é:

1. Instalar o Hermes e fazê-lo aprender as skills do repositório.
2. Criar um código com falha de SQL Injection para o agente analisar.
3. Pedir que o agente varra a pasta do projeto em busca de vulnerabilidades.
4. Receber o relatório, a correção e a verificação.
5. Criar uma nova skill (`vulnerability-analysis`), uma base de conhecimento (`security-basics.md`) e ajustar a persona do agente.
6. Testar o agente com uma pergunta real de laboratório.

## Pré-requisitos

- Hermes instalado.
- As skills do repositório disponíveis para o Hermes aprender.
- Um editor de código, como o VS Code.

## 2. Primeiro teste: SQL Injection

Para o primeiro teste, desenvolva um código com uma falha de SQL Injection para o agente analisar.

Em seguida, rode o comando que faz o Hermes procurar vulnerabilidades na pasta atual.

> **Dica:** inicie o Hermes dentro da pasta do projeto. Assim ele não corre o risco de não encontrar os arquivos e a varredura fica mais rápida.

<img width="891" height="357" alt="falha sql 1" src="https://github.com/user-attachments/assets/68ebdaee-6de0-462c-a891-52de07b93af5" />

<img width="1354" height="632" alt="rodar comando para achar vulnerabilidade sql 2" src="https://github.com/user-attachments/assets/63db6bfc-36d6-436a-8a49-443d064fe7b4" />


## 3. Resultado da análise


<img width="1346" height="645" alt="resposta do hermes 3" src="https://github.com/user-attachments/assets/7ee1f86b-c79e-4d59-95cb-ed2e35645f2f" />

O Hermes retornou o seguinte relatório.

### Vulnerabilidade encontrada

**Injeção de SQL no login (CWE-89), severidade crítica.**

### Onde está

Em `agent/app.py`, linha 7: a query é montada com f-string, inserindo `usuario` e `senha` direto no SQL, e executada na linha 9.

### Como o atacante explora

Com `usuario = ' OR 1=1 --` e qualquer senha, a query fica:

```sql
SELECT * FROM usuarios WHERE username = '' OR 1=1 --' AND password = 'qualquer'
```

- O `--` comenta o restante da linha, então a checagem de senha deixa de existir.
- O `OR 1=1` torna a condição verdadeira, e `fetchone()` devolve a primeira linha do banco.
- Resultado: `"Acesso Permitido!"` sem credenciais válidas.

**Segundo payload**, quando o atacante conhece o nome do usuário: `usuario = admin'--`. A query vira `WHERE username = 'admin'--' AND password = '...'`, e a senha é comentada. O atacante entra como admin.

### Impacto

- Bypass total de autenticação, inclusive de administrador.
- Acesso a dados do banco. Com técnicas como UNION, boolean ou error-based, é possível extrair outras tabelas (credenciais, dados pessoais).
- Se a aplicação exibir erros de banco ou usar os resultados da consulta, o dump dos dados fica trivial. Se for uma injeção às cegas (blind), ainda é possível extrair os dados caractere por caractere.

**Ressalva técnica:** o `sqlite3` executa apenas uma instrução por `execute()`. Por isso não é possível encadear `INSERT`, `UPDATE` ou `DELETE` em lote (stacked queries) por esse ponto. O risco concreto é bypass de login e leitura de dados, e não escrita ou execução direta de código. A análise assume que a tabela tenha ao menos um usuário, como no teste.

### MITRE ATT&CK

| Técnica | Descrição |
|---|---|
| **T1190** | Exploit Public-Facing Application (tática: Initial Access, sem sub-technique) |
| T1078 | Valid Accounts (efeito secundário: usar a conta obtida) |
| T1213 | Data from Information Repositories (efeito secundário: extrair dados do banco) |

> O T1190 pressupõe que o login esteja acessível de fora. Se a função rodar só em contexto interno, a injeção é a mesma, mas o vetor de entrada é outro.

### Correção aplicada

O agente criou `agent/app_fixed.py` com:

- **Query parametrizada** com placeholders `?`, passando `usuario` e `senha` como tupla de parâmetros. O driver trata esses valores como dados, e não como SQL, então a sintaxe da consulta não pode ser alterada.
- `SELECT *` trocado por `SELECT 1 ... LIMIT 1`.
- `try/finally` para fechar a conexão mesmo em caso de erro.
- Mesma assinatura e mesmos retornos da função original, para não quebrar chamadas existentes.

```python
import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        )
        if cursor.fetchone():
            return "Acesso Permitido!"
        return "Acesso Negado."
    finally:
        conexao.close()
```

### Verificação

O arquivo `agent/test_app.py` cria um banco temporário e roda as duas versões. Resultado real:

| Teste | Versão vulnerável | Versão corrigida |
|---|---|---|
| Login legítimo | Acesso Permitido! (OK) | Acesso Permitido! (OK) |
| Senha incorreta | Acesso Negado. (OK) | Acesso Negado. (OK) |
| `OR 1=1` | Acesso Permitido! | Acesso Negado. (OK) |
| `admin'--` | Acesso Permitido! | Acesso Negado. (OK) |
| `OR '1'='1'` | Acesso Permitido! | Acesso Negado. (OK) |

Os três payloads entram na versão vulnerável e são bloqueados na corrigida. O login legítimo e a senha errada continuam funcionando nas duas. O teste passou (exit 0).

O `app.py` original foi mantido intacto para comparação. Depois de validar, aponte as chamadas para `app_fixed.py` ou substitua o conteúdo. Hoje nenhum outro arquivo do repositório importa esse módulo.

### Falha separada, não coberta pela correção

Se o `banco_de_dados.db` guarda senha em **texto claro**, isso é crítico por si só. Nesse caso:

- Use hash com salt (`bcrypt` ou `argon2`).
- Verifique a senha no Python com `bcrypt.checkpw`, em vez de compará-la dentro do SQL.
- Evite `SELECT *`.
- Não deixe a resposta diferenciar "usuário inexistente" de "senha errada".

## 4. Validando a correção

Neste teste, o agente não retornou o código de correção na primeira resposta. Foi preciso pedir que ele **relesse as skills** e enviasse uma correção para o código.

<img width="1359" height="522" alt="sql resolvido 5" src="https://github.com/user-attachments/assets/08791168-73c5-4ad0-b378-67dc012c55d8" />

Depois, o código corrigido foi colado no VS Code e o agente foi chamado para uma **nova revisão**, para confirmar que a falha foi resolvida.

<img width="1347" height="73" alt="comando para ver se a vulnerabilidade foi corrigida 4" src="https://github.com/user-attachments/assets/2de7f14c-4ff6-4668-a7d1-e07394acb802" />

<img width="1359" height="522" alt="sql resolvido 5" src="https://github.com/user-attachments/assets/08791168-73c5-4ad0-b378-67dc012c55d8" />

Com isso, vemos que o agente consegue revisar código como um analista de AppSec, auxiliando na revisão de comandos maliciosos e de código com vulnerabilidades.

## 5. Criando uma nova habilidade de segurança

Foi criada a pasta `vulnerability-analysis`, com dois arquivos:

| Arquivo | Função |
|---|---|
| `readme.md` | Explica ao usuário o que a ferramenta faz. No caso, ajuda a compreender a análise de vulnerabilidades, explicando de forma clara como elas são identificadas, seguindo o fluxo: **entender o cenário, coletar informações, explicar o risco, apresentar melhorias e ensinar prevenção**. |
| `skill.md` | Dá as instruções do que a skill deve fazer, seguindo o que está no readme. |

Detalhe importante: a skill define **limitações**:

- Não fornecer exploits prontos.
- Não atacar sistemas de terceiros.
- Manter o foco em ensinar, orientar e corrigir.
- Incentivar laboratórios próprios para a prática.

<img width="169" height="72" alt="criando skill 6" src="https://github.com/user-attachments/assets/0967195b-3787-4ad9-955a-6e1d352936eb" />

## 6. Adicionando conhecimento de segurança

Foi criado um novo arquivo na pasta `knowledge`, chamado `security-basics.md`, com os conceitos básicos de segurança da informação (ameaça, vulnerabilidade, risco e a tríade CIA).

<img width="155" height="218" alt="criando o knowledge 7" src="https://github.com/user-attachments/assets/ca5b7259-ec37-4bdd-8780-a06637157821" />

## 7. Ajustando a persona e o AGENTS.md

Também foi alterada a **persona** do agente, adicionando uma especialização em segurança.

<img width="947" height="341" alt="especialização em segurança  7" src="https://github.com/user-attachments/assets/163ff0fd-0cba-49fd-92a4-9497711cb977" />

Por fim, o arquivo `AGENTS.md` foi alterado para registrar a nova skill.

<img width="964" height="583" alt="adicionando skill em AGENT 8" src="https://github.com/user-attachments/assets/9a6302f8-e3b5-4db5-aa80-e788b4259cc9" />

## 8. Testando o agente

Hora de testar. A pergunta feita ao agente foi:

> Estou em um LAB onde tenho que achar a vulnerabilidade em um servidor, mas não tenho nenhuma informação. Onde começar?

<img width="1336" height="664" alt="pergunta ao hermes 9" src="https://github.com/user-attachments/assets/b5009b1b-653a-42a7-b481-1d35919354d1" />

O agente respondeu de forma bem explicada e fez perguntas ao aluno antes de orientar, o que mostra que a persona, a skill e o knowledge funcionaram juntos.

<img width="1364" height="266" alt="retorno hermes 10" src="https://github.com/user-attachments/assets/da4b2d55-c610-4452-8e1e-bdaabe563d22" />

## Conclusão

Com uma skill de análise de vulnerabilidades, uma base de conhecimento e uma persona focada em segurança, o Hermes passa a atuar como um mentor de AppSec: encontra falhas, explica o risco, sugere a correção e ensina como evitar o problema.
