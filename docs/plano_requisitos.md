# Plano de Requisitos - Previsor de Demanda Semanal

## 1. Contexto

O sistema **Previsor de Demanda Semanal** e um aplicativo web didatico para apoiar o planejamento da producao de uma pequena empresa. O usuario informa dados historicos de demanda semanal de um produto, escolhe um metodo de previsao e recebe previsoes para semanas futuras, graficos, metricas de erro e uma recomendacao gerencial.

O produto final esperado, conforme o documento da atividade, e um aplicativo em **Python + Streamlit**, desenvolvido com apoio de IA generativa, com registro de prompts, testes e interpretacao dos resultados.

## 2. Objetivo do Sistema

Permitir que alunos de Administracao da Producao transformem uma situacao-problema de previsao de demanda em uma aplicacao simples, testavel e interpretavel, sem depender de conhecimentos avancados de programacao.

## 3. Usuarios

| Usuario | Papel no sistema | Necessidade principal |
|---|---|---|
| Aluno/desenvolvedor | Cria, executa, testa e explica o app | Aprender requisitos, previsao de demanda, testes e uso de IA generativa |
| Professor/avaliador | Avalia funcionamento, coerencia e interpretacao | Verificar se o app atende ao escopo, metodos e entregaveis |
| Gestor simulado de producao | Usa os resultados para tomada de decisao | Entender se deve manter, aumentar ou reduzir a producao |

## 4. Entradas Principais

| Campo | Tipo de dado | Fonte | Obrigatorio |
|---|---|---|---|
| Nome do produto | Texto/string | Usuario, por entrada manual | Sim |
| Demandas historicas semanais | Lista numerica/array | Usuario, por digitacao manual ou planilha em versao futura | Sim |
| Numero de semanas a prever | Numero inteiro | Usuario, por entrada manual | Sim |
| Metodo de previsao | Texto/categoria | Usuario, por selecao no aplicativo | Sim |

## 5. Saidas Esperadas

| Saida | Descricao |
|---|---|
| Tabela historica | Lista as semanas passadas e as demandas reais informadas |
| Tabela de previsao | Mostra as semanas futuras e os valores previstos |
| Grafico | Compara historico e previsao em uma visualizacao clara |
| Metricas de erro | Exibe erro medio absoluto ou metrica equivalente quando houver dados suficientes |
| Indicador de tendencia | Classifica a demanda como crescente, decrescente, estavel ou irregular |
| Recomendacao gerencial | Explica o impacto da previsao para producao, estoque e capacidade |

## 6. Frameworks, Bibliotecas e Metodologias Sugeridas para o Backend

### 6.1 Stack recomendada

| Item | Sugestao | Justificativa |
|---|---|---|
| Linguagem | Python | Linguagem indicada no enunciado, simples para iniciantes e adequada para analise de dados |
| App web | Streamlit | Atende ao produto final esperado e permite criar interface e logica em um unico projeto simples |
| Manipulacao de dados | pandas | Facilita tabelas historicas, previsoes e organizacao da serie temporal |
| Calculos numericos | numpy | Apoia medias, pesos, vetores e operacoes matematicas |
| Regressao linear | scikit-learn ou numpy.polyfit | Permite implementar regressao simples de forma confiavel |
| Graficos | plotly ou matplotlib | Gera visualizacoes do historico e das previsoes |
| Validacao | Funcoes Python dedicadas | Mantem as regras de negocio separadas da interface |
| Testes | pytest | Facilita testes automatizados das funcoes de previsao e validacao |

### 6.2 Estrategia arquitetural

Para o escopo da atividade, nao e necessario criar uma API backend separada. O backend pode ser representado pela camada de logica de negocio em Python, chamada pela interface Streamlit.

Estrutura sugerida:

```text
app.py
src/
  app/
    backend/
      forecast_methods.py
      validation.py
      metrics.py
      interpretation.py
    frontend/
      app.py
  data/
    dados.csv
    dados.xlsx
tests/
  test_forecast_methods.py
  test_validation.py
  test_interpretation.py
requirements.txt
```

O arquivo `app.py` na raiz pode ser usado apenas como atalho opcional. A implementacao principal da interface deve ficar em `src/app/frontend/app.py`, executada com `python -m streamlit run src/app/frontend/app.py`.

### 6.3 Metodologias sugeridas

| Metodologia | Aplicacao no projeto |
|---|---|
| Desenvolvimento incremental | Comecar com media movel simples e evoluir para outros metodos |
| Vibe coding assistido por IA | Usar IA para gerar, revisar e corrigir codigo, mantendo diario de prompts |
| Arquitetura em camadas | Separar apresentacao, regras de negocio, dados e visualizacao |
| Testes caixa-preta | Validar o app a partir de entradas e saidas esperadas |
| Testes unitarios | Testar formulas de previsao, validacoes e interpretacao gerencial |
| Validacao manual de formulas | Conferir resultados simples, como media movel de 155, 160 e 165 igual a 160 |
| Analise critica gerencial | Reforcar que previsao nao e certeza e depende da qualidade dos dados |

