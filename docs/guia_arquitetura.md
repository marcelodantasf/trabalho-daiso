# Guia da Arquitetura do Sistema
#### Esse guia serve de base para desenvolvimento de um sistema de previsão de demanda

📊 Tabela de Dados de Entrada

![table](table-input.png)

>✅ Observação importante:
	Esses dados são explicitamente definidos como entradas principais do aplicativo no documento.
	Em versões mais avançadas, a fonte das demandas históricas pode incluir upload de arquivos (Excel/CSV) além da digitação manual.

📌 Modelo Conceitual (DER)
🧩 Entidades principais
	1.	Produto
	2.	Demanda
	3.	Previsão
	4.	Método de Previsão

🔗 Relacionamentos
	•	Um Produto possui várias Demandas
	•	Uma Demanda pertence a um Produto
	•	Um Produto pode ter várias Previsões
	•	Cada Previsão usa um Método de Previsão

🧱 DER em formato textual

[Produto]
- id_produto (PK)
- nome

        1
Produto --------< Demanda
                 N
[Demanda]
- id_demanda (PK)
- valor
- semana
- id_produto (FK)

        1
Produto --------< Previsão >-------- 1 Método
                 N                  1

[Previsão]
- id_previsao (PK)
- semanas_previstas
- resultado
- id_produto (FK)
- id_metodo (FK)

[Método]
- id_metodo (PK)
- nome


📊 Versão em Mermaid (visual)
Se você colar isso no Mermaid Live Editor ou em ferramentas compatíveis:

```mermaid
erDiagram

    PRODUTO {
        int id_produto PK
        string nome
    }

    DEMANDA {
        int id_demanda PK
        int semana
        float valor_demanda
        int id_produto FK
    }

    PREVISAO {
        int id_previsao PK
        int semanas_previstas
        float resultado
        int id_produto FK
        int id_metodo FK
    }

    METODO_PREVISAO {
        int id_metodo PK
        string nome_metodo
        string tipo
    }

    PRODUTO ||--o{ DEMANDA : possui

    PRODUTO ||--o{ PREVISAO : gera

    METODO_PREVISAO ||--o{ PREVISAO : utiliza

```

✅ Interpretação do modelo
	•	Produto: representa o item analisado
	•	Demanda: registra o histórico semanal (dados de entrada)
	•	Previsão: resultado gerado para semanas futuras
	•	Método: técnica escolhida (média móvel, regressão etc.)

🚀 Observação importante
Esse modelo já está preparado para evoluções como:
	•	Importação de dados (CSV/Excel)
	•	Comparação entre métodos
	•	Armazenamento de múltAqui está um Diagrama Entidade-Relacionamento (DER) construído a partir dos dados de entrada do aplicativo descrito no material.

🧩 Modelo Conceitual (DER)
✅ Entidades e Relacionamentos

 
[Produto] ────────< possui >──────── [DemandaHistorica]
    |                                      |
    |                                      |
    |                               (semana, valor)
    |
    └────────< utiliza >──────── [Previsao]
                                      |
                                      |
                               [MetodoPrevisao]


📘 Descrição das Entidades
1. Produto
	•	id_produto (PK)
	•	nome
📌 Representa o item cuja demanda será prevista.

2. DemandaHistorica
	•	id_demanda (PK)
	•	semana
	•	valor_demanda
	•	id_produto (FK)
📌 Armazena os dados históricos de demanda semanal
➡️ Relação:
	•	Um produto possui várias demandas históricas (1:N)

3. Previsao
	•	id_previsao (PK)
	•	semanas_previstas
	•	id_produto (FK)
	•	id_metodo (FK)
📌 Representa a solicitação de previsão feita pelo usuário (quantas semanas prever e para qual produto).

4. MetodoPrevisao
	•	id_metodo (PK)
	•	nome_metodo (ex: média móvel, regressão)
	•	tipo
📌 Contém os métodos disponíveis para cálculo da previsão
➡️ Relação:
	•	Um método pode ser usado em várias previsões (1:N)

