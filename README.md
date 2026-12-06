# SciScreen.

*Scientific literature screening, simplified.*

Ferramenta de apoio à triagem inicial de artigos científicos por meio da análise semântica de resumos com modelos de linguagem.

Python 3.13 · GroqCloud API · **Nível avançado concluído**

---

## 01 | Visão geral

A presença de palavras-chave em um resumo não garante que um estudo seja relevante para uma pergunta de pesquisa. O **SciScreen** foi concebido para pesquisadores e estudantes que realizam revisões de literatura científica, comparando o conteúdo de um resumo com o objetivo e os critérios de elegibilidade definidos pelo usuário.

A LLM permite interpretar relações semânticas entre o resumo e os critérios, além da simples correspondência de palavras-chave. A ferramenta propõe uma classificação preliminar acompanhada de justificativa, evidências textuais e recomendação para a próxima etapa de avaliação.

> O SciScreen não substitui a avaliação crítica do pesquisador nem determina a inclusão definitiva de um estudo.

## 02 | Funcionamento

| Entrada | Descrição |
| --- | --- |
| Objetivo | Pergunta ou finalidade da revisão |
| Critérios | Condições de inclusão e exclusão |
| Resumo | Texto do abstract a ser avaliado |

```text
Objetivo + Critérios + Resumo
             |
             v
      Validação das entradas
             |
             v
      Construção do prompt
             |
             v
   Configuração e consulta à LLM
             |
             v
      Validação da resposta
             |
             v
  Classificação + Justificativa
       + Evidências + Próximo passo
```

Cada execução processa um resumo no terminal. Entradas vazias são rejeitadas; falhas de configuração, autenticação, comunicação e resposta recebem mensagens controladas. Os logs registram etapas da execução no terminal, sem incluir deliberadamente credenciais, prompts ou respostas.

## 03 | Classificação

| Resultado | Interpretação |
| --- | --- |
| Potencialmente relevante | Há elementos compatíveis com os critérios definidos |
| Potencialmente irrelevante | Há elementos que indicam incompatibilidade com os critérios |
| Informações insuficientes | O resumo não permite uma avaliação preliminar fundamentada |

As categorias são **recomendações de triagem**, não decisões definitivas de elegibilidade. O prompt orienta a preservação da terminologia científica, a apresentação de evidências literais e a distinção entre informações explícitas e inferências.

## 04 | Estrutura

```text
projeto-p0/
├── main.py
├── prompt_sciscreen.py
├── llm_service.py
├── test_prompt.py
├── test_llm_service.py
├── test_configuracao.py
├── test_logs.py
├── teste_groq.py
├── teste_gemini.py
├── listar_modelos.py
├── simulador.py
├── requirements.txt
├── .env.example
├── .gitignore
├── RELATORIO_EXECUCAO.md
└── README.md
```

| Arquivo | Responsabilidade |
| --- | --- |
| `main.py` | Receber e validar entradas, registrar etapas e apresentar resultados |
| `prompt_sciscreen.py` | Construir as instruções para a LLM |
| `llm_service.py` | Carregar configurações, consultar a API, validar respostas e tratar falhas |
| `test_prompt.py` | Testar a construção do prompt |
| `test_llm_service.py` | Testar respostas e falhas simuladas |
| `test_configuracao.py` | Testar parâmetros externos e sua validação |
| `test_logs.py` | Testar registros e proteção de informações em cenários simulados |
| `teste_groq.py`, `teste_gemini.py` | Scripts experimentais de comunicação real, fora da suíte automatizada |
| `listar_modelos.py` | Consultar modelos disponibilizados pela API |
| `simulador.py` | Exibir saída fictícia sem chamada à API |
| `RELATORIO_EXECUCAO.md` | Documentar evolução, testes e decisões técnicas |

### Organização do serviço LLM

| Função | Responsabilidade |
| --- | --- |
| `carregar_configuracao()` | Ler a credencial |
| `carregar_parametros()` | Ler e validar parâmetros da LLM |
| `consultar_llm()` | Enviar a solicitação ao GroqCloud |
| `extrair_resposta()` | Extrair e validar o conteúdo retornado |
| `analisar_resumo()` | Coordenar o fluxo e tratar falhas |

