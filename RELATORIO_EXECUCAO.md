# SciScreen — Relatório de Execução

## 1. Identificação do projeto

**Projeto:** SciScreen — Triagem Científica Assistida por LLM

**Capacitação:** Instituto Hardware BR — P0: Primeiro fluxo com LLM

**Linguagem:** Python 3.13

**Interface:** Terminal

**Provedor de LLM:** GroqCloud

**Modelo utilizado:** openai/gpt-oss-20b

**Repositório:** https://github.com/lazevsil-png/projeto-p0

## 2. Problema identificado

A seleção de artigos científicos para revisões de literatura exige a leitura de resumos e a comparação de seu conteúdo com objetivos e critérios previamente definidos.

Esse processo pode ser repetitivo e consumir tempo, especialmente quando envolve muitos artigos.

O SciScreen foi desenvolvido como uma ferramenta experimental para auxiliar na triagem preliminar de resumos científicos, sem substituir a avaliação crítica do pesquisador.

## 3. Solução proposta

O SciScreen é uma aplicação Python executada pelo terminal.

O usuário informa:

- O objetivo da revisão de literatura;
- Os critérios de inclusão e exclusão;
- O resumo científico (abstract) a ser analisado.

A aplicação organiza essas informações em um prompt estruturado e o envia a um modelo de linguagem por meio de uma API.

O modelo retorna uma análise textual que auxilia o pesquisador a avaliar a possível relevância do artigo.

A decisão final de inclusão ou exclusão permanece sob responsabilidade humana.

## 4. Evolução do desenvolvimento

### 4.1. Nível Básico — Primeiro fluxo com LLM

O desenvolvimento começou com a criação de uma aplicação Python capaz de receber entradas textuais pelo terminal.

Foram implementadas a leitura dos campos, a validação de entradas obrigatórias e a construção de um prompt para análise científica.

Inicialmente, foram realizados experimentos de integração com a API do Google Gemini. Durante os testes, ocorreram dificuldades de disponibilidade e acesso aos modelos.

Posteriormente, a integração foi realizada com o GroqCloud, utilizando o modelo openai/gpt-oss-20b.

A aplicação conseguiu enviar um prompt real à LLM e apresentar a resposta no terminal, demonstrando o funcionamento do fluxo principal.

As credenciais foram armazenadas em um arquivo `.env`, excluído do controle de versão por meio do `.gitignore`.

O arquivo `.env.example` foi atualizado para indicar as variáveis necessárias à configuração do projeto.

### 4.2. Testes e tratamento de falhas

Foram realizados testes manuais e automatizados para verificar o comportamento da aplicação.

**Testes manuais:**

- Execução do fluxo principal com uma chamada real à LLM;
- Validação de campos vazios.

**Testes automatizados:**

Foi criado o arquivo `test_llm_service.py`, utilizando a biblioteca `unittest` e simulações com `unittest.mock`.

Foram verificados quatro cenários:

1. Ausência da chave de API;
2. Erro de autenticação HTTP 401;
3. Falha de comunicação;
4. Retorno de uma resposta válida da LLM.

Na primeira execução no ambiente de desenvolvimento, os quatro testes foram aprovados.

**Resultado observado:**

```text
Ran 4 tests in 0.004s
OK
```

Os testes foram implementados utilizando simulações do cliente Groq, sem realizar chamadas reais à API.

Entretanto, a verificação posterior em ambiente limpo revelou uma dependência não intencional da configuração local das credenciais, conforme descrito na seção seguinte.

### 4.3. Verificação de reprodutibilidade em ambiente limpo

Para verificar a possibilidade de reprodução do projeto por outros desenvolvedores, foi criada uma cópia independente do repositório público do SciScreen.

O procedimento foi realizado em ambiente Windows, utilizando Python 3.13, sem reutilizar o ambiente virtual do projeto original.

As seguintes etapas foram executadas:

1. Clonagem do repositório público do GitHub;
2. Criação de um novo ambiente virtual Python;
3. Ativação do ambiente virtual;
4. Instalação das dependências declaradas no arquivo `requirements.txt`;
5. Execução dos testes automatizados sem configurar uma chave de API real.

A instalação das dependências foi concluída com sucesso.

**Primeira execução dos testes em ambiente limpo**

Apesar da aprovação anterior dos testes no ambiente de desenvolvimento, a primeira execução na instalação independente apresentou três falhas.

```text
Ran 4 tests in 0.008s
FAILED (failures=3)
```