## 7. Escopo

### 7.1 Escopo minimo obrigatorio

- Entrada manual de demandas de 8 a 12 semanas.
- Calculo de previsao por media movel simples.
- Previsao das proximas 4 semanas.
- Grafico com historico e previsao.
- Mensagem simples de interpretacao gerencial.

### 7.2 Escopo intermediario recomendado

- Metodo ingenuo.
- Media movel simples.
- Media movel ponderada.
- Suavizacao exponencial simples.
- Regressao linear simples.
- Grafico comparativo entre metodos.
- Calculo de erro medio.
- Recomendacao gerencial.

### 7.3 Escopo avancado opcional

- Upload de planilha CSV ou Excel.
- Comparacao automatica entre metodos.
- Escolha do melhor metodo pelo menor erro.
- Calculo de estoque sugerido.
- Comparacao entre previsao e capacidade produtiva.
- Geracao de relatorio PDF.
- Publicacao online.
- Layout responsivo para celular.

## 8. Requisitos Funcionais

| Codigo | Nome | Descricao | Prioridade | Como testar |
|---|---|---|---|---|
| RF-01 | Informar produto | O app deve permitir informar o nome do produto analisado. | Obrigatoria | Preencher o campo e verificar se o nome aparece nos resultados. |
| RF-02 | Inserir demandas historicas | O app deve permitir inserir uma lista de demandas semanais numericas. | Obrigatoria | Informar 8 a 12 valores validos e verificar se a tabela historica e gerada. |
| RF-03 | Validar demandas | O app deve impedir valores vazios, negativos ou nao numericos. | Obrigatoria | Inserir campo vazio, texto e valor negativo; verificar mensagem de erro. |
| RF-04 | Escolher semanas futuras | O app deve permitir selecionar quantas semanas futuras serao previstas. | Obrigatoria | Escolher 4 semanas e verificar se a tabela de previsao possui 4 linhas. |
| RF-05 | Escolher metodo de previsao | O app deve permitir selecionar pelo menos um metodo de previsao. | Obrigatoria | Selecionar cada metodo disponivel e verificar se a previsao e recalculada. |
| RF-06 | Calcular metodo ingenuo | O app deve calcular previsao igual ao ultimo valor real observado. | Desejavel | Informar serie terminada em 165 e verificar previsao igual ou proxima de 165. |
| RF-07 | Calcular media movel simples | O app deve calcular a media das ultimas semanas conforme janela definida. | Obrigatoria | Usar 155, 160, 165 com janela 3 e verificar previsao 160. |
| RF-08 | Calcular media movel ponderada | O app deve aplicar pesos maiores aos dados mais recentes. | Desejavel | Usar 100, 110, 120 com pesos 0,2, 0,3 e 0,5 e verificar previsao 113. |
| RF-09 | Calcular suavizacao exponencial | O app deve calcular previsoes usando alfa configuravel ou padrao. | Desejavel | Usar uma serie conhecida e conferir se alfa maior reage mais aos dados recentes. |
| RF-10 | Calcular regressao linear | O app deve projetar tendencia usando a sequencia de semanas. | Desejavel | Usar 100, 110, 120, 130 e verificar previsoes proximas de 140, 150 e 160. |
| RF-11 | Gerar tabela historica | O app deve mostrar semana e demanda real. | Obrigatoria | Informar dados validos e conferir se todas as semanas aparecem. |
| RF-12 | Gerar tabela de previsao | O app deve mostrar semana futura e demanda prevista. | Obrigatoria | Gerar previsao de 4 semanas e conferir semanas futuras. |
| RF-13 | Gerar grafico | O app deve exibir historico e previsao no mesmo grafico ou em grafico comparativo. | Obrigatoria | Inserir dados validos e verificar se o grafico aparece sem erro. |
| RF-14 | Calcular erro | O app deve calcular erro medio absoluto quando houver dados suficientes. | Desejavel | Rodar comparacao com serie historica suficiente e verificar exibicao da metrica. |
| RF-15 | Comparar metodos | O app deve comparar metodos e indicar o menor erro historico, quando disponivel. | Opcional | Executar multiplos metodos e verificar ranking ou indicacao do menor erro. |
| RF-16 | Gerar interpretacao gerencial | O app deve apresentar recomendacao para crescimento, queda, estabilidade ou irregularidade. | Obrigatoria | Testar series crescentes, decrescentes, estaveis e irregulares. |
| RF-17 | Alertar sobre limitacoes | O app deve informar que previsao nao e certeza e depende da qualidade dos dados. | Obrigatoria | Verificar mensagem visivel junto ao resultado. |
| RF-18 | Upload de planilha | O app pode permitir importar CSV ou Excel com semanas e demandas. | Opcional | Enviar arquivo valido e verificar preenchimento automatico da serie. |