## 05 | Instalação

**Pré-requisitos:** Git, Python 3.13 e acesso à internet para instalação e comunicação real com a API. A validação foi realizada em Windows com Python 3.13.0.

### Clonar o repositório

```bash
git clone https://github.com/lazevsil-png/projeto-p0.git
cd projeto-p0
```

A versão avançada foi integrada à branch `main`. Para reproduzir a versão final da entrega, utilize a tag `p0-avancado` após sua publicação.

### Criar o ambiente virtual

```bash
python -m venv .venv
```

Os comandos abaixo utilizam o Git Bash no Windows, sem necessidade de ativação do ambiente virtual:

```bash
.venv/Scripts/python.exe --version
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe -m pip check
```

Alternativamente, no CMD do Windows, ative o ambiente com `.venv\Scripts\activate` e utilize `python` no lugar de `.venv/Scripts/python.exe`.

| Componente | Versão observada na validação |
| --- | --- |
| Python | 3.13.0 |
| groq | 1.7.0 |
| python-dotenv | 1.2.4 |
| google-genai | 3.6.1 |
| httpx | 0.29.0 |
| pip | 24.2 |

As três primeiras bibliotecas listadas estão fixadas no `requirements.txt`; `httpx` foi instalado como dependência transitiva e também é utilizado nos testes. `google-genai` permanece para os experimentos anteriores com Gemini.

### Verificar a instalação sem credenciais

```bash
.venv/Scripts/python.exe -m unittest discover -p "test_*.py" -v
```

A suíte contém 28 testes automatizados e não exige credenciais nem chamadas reais à API. O padrão explícito evita importar os scripts experimentais `teste_groq.py` e `teste_gemini.py`.

### Configurar a chave de API