🔗 Relacionamentos

🧠 Observação Importante
Esse DER foi derivado diretamente das entradas do sistema:
	•	Produto
	•	Demandas históricas
	•	Método de previsão
	•	Número de semanas futuras

---

Segue uma arquitetura completa do sistema estruturada de forma clara e alinhada ao objetivo do app.

🏗️ Arquitetura do Sistema – Previsor de Demanda
📌 1. Visão Geral
O sistema segue uma arquitetura simples em camadas (3-tier simplificada):

[ Camada de Apresentação ]
            ↓
[ Camada de Aplicação / Lógica ]
            ↓
[ Camada de Dados ]

Essa estrutura é adequada para o uso com Python + Streamlit, conforme o documento.

🧱 2. Componentes da Arquitetura
🎨 2.1 Camada de Apresentação (UI)
✅ Tecnologia: Streamlit ✅ Responsabilidade: interação com o usuário
Funções:
	•	Entrada de dados:
	◦	Nome do produto
	◦	Demandas históricas
	◦	Número de semanas futuras
	◦	Método de previsão
	•	Exibição de:
	◦	Tabelas (histórico + previsão)
	◦	Gráficos
	◦	Indicadores
	◦	Recomendação gerencial
📌 Essa camada implementa diretamente os inputs e outputs definidos no documento

⚙️ 2.2 Camada de Aplicação (Lógica de Negócio)
✅ Tecnologia: Python ✅ Responsabilidade: processamento da previsão
Módulos principais:
📊 a) Módulo de Tratamento de Dados
	•	Recebe dados da interface
	•	Valida entradas (valores negativos, vazios, etc.)
	•	Organiza série histórica

📈 b) Módulo de Previsão
Implementa os métodos descritos:
	•	Método ingênuo
	•	Média móvel simples
	•	Média móvel ponderada
	•	Suavização exponencial
	•	Regressão linear
📌 Esses métodos são explicitamente recomendados no documento

📉 c) Módulo de Avaliação
	•	Cálculo de erro (ex: erro médio absoluto)
	•	Comparação entre métodos
	•	Identificação do melhor método (opcional)

📊 d) Módulo de Visualização
	•	Geração de gráficos (matplotlib/plotly)
	•	Construção de tabelas

🧠 e) Módulo de Interpretação Gerencial
	•	Analisa tendência:
	◦	Crescimento
	◦	Queda
	◦	Estabilidade
	•	Gera recomendações:
	◦	Produzir mais
	◦	Reduzir produção
	◦	Ajustar capacidade
📌 Essa interpretação é exigida como saída do sistema

💾 2.3 Camada de Dados
✅ Responsabilidade: armazenamento e estruturação dos dados
Estrutura:
	•	Dados podem ser:
	◦	Temporários (em memória)
	◦	Arquivos CSV/Excel (opcional)
	•	Entidades:
	◦	Produto
	◦	Demanda histórica
	◦	Previsão
	◦	Método
📌 O documento prevê inclusive upload de arquivos como evolução do sistema

🔄 3. Fluxo de Processamento

 
1. Usuário insere dados (UI)
2. Sistema valida os dados
3. Dados são organizados (série temporal)
4. Método de previsão é aplicado
5. Sistema calcula erro (se possível)
6. Resultados são gerados
7. Gráficos e tabelas são exibidos
8. Sistema gera recomendação gerencial

📌 Esse fluxo corresponde diretamente ao ciclo de “entrada → processamento → saída” descrito no material

🧩 4. Arquitetura em Diagrama (texto)

 
             ┌───────────────────────────┐
             │        USUÁRIO           │
             └────────────┬─────────────┘
                          ↓
             ┌───────────────────────────┐
             │  INTERFACE (Streamlit)   │
             │ - Inputs                 │
             │ - Tabelas               │
             │ - Gráficos              │
             └────────────┬─────────────┘
                          ↓
             ┌───────────────────────────┐
             │  LÓGICA DE NEGÓCIO       │
             │ - Validação de dados     │
             │ - Métodos de previsão    │
             │ - Cálculo de erro        │
             │ - Interpretação          │
             └────────────┬─────────────┘
                          ↓
             ┌───────────────────────────┐
             │     DADOS                │
             │ - Série histórica        │
             │ - Previsões              │
             │ - Métodos               │
             └───────────────────────────┘