| Cenário avaliado | Resultado inicial |
|---|---|
| Chave de API ausente | Aprovado |
| Credencial inválida | Reprovado |
| Falha de comunicação | Reprovado |
| Resposta válida simulada | Reprovado |

Os três testes reprovados retornaram a mensagem de ausência da chave de API, em vez dos resultados esperados para cada cenário.

**Diagnóstico**

A análise do código revelou que os testes simulavam o cliente Groq, mas não simulavam a presença da variável de ambiente correspondente à chave de API.

Consequentemente, a aplicação interrompia a execução antes de alcançar os comportamentos simulados.

Esse resultado demonstrou que a aprovação inicial dos testes estava condicionada à configuração do ambiente de desenvolvimento.

**Correção implementada**

Foi adicionada uma simulação da leitura da variável de ambiente nos testes de credencial inválida, falha de comunicação e resposta válida:

```python
@patch("llm_service.os.getenv", return_value="chave_ficticia")
```

A alteração permitiu que os testes alcançassem os cenários simulados sem depender de credenciais reais.

O teste de ausência da chave foi preservado, assim como a estrutura do código principal da aplicação.

**Resultados após a correção**

Os testes foram executados novamente no ambiente original e na instalação independente.

| Ambiente de execução | Testes aprovados | Tempo |
|---|---:|---:|
| Ambiente original após correção | 4/4 | 0,007 s |
| Ambiente limpo após correção | 4/4 | 0,005 s |
| Ambiente limpo com código atualizado diretamente do GitHub | 4/4 | 0,005 s |

A correção foi registrada e publicada no repositório por meio do commit `b350cb2`, identificado pela mensagem:

```text
fix: torna testes independentes da chave de API
```

Após a publicação, a cópia de teste foi restaurada para eliminar a alteração manual e atualizada diretamente pelo GitHub.

A execução dos testes com a versão publicada apresentou o seguinte resultado:

```text
Ran 4 tests in 0.005s
OK
```

**Conclusão da verificação**

Os resultados demonstraram que as dependências declaradas puderam ser instaladas em um ambiente virtual independente e que os quatro testes automatizados do serviço de LLM puderam ser reproduzidos sem credenciais reais.

O procedimento também permitiu identificar e corrigir uma dependência não intencional da configuração local, evidenciando a importância dos testes em ambientes independentes.

A verificação foi limitada ao ambiente Windows utilizado e aos quatro testes do serviço de LLM, não constituindo uma validação integral da aplicação em diferentes sistemas operacionais.

### 4.4. Verificação complementar dos testes automatizados

Após a validação do serviço de LLM, foi executado o teste de construção do prompt científico no ambiente virtual independente.

Em seguida, os cinco testes automatizados foram executados conjuntamente:

```bash
python -m unittest test_prompt test_llm_service -v
```

**Resultado:** cinco testes aprovados, sem falhas.

### 4.5. Verificação de segurança das credenciais

Foram realizadas verificações direcionadas para identificar possíveis exposições acidentais de credenciais no repositório.

| Verificação | Resultado |
| --- | --- |
| Presença do arquivo .env no histórico local | Não identificada |
| Padrões de chaves GroqCloud no histórico | Não identificados |
| Padrões de chaves Gemini no histórico | Não identificados |
| Regra de exclusão no .gitignore | Confirmada |
| Rastreamento atual do arquivo .env pelo Git | Não identificado |

As verificações foram realizadas sem exibir ou compartilhar credenciais reais.

Os resultados não indicaram exposição de credenciais nos cenários investigados. Entretanto, essa inspeção foi direcionada aos padrões pesquisados e ao histórico disponível localmente, não constituindo uma auditoria exaustiva de segurança.

### 4.6. Nível Intermediário — Organização e tratamento de erros

Após a publicação da tag `p0-basico`, foi criada a branch `desenvolvimento-intermediario`. O serviço `llm_service.py` foi refatorado em quatro funções: `carregar_configuracao`, `consultar_llm`, `extrair_resposta` e `analisar_resumo`. Foram preservados o provedor, o modelo e os parâmetros de geração, centralizados em constantes. O timeout configurado é de 30 s por tentativa, sujeito ao comportamento de repetição do SDK.

A configuração passou a rejeitar credenciais compostas apenas por espaços. Foram diferenciados os erros de timeout e conexão, ampliado o tratamento de indisponibilidade (HTTP 500, 502, 503 e 504) e explicitada a validação de respostas vazias ou com estrutura inesperada.