Obtenha uma chave no [GroqCloud Console](https://console.groq.com/keys). No Git Bash:

```bash
cp .env.example .env
notepad .env
```

No CMD, o comando equivalente para copiar é `copy .env.example .env`.

Substitua somente o valor de exemplo de `GROQ_API_KEY` pela chave válida, mantendo o nome da variável e o sinal de igualdade. Salve o arquivo como `.env`, na raiz do projeto, em UTF-8.

```dotenv
GROQ_API_KEY=SUA_CHAVE_GROQ_AQUI
LLM_MODEL=openai/gpt-oss-20b
LLM_TIMEOUT=30.0
LLM_TEMPERATURE=0.2
LLM_MAX_TOKENS=1500
```

| Variável | Finalidade e valor padrão |
| --- | --- |
| `LLM_MODEL` | Modelo: `openai/gpt-oss-20b` |
| `LLM_TIMEOUT` | Timeout configurado: 30 s |
| `LLM_TEMPERATURE` | Temperatura: 0,2 |
| `LLM_MAX_TOKENS` | Limite de tokens de conclusão: 1500 |

Os parâmetros podem ser alterados sem modificar o núcleo da aplicação. O modelo deve ser não vazio, o timeout positivo e finito, a temperatura entre 0 e 2 e o limite de tokens um inteiro positivo. Restrições adicionais podem ser impostas pelo provedor. `GEMINI_API_KEY` é opcional e não é necessária para o fluxo principal.

Se a chave não for reconhecida, verifique o nome e o preenchimento da variável sem revelar seu valor:

```bash
.venv/Scripts/python.exe -c "from dotenv import dotenv_values; c = dotenv_values('.env'); print('Variavel encontrada:', 'GROQ_API_KEY' in c); print('Valor preenchido:', bool(c.get('GROQ_API_KEY')))"
```

O resultado esperado é `True` nas duas verificações; isso não confirma a validade da credencial perante a API.

**Segurança:** nunca publique o `.env` ou credenciais reais. O arquivo está incluído no `.gitignore`. O uso da API está sujeito aos limites e condições do provedor. Os dados inseridos para análise real são enviados ao serviço externo; evite conteúdo confidencial ou pessoal.

## 06 | Execução e testes

### Executar a aplicação

```bash
.venv/Scripts/python.exe main.py
```

Informe o objetivo da revisão, os critérios de inclusão e exclusão e o abstract. A resposta é apresentada no terminal. Os registros de execução indicam etapas e falhas, sem criar um arquivo persistente de logs pela configuração da aplicação.

### Testes automatizados

```bash
.venv/Scripts/python.exe -m unittest discover -p "test_*.py" -v
```

| Módulo | Testes | Escopo |
| --- | ---: | --- |
| `test_llm_service.py` | 10 | Credencial ausente, vazia ou inválida, comunicação, indisponibilidade, limite de requisições, timeout e respostas válidas, vazias ou inesperadas |
| `test_prompt.py` | 7 | Inclusão dos dados e presença das instruções científicas no prompt |
| `test_configuracao.py` | 8 | Valores padrão, personalizados, inválidos e bloqueio de consulta com configuração inválida |
| `test_logs.py` | 3 | Registros de sucesso e falhas sem exposição dos dados fictícios testados |
| **Total** | **28** | **Sem chamadas reais à API** |

| Nível | Resultado registrado |
| --- | --- |
| Básico | 5/5 em ambiente virtual independente |
| Intermediário | 11/11 no ambiente de desenvolvimento |
| Avançado | 28/28 em novo ambiente virtual independente |

### Validação em ambiente limpo — 30/11/2026

A branch `desenvolvimento-avancado`, no commit `8ac40fc`, foi clonada em um novo diretório no mesmo computador Windows. Um novo ambiente virtual foi criado e as dependências foram instaladas a partir do `requirements.txt`.

| Verificação | Resultado observado |
| --- | --- |
| Instalação das dependências | Concluída |
| Descoberta genérica dos testes | 30 registros, 2 erros de importação |
| Descoberta com `test_*.py` | 28 testes aprovados em 0,029 s |
| Execução sem credencial | Mensagem controlada de chave ausente |
| Execução com credencial fictícia inválida | Mensagem controlada de autenticação ou permissão |
| Execução com credencial válida | Resposta real recebida e apresentada |

A descoberta genérica importou dois scripts experimentais que exigem credenciais. A restrição do padrão resolveu a ocorrência sem alterar o código. Na configuração inicial da chave, a variável não foi reconhecida; após revisão do `.env`, as verificações de presença e preenchimento retornaram `True`, e a chamada real foi bem-sucedida. A causa específica da inconsistência de configuração não foi determinada.

No nível básico, três testes inicialmente dependiam de credenciais locais. A correção foi publicada no commit `b350cb2` e verificada em ambiente independente. O histórico detalhado está no [Relatório de Execução](RELATORIO_EXECUCAO.md).

### Verificação de segurança

```bash
git check-ignore -v .env
git ls-files -- .env
git log --all --oneline -- .env
git log --all --oneline -G 'gsk_[A-Za-z0-9]{20,}|AIza[A-Za-z0-9_-]{35}'
```

A regra de exclusão foi confirmada e não foram identificados rastreamento do `.env` ou correspondências aos padrões pesquisados no histórico acessível. A inspeção é direcionada e não constitui auditoria exaustiva.

### Demonstração sem API

```bash
.venv/Scripts/python.exe simulador.py
```

O simulador apresenta uma saída fictícia e não realiza análise real por LLM.

### Exemplo de execução real

Registro de 30/11/2026, em ambiente independente, utilizando um abstract fictício elaborado para demonstração.

**Objetivo da revisão:**

Investigar a aplicacao de sensores eletroquimicos na deteccao de residuos de disparo (GSR).

**Critérios de inclusão e exclusão:**

Incluir estudos experimentais que utilizem tecnicas eletroquimicas para detectar componentes de GSR. Excluir estudos exclusivamente opticos ou microscopicos.

**Abstract:**

This study investigates the application of square-wave voltammetry for detecting lead and antimony in gunshot residue samples using modified carbon electrodes. The proposed method demonstrated promising analytical sensitivity for forensic applications.

**Resposta real registrada:**

> **CLASSIFICACAO:** Potencialmente relevante
>
> **JUSTIFICATIVA:** O abstract descreve o uso de voltametria em onda quadrada, uma técnica eletroquímica, para detectar os elementos lead (Pb) e antimony (Sb) em amostras de resíduos de disparo (GSR). Isso atende ao objetivo da revisão de investigar sensores eletroquímicos para GSR e aos critérios de inclusão de estudos experimentais que empregam técnicas eletroquímicas. Não há menção a métodos ópticos ou microscópicos, portanto não há evidência de exclusão.
>
> **EVIDENCIAS:**
> - “This study investigates the application of square-wave voltammetry for detecting lead and antimony in gunshot residue samples using modified carbon electrodes.”
> - “The proposed method demonstrated promising analytical sensitivity for forensic applications.”
>
> **RECOMENDACAO:** Recomenda‑se a leitura do texto completo para avaliar detalhes metodológicos, desempenho do sensor, e validação prática. A decisão final de inclusão deve ser feita por avaliação humana após análise completa.

No nível intermediário, uma execução com o mesmo abstract traduziu incorretamente `lead` (chumbo) como prata. Na execução avançada acima, os elementos e símbolos foram identificados corretamente. O resultado é favorável, mas não demonstra causalidade nem precisão científica geral. A ausência de menção a um método no resumo não comprova sua ausência no estudo. Respostas da LLM podem variar.

## 07 | Limitações

- A qualidade da triagem depende dos objetivos, critérios e informações presentes no resumo.
- A LLM pode produzir interpretações incorretas, classificações inconsistentes ou justificativas sem suporte textual.
- A validação estrutural da resposta não verifica automaticamente sua correção científica nem a fidelidade de todas as citações.
- Os testes automatizados verificam cenários específicos do código e a construção do prompt, não a precisão científica da LLM.
- A aplicação processa um resumo por execução e não realiza buscas automáticas em bases científicas.
- A análise real depende da internet, de credencial válida, da disponibilidade e dos limites do provedor.
- A proteção de dados nos logs foi testada em cenários específicos; não constitui garantia abrangente de segurança.
- A validação independente foi realizada no mesmo computador Windows; outros sistemas operacionais não foram verificados.
- As dependências transitivas não estão integralmente fixadas.

A decisão final de inclusão ou exclusão permanece sob responsabilidade do pesquisador.

## 08 | Desenvolvimento

Projeto desenvolvido no âmbito do **P0 — Primeiro fluxo com LLM**, da capacitação do **Instituto Hardware BR**.

| Nível | Evidência |
| --- | --- |
| Básico | [p0-basico](https://github.com/lazevsil-png/projeto-p0/tree/p0-basico) |
| Intermediário | [p0-intermediario](https://github.com/lazevsil-png/projeto-p0/tree/p0-intermediario) |
| Avançado | Implementação, testes e validação independente concluídos |

O nível intermediário foi integrado pelo [pull request #1](https://github.com/lazevsil-png/projeto-p0/pull/1), commit de merge `8fa541c`.

O nível avançado foi integrado pelo [pull request #2](https://github.com/lazevsil-png/projeto-p0/pull/2), commit de merge `188339a`. Os 28 testes automatizados foram novamente aprovados na branch principal.

| Commit avançado | Implementação |
| --- | --- |
| `3ccabf6` | Externalização e validação de parâmetros |
| `ec5c3c6` | Logs e testes de proteção de dados |
| `8ac40fc` | Aprimoramento do prompt científico e ampliação dos testes |

- [x] Fluxo principal e integração real com a LLM.
- [x] Validação de entradas e tratamento de falhas.
- [x] Proteção local de credenciais e verificações direcionadas do histórico.
- [x] Publicação das tags básica e intermediária.
- [x] Configuração externa e logs de execução.
- [x] Ampliação para 28 testes automatizados.
- [x] Instalação, testes e execução real em ambiente independente.
- [x] Consolidação final do relatório de execução.
- [x] Vídeo demonstrativo.
- [x] Integração final à main pelo pull request #2.
- [ ] Publicação da tag `p0-avancado`.
- [ ] Entrega e demais atividades da capacitação.

Consulte o [Relatório de Execução](RELATORIO_EXECUCAO.md) para a evolução, decisões técnicas, evidências e limitações.

## 09 | Demonstração

**Vídeo demonstrativo:** [Assistir à apresentação do SciScreen no YouTube](https://www.youtube.com/watch?v=E5CkL4j90FU)

---

**SciScreen.**

*Research support, not automated scientific judgment.*
