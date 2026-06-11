# Previsor de Demanda Semanal

## Objetivo do projeto

O projeto e um aplicativo web didatico para previsao de demanda semanal, criado em Python com Streamlit. Ele apoia alunos de Administracao da Producao na transformacao de uma situacao-problema em uma aplicacao simples, testavel e interpretavel.

O usuario informa o nome de um produto, uma serie historica de demandas semanais, o metodo de previsao e a quantidade de semanas futuras. O sistema valida os dados, calcula a previsao, mostra tabelas e grafico, compara metodos quando possivel, calcula erro medio absoluto e gera uma recomendacao gerencial para apoiar decisoes de producao, estoque e capacidade.

Metodos de previsao implementados:

- Ingenuo
- Media movel simples
- Media movel ponderada
- Suavizacao exponencial simples
- Regressao linear simples

## Estrutura de pastas

```text
.
+-- docs/
|   +-- atividade_previsao_demanda_vibe_coding.pdf
|   +-- guia_arquitetura.md
|   +-- plano_requisitos.md
|   +-- plano_testes.md
|   +-- table-input.png
+-- src/
|   +-- app/
|   |   +-- backend/
|   |   |   +-- forecast_methods.py
|   |   |   +-- interpretation.py
|   |   |   +-- metrics.py
|   |   |   +-- service.py
|   |   |   +-- validation.py
|   |   +-- frontend/
|   |       +-- app.py
|   +-- data/
|       +-- dados_exemplo.csv
|       +-- dados_exemplo.xlsx
+-- tests/
|   +-- test_backend.py
+-- requirements.txt
+-- README.md
```

Resumo das pastas:

- `docs/`: documentos de contexto, requisitos, arquitetura e plano de testes da atividade.
- `src/app/frontend/`: interface web em Streamlit.
- `src/app/backend/`: regras de negocio, metodos de previsao, validacoes, metricas e interpretacao gerencial.
- `src/data/`: arquivos de exemplo para entrada de dados.
- `tests/`: testes automatizados com pytest.

## Instalacao

1. Crie um ambiente virtual:

```bash
python -m venv .venv
```

2. Ative o ambiente virtual.

No Windows:

```bash
.venv\Scripts\activate
```

No macOS ou Linux:

```bash
source .venv/bin/activate
```

3. Instale as dependencias:

```bash
python -m pip install -r requirements.txt
```

## Comando para rodar testes

```bash
python -m pytest
```

## Comando para rodar o Streamlit

```bash
python -m streamlit run src/app/frontend/app.py
```