As alterações no serviço e nos testes foram registradas no commit `4cf1e27`. A documentação foi consolidada no commit `a0d0f0e`. A branch de desenvolvimento foi integrada à branch principal por meio do pull request #1, sem conflitos, no commit de integração `8fa541c`.

### 4.7. Ampliação dos testes automatizados

Os cinco testes anteriores foram executados após a refatoração. Em seguida, seis novos cenários foram adicionados ao arquivo `test_llm_service.py`.

| Cenário | Resultado esperado |
|---|---|
| Preparação do prompt | Construção adequada do prompt |
| Credencial ausente | Mensagem de chave não configurada |
| Credencial inválida (401) | Mensagem de autenticação ou permissão |
| Falha de comunicação | Mensagem de falha de conexão |
| Resposta válida | Retorno do texto simulado |
| Credencial contendo apenas espaços | Mensagem de chave não configurada |
| Serviço indisponível (503) | Mensagem de indisponibilidade |
| Limite de requisições (429) | Mensagem de limite atingido |
| Timeout | Mensagem específica de tempo limite |
| Resposta vazia | Mensagem de resposta vazia |
| Resposta inesperada (lista de escolhas vazia) | Mensagem de formato inesperado |

Comando executado no ambiente original:

```bash
python -m unittest test_prompt test_llm_service -v
```

A execução local apresentou `Ran 11 tests` e status final `OK`, confirmando a aprovação dos 11 testes, sem falhas. O tempo de execução não foi registrado. Os testes do serviço utilizam simulações, sem chamadas reais à API. A versão intermediária isolada não foi novamente testada em ambiente independente; seus cenários foram incorporados à suíte avançada, posteriormente reproduzida.

### 4.8. Validação da integração real após a refatoração

Foi executada uma chamada real ao GroqCloud com um resumo fictício sobre a detecção eletroquímica de resíduos de disparo. O objetivo era identificar estudos experimentais com técnicas eletroquímicas, excluindo estudos exclusivamente ópticos ou microscópicos.

**Resumo utilizado:**

> This study investigates the application of square-wave voltammetry for detecting lead and antimony in gunshot residue samples using modified carbon electrodes. The proposed method demonstrated promising analytical sensitivity for forensic applications.

A aplicação retornou a classificação “Potencialmente relevante”, apresentou justificativa, reproduziu trechos do resumo como evidências e recomendou a leitura do texto completo. A comunicação real e a apresentação do resultado foram verificadas.

Entretanto, a justificativa mencionou “prata e antimony”, enquanto o resumo indicava *lead and antimony* (chumbo e antimônio). A classificação foi coerente com os critérios, mas a interpretação química apresentou um erro factual. O resultado foi preservado como evidência de que uma resposta estruturalmente adequada pode conter imprecisões científicas. A execução não constitui validação da precisão científica do modelo.

### 4.9. Nível Avançado — Entrega reproduzível

Na branch `desenvolvimento-avancado`, foram externalizados os parâmetros de geração e adicionadas validações locais, registros de execução e instruções científicas ao prompt.

| Variável | Valor padrão | Validação local |
|---|---|---|
| `LLM_MODEL` | `openai/gpt-oss-20b` | Não vazio |
| `LLM_TIMEOUT` | 30.0 s | Positivo e finito |
| `LLM_TEMPERATURE` | 0.2 | Entre 0 e 2 |
| `LLM_MAX_TOKENS` | 1500 | Inteiro positivo |

A função `carregar_parametros()` permite alterar essas configurações sem editar o núcleo da aplicação. Os limites específicos do modelo continuam sujeitos ao provedor. O timeout não representa necessariamente a duração total da solicitação, devido às possíveis tentativas do SDK.

Os logs registram etapas e falhas com mensagens predefinidas, sem registrar deliberadamente chaves, prompts, respostas ou exceções brutas. Os testes verificam esse comportamento em cenários simulados; não constituem auditoria de bibliotecas externas.

O prompt passou a orientar a preservação de terminologia científica, símbolos e evidências literais, a distinção entre informação explícita e inferência e a avaliação humana final. O resumo é tratado como dado, não como instrução; isso não garante proteção contra manipulação do prompt.

| Commit | Alteração |
|---|---|
| `3ccabf6` | Externalização e validação de parâmetros |
| `ec5c3c6` | Logs e testes de proteção de dados |
| `8ac40fc` | Aprimoramento do prompt e ampliação dos testes |

### 4.10. Validação independente do nível avançado — 30/11/2026

A branch avançada foi publicada e clonada em um novo diretório no mesmo computador Windows. Foi criado um ambiente virtual independente e instalado exclusivamente o conjunto de dependências declarado em `requirements.txt`.