## 9. Requisitos Nao Funcionais

| Codigo | Nome | Descricao | Prioridade | Como testar |
|---|---|---|---|---|
| RNF-01 | Usabilidade | A interface deve ser simples, em portugues e adequada a alunos leigos. | Obrigatoria | Um usuario deve conseguir executar o fluxo sem explicacao externa longa. |
| RNF-02 | Clareza visual | Tabelas, indicadores e graficos devem ser legiveis. | Obrigatoria | Abrir no navegador e verificar contraste, rotulos e organizacao. |
| RNF-03 | Responsividade | O app deve funcionar de forma legivel em navegador de celular. | Desejavel | Abrir em largura pequena e verificar se campos e graficos continuam usaveis. |
| RNF-04 | Confiabilidade dos calculos | As formulas devem produzir resultados coerentes com testes manuais. | Obrigatoria | Executar os casos de teste com resultados conhecidos. |
| RNF-05 | Simplicidade tecnica | O app nao deve exigir banco de dados, login ou APIs externas no escopo principal. | Obrigatoria | Verificar codigo e requirements.txt. |
| RNF-06 | Reprodutibilidade | O projeto deve rodar com requirements.txt e comando Streamlit. | Obrigatoria | Instalar dependencias e executar `python -m streamlit run src/app/frontend/app.py`. |
| RNF-07 | Manutenibilidade | A logica de previsao deve ficar preferencialmente em funcoes separadas. | Desejavel | Revisar codigo e verificar funcoes para metodos, validacao e interpretacao. |
| RNF-08 | Desempenho | O app deve responder rapidamente para series pequenas de entrada manual. | Desejavel | Informar 12 semanas e verificar resposta sem demora perceptivel. |
| RNF-09 | Acessibilidade basica | Mensagens devem ser textuais e nao depender apenas de cor. | Desejavel | Verificar se alertas e resultados tem texto claro. |
| RNF-10 | Etica e privacidade | O app nao deve usar dados sigilosos reais de empresas sem autorizacao. | Obrigatoria | Conferir orientacao no relatorio e nos dados usados na demonstracao. |

## 10. Regras de Negocio

| Codigo | Regra |
|---|---|
| RN-01 | Demandas historicas representam vendas, pedidos ou solicitacoes por semana. |
| RN-02 | Valores de demanda nao podem ser negativos. |
| RN-03 | O escopo minimo deve aceitar entre 8 e 12 semanas de historico. |
| RN-04 | A previsao padrao da atividade deve contemplar 4 semanas futuras. |
| RN-05 | Previsoes devem ser apresentadas como estimativas, nao como certeza. |
| RN-06 | Em demanda crescente, a recomendacao deve alertar sobre capacidade produtiva. |
| RN-07 | Em demanda decrescente, a recomendacao deve alertar sobre excesso de estoque. |
| RN-08 | Em demanda estavel, a recomendacao deve apoiar manutencao do planejamento. |
| RN-09 | Em demanda irregular, a recomendacao deve sugerir analise de fatores externos, sazonalidade ou eventos. |
| RN-10 | O menor erro historico nao garante a melhor previsao futura. |

## 11. Criterios de Aceitacao

O aplicativo sera considerado aceitavel para a atividade quando:

- Permitir inserir produto, historico, metodo e semanas futuras.
- Calcular corretamente pelo menos a media movel simples.
- Gerar tabela historica, tabela de previsao e grafico.
- Exibir interpretacao gerencial alinhada ao comportamento da demanda.
- Tratar entradas invalidas sem quebrar a aplicacao.
- Conter plano de testes com pelo menos 10 casos.
- Ser explicavel pelos alunos, incluindo formulas, limitacoes e uso de IA generativa.

## 12. Rastreabilidade com a Avaliacao

| Criterio da rubrica | Requisitos relacionados |
|---|---|
| Clareza do problema de producao | RF-01, RF-16, RF-17 |
| Qualidade dos requisitos | Todos os requisitos deste documento |
| Aplicacao correta dos metodos | RF-06 a RF-10, RNF-04 |
| Funcionamento do aplicativo | RF-01 a RF-17, RNF-06 |
| Qualidade dos testes | Plano de testes, RNF-04 |
| Diario de prompts | Metodologia de vibe coding assistido por IA |
| Interpretacao gerencial | RF-16, RF-17, RN-06 a RN-10 |