🚀 5. Possíveis Extensões da Arquitetura
Com base no documento, o sistema pode evoluir para:
	•	🔗 Integração com banco de dados
	•	☁️ Deploy online (Streamlit Cloud)
	•	📂 Upload de planilhas
	•	📊 Comparação automática de métodos
	•	📄 Geração de relatórios PDF
 

### ✅ 6. Resumo
A arquitetura proposta:
	•	É simples e didática, ideal para alunos iniciantes
	•	Segue o modelo:
	◦	Entrada → Processamento → Saída
	•	Usa:
	◦	Streamlit (frontend leve)
	◦	Python (lógica)
	•	Permite evolução sem necessidade de reestruturação

Segue o Diagrama C4 (nível 1 e 2) do sistema “Previsor de Demanda Semanal”, estruturado conforme o documento (entradas, processamento e saída do app em Streamlit + Python)

🧭 C4 – Nível 1 (Contexto do Sistema)
Mostra o sistema como um todo e suas interações.

```mermaid
flowchart LR

    Usuario["👤 Usuário
    (Aluno / Gestor)"]

    Sistema["📊 Sistema
    Previsor de Demanda Semanal
    Python + Streamlit"]

    Usuario -->|"Informa produto,
    demandas históricas,
    método e semanas futuras"| Sistema

    Sistema -->|"Exibe previsões,
    gráficos, métricas e
    recomendações gerenciais"| Usuario
```

🧱 C4 – Nível 2 (Containers)
Mostra os principais blocos internos do sistema.

```mermaid
flowchart TB

    Usuario["👤 Usuário"]

    subgraph Sistema["📊 Previsor de Demanda Semanal"]

        UI["🎨 Interface Web
        Streamlit"]

        Aplicacao["⚙️ Aplicação Python
        Lógica de Negócio"]

        Dados["💾 Camada de Dados
        Memória / CSV / Excel"]

    end

    Usuario --> UI

    UI --> Aplicacao

    Aplicacao --> Dados

    Dados --> Aplicacao

    Aplicacao --> UI

    UI --> Usuario
```

⚙️ C4 – Nível 3 (Componentes da Aplicação)
Detalha a lógica interna da aplicação Python.
 
```mermaid

flowchart TB

    Usuario["👤 Usuário"]

    UI["🎨 Interface Streamlit"]

    Validacao["✅ Validação de Dados"]

    Tratamento["📋 Tratamento da Série Histórica"]

    Previsao["📈 Motor de Previsão"]

    Avaliacao["📊 Avaliação de Erro"]

    Interpretacao["🧠 Interpretação Gerencial"]

    Visualizacao["📉 Gráficos e Tabelas"]

    Dados["💾 Dados
    Histórico / Previsões"]

    Usuario --> UI

    UI --> Validacao

    Validacao --> Tratamento

    Tratamento --> Previsao

    Previsao --> Avaliacao

    Previsao --> Dados

    Avaliacao --> Dados

    Dados --> Interpretacao

    Dados --> Visualizacao

    Interpretacao --> UI

    Visualizacao --> UI

    UI --> Usuario
```

### ✅ Como o C4 reflete o documento
O modelo está diretamente alinhado com:

🔹 Entradas:
	•	Produto
	•	Demandas históricas
	•	Método
	•	Semanas futuras

🔹 Processamentos:
	•	Organização da série histórica
	•	Cálculo de previsões
	•	Cálculo de erro
	•	Comparação de métodos

🔹 Saídas:
	•	Tabelas
	•	Gráficos
	•	Indicadores
	•	Recomendação gerencial