| Componente | Versão observada |
|---|---|
| Python | 3.13.0 |
| pip | 24.2 |
| groq | 1.7.0 |
| python-dotenv | 1.2.4 |
| google-genai | 3.6.1 |
| httpx (dependência transitiva utilizada nos testes) | 0.29.0 |

Comandos utilizados no Git Bash:

```bash
git clone --branch desenvolvimento-avancado https://github.com/lazevsil-png/projeto-p0.git
cd projeto-p0
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe -m unittest discover -p "test_*.py" -v
```

A instalação foi bem-sucedida. A verificação `pip check` foi confirmada verbalmente como compatível, sem transcrição literal da saída.

**Ocorrência 1 — Descoberta automática de testes.** O comando inicial `unittest discover -v` importou também `teste_gemini.py` e `teste_groq.py`, scripts experimentais que exigem credenciais. A execução registrou 30 itens em 0,037 s, com dois erros de importação. Os 28 testes da suíte propriamente dita apresentaram `ok`. A descoberta foi restringida ao padrão `test_*.py`, preservando os scripts experimentais. O reteste registrou 28 testes em 0,029 s, com aprovação confirmada pela desenvolvedora. Não houve alteração do código-fonte para essa correção.

| Arquivo | Testes aprovados |
|---|---:|
| `test_configuracao.py` | 8/8 |
| `test_llm_service.py` | 10/10 |
| `test_logs.py` | 3/3 |
| `test_prompt.py` | 7/7 |
| Total | 28/28 |

**Ocorrência 2 — Configuração da credencial.** Após copiar `.env.example` para `.env` e editar a chave, a aplicação ainda informou ausência de credencial. A localização e o nome do arquivo foram confirmados. Uma inspeção com `dotenv_values`, exibindo apenas indicadores booleanos, retornou `False / False` para existência e preenchimento de `GROQ_API_KEY`. Após revisar e salvar a configuração, retornou `True / True`. A execução real foi bem-sucedida. A causa específica da edição inicial não foi determinada; nenhuma credencial foi exibida na verificação.

### 4.11. Evidências de execução

| Cenário | Entrada ou condição | Resultado esperado | Resultado observado |
|---|---|---|---|
| Entrada vazia | Campos obrigatórios vazios, ambiente original | Rejeição local | Mensagem de campos obrigatórios e encerramento |
| Credencial ausente | Ambiente independente sem chave | Mensagem controlada | Chave da API não configurada, 11:35:09 |
| Credencial inválida | Chave fictícia temporária, chamada real | Falha de autenticação tratada | Problema de autenticação ou permissão, 11:36:16 |
| Falha de comunicação | Exceção simulada | Mensagem de conexão | Teste aprovado |
| Timeout, limite e indisponibilidade | Respostas ou exceções simuladas | Mensagens específicas | Testes aprovados |
| Resposta vazia ou inesperada | Resposta simulada | Rejeição controlada | Testes aprovados |
| Configuração inválida | Parâmetros locais inválidos | Rejeição sem chamada | Testes aprovados |
| Logs | Dados fictícios sensíveis e falhas simuladas | Não exposição nos registros testados | 3 testes aprovados |
| Prompt | Objetivo, critérios e resumo fictícios | Inclusão dos dados e instruções | 7 testes aprovados |
| Entrada válida | Resumo fictício da seção 4.8, chave válida | Análise real estruturada | Classificação, justificativa, evidências e recomendação, 11:44:33 |

Na execução real independente, o objetivo foi investigar sensores eletroquímicos para GSR, incluindo estudos experimentais eletroquímicos e excluindo estudos exclusivamente ópticos ou microscópicos. Foi utilizado o mesmo resumo fictício da seção 4.8.

A classificação foi “Potencialmente relevante”. A justificativa identificou corretamente `lead (Pb)` e `antimony (Sb)`, e as duas frases do resumo foram reproduzidas como evidências. A recomendação indicou leitura integral e decisão humana. Os logs registraram envio às 11:44:32 e resposta às 11:44:33, sem traceback. Esses horários têm resolução de segundos e não constituem benchmark de latência.

O erro de tradução observado no nível intermediário não se repetiu nessa execução nem na execução avançada anterior no ambiente original. Isso constitui evidência pontual favorável, não demonstra causalidade isolada do prompt nem precisão científica geral.

Foram repetidas verificações direcionadas do `.gitignore`, rastreamento do `.env` e histórico acessível do Git. Não foram reportadas correspondências nos padrões pesquisados de credenciais. A inspeção não é exaustiva.

## 5. Decisões técnicas

| Decisão | Alternativa considerada | Justificativa |
|---|---|---|
| Python e terminal | Interface gráfica ou web | Manter escopo pequeno e concentrar o esforço na integração programática |
| GroqCloud como provedor principal | Continuar com Gemini | Dificuldades de disponibilidade nos experimentos iniciais; fluxo real demonstrado com GroqCloud |
| Serviço modular e parâmetros externos | Função única e constantes internas | Facilitar testes, manutenção e alteração de configuração |
| Testes simulados e chamadas reais complementares | Depender apenas de chamadas reais | Reproduzir falhas sem credenciais e verificar separadamente a integração |
| Restringir descoberta a `test_*.py` | Mover scripts experimentais | Evitar importação indevida preservando estrutura e histórico |

A proteção por `.env` e `.gitignore`, os logs com mensagens fixas e a validação em novo ambiente virtual complementaram essas decisões. O Git permitiu registrar a evolução e integrar o nível intermediário por pull request.

## 6. Limitações identificadas

O SciScreen processa um resumo por execução e não realiza buscas bibliográficas. A qualidade da análise depende dos critérios e do conteúdo fornecido. A LLM pode cometer erros factuais, omitir informações ou produzir classificações inconsistentes, como demonstrado pela tradução incorreta no nível intermediário. A validação estrutural da resposta não garante correção semântica. A decisão final permanece humana.

A integração depende de internet, credencial, disponibilidade e limites do provedor. Os testes simulados não comprovam todos os comportamentos possíveis da API. A reprodução foi realizada no mesmo computador, com ambiente virtual independente em Windows; outros sistemas operacionais não foram verificados. As dependências diretas estão fixadas, mas as transitivas não integralmente. As verificações de segurança e de logs são direcionadas, não auditorias completas.

## 7. Utilização de inteligência artificial

O ChatGPT foi utilizado como apoio ao planejamento incremental, elaboração e revisão de código Python, construção do prompt, criação de testes, interpretação de saídas do terminal, orientação de comandos Git e preparação da documentação. Foram aproveitadas sugestões de modularização, simulação de credenciais, tratamento de exceções, configuração externa e logs. As sugestões foram verificadas por execução local, testes automatizados, chamadas reais e clonagem independente. A falha de descoberta dos scripts experimentais e o problema de configuração do `.env` exigiram diagnóstico e reteste. A interpretação química da resposta intermediária foi revisada e o erro preservado como evidência. A responsabilidade pelas decisões e pela revisão final permanece com a desenvolvedora. Não foi mantido registro completo das versões do ChatGPT utilizadas.

## 8. Situação da entrega

- [x] Tag `p0-basico` publicada.
- [x] Pull request #1 integrado à `main` (`8fa541c`).
- [x] Tag `p0-intermediario` publicada.
- [x] Implementação avançada publicada na branch de desenvolvimento.
- [x] Suíte de 28 testes e execução real reproduzidas em ambiente independente.
- [x] Evidências e ocorrências consolidadas na documentação.
- [x] Gravação e publicação do vídeo demonstrativo; inclusão do link na documentação: [SciScreen — Apresentação P0](https://www.youtube.com/watch?v=E5CkL4j90FU).
- [x] Pull request #2 integrado à `main` (`188339a`).
- [x] Reexecução dos 28 testes automatizados na branch principal, com aprovação.
- [ ] Publicação da tag `p0-avancado`.
- [ ] Entrega no Moodle e avaliações por pares.

## 9. Reflexão final

O desenvolvimento do SciScreen demonstrou a viabilidade de um fluxo pequeno de integração com LLM, desde a entrada textual até a apresentação de uma análise preliminar. A evolução de cinco para onze e posteriormente 28 testes mostrou a importância de separar responsabilidades, simular falhas e verificar o código em um ambiente independente. A reprodução revelou problemas que não eram evidentes durante o desenvolvimento, reforçando a necessidade de instruções precisas e de testes independentes das credenciais.

O erro de interpretação química observado no nível intermediário mostrou que uma resposta bem estruturada não é necessariamente correta. O aprimoramento do prompt e os resultados posteriores foram úteis, mas não substituem uma avaliação científica sistemática. O principal aprendizado técnico foi a necessidade de combinar implementação, teste, diagnóstico, correção, versionamento e documentação. O SciScreen permanece uma ferramenta experimental de apoio à decisão humana.
