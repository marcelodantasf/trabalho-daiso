# Plano de Testes - Previsor de Demanda Semanal

## 1. Objetivo

Validar se o aplicativo **Previsor de Demanda Semanal** atende aos requisitos da atividade, calcula previsoes coerentes, trata entradas invalidas, gera tabelas e graficos, e apresenta interpretacoes gerenciais uteis para o planejamento da producao.

## 2. Escopo dos Testes

Os testes cobrem:

- Entrada de dados do produto.
- Entrada e validacao de demandas historicas.
- Numero de semanas futuras.
- Metodos de previsao: ingenuo, media movel simples, media movel ponderada, suavizacao exponencial simples e regressao linear simples.
- Tabelas e graficos.
- Calculo de erro.
- Comparacao entre metodos.
- Interpretacao gerencial.
- Uso em tela pequena/celular.

## 3. Criterios Gerais de Aprovacao

O aplicativo sera aprovado se:

- Nao quebrar com entradas invalidas.
- Produzir resultados numericos coerentes com os testes manuais.
- Exibir mensagens claras quando houver poucos dados ou dados incorretos.
- Gerar tabela e grafico para entradas validas.
- Apresentar recomendacao gerencial compativel com a tendencia da demanda.
- Informar que previsao e estimativa, nao certeza.

## 4. Ambiente de Teste

| Item | Configuracao sugerida |
|---|---|
| Sistema operacional | Windows, macOS ou Linux |
| Linguagem | Python 3.x |
| Execucao | `python -m streamlit run app.py` |
| Navegador | Chrome, Edge, Firefox ou Safari |
| Bibliotecas | streamlit, pandas, numpy, matplotlib ou plotly, scikit-learn quando usado |

## 5. Dados de Referencia

### 5.1 Serie com crescimento leve

| Semana | Demanda |
|---:|---:|
| 1 | 120 |
| 2 | 125 |
| 3 | 130 |
| 4 | 128 |
| 5 | 135 |
| 6 | 140 |
| 7 | 145 |
| 8 | 150 |
| 9 | 148 |
| 10 | 155 |
| 11 | 160 |
| 12 | 165 |

Resultado esperado: tendencia leve de crescimento e recomendacao para verificar capacidade produtiva das proximas semanas.

### 5.2 Testes manuais conhecidos

| Situacao | Entrada | Resultado esperado |
|---|---|---|
| Media movel de 3 semanas | 155, 160, 165 | Previsao da proxima semana = 160 |
| Regressao com crescimento constante | 100, 110, 120, 130 | Proximas previsoes proximas de 140, 150 e 160 |
| Metodo ingenuo | Serie terminada em 165 | Proxima previsao = 165 |
| Media movel ponderada | 100, 110, 120 com pesos 0,2, 0,3, 0,5 | Previsao = 113 |

## 6. Casos de Teste

| ID | Nome do teste | Objetivo | Dados de entrada | Metodo | Resultado esperado | Como verificar |
|---|---|---|---|---|---|---|
| CT-01 | Demanda estavel | Confirmar que o app reconhece estabilidade. | Produto: Camiseta; demandas: 100, 100, 100, 100, 100, 100, 100, 100; semanas futuras: 4 | Media movel simples | Previsoes proximas de 100; mensagem de estabilidade. | Conferir tabela de previsao, grafico plano e recomendacao gerencial. |
| CT-02 | Demanda crescente | Confirmar que o app identifica crescimento. | Produto: Copo; demandas: 100, 110, 120, 130; semanas futuras: 3 | Regressao linear | Previsoes proximas de 140, 150 e 160; mensagem de crescimento. | Comparar resultado com calculo esperado e ler recomendacao. |
| CT-03 | Demanda decrescente | Confirmar que o app identifica queda. | Produto: Caderno; demandas: 200, 180, 160, 140, 120, 100; semanas futuras: 4 | Regressao linear | Previsoes decrescentes; alerta de cautela para evitar excesso de estoque. | Verificar grafico descendente e texto gerencial. |
| CT-04 | Media movel manual | Validar formula de media movel simples. | Produto: Garrafa; demandas: 155, 160, 165; janela: 3; semanas futuras: 1 | Media movel simples | Previsao igual a 160. | Conferir valor exibido na tabela de previsao. |
| CT-05 | Poucos dados historicos | Verificar tratamento de serie insuficiente. | Produto: Agenda; demandas: 100, 120; semanas futuras: 4 | Media movel simples | App deve alertar que ha poucos dados ou ajustar a janela de forma clara. | Verificar se nao ocorre erro e se aparece mensagem de orientacao. |
| CT-06 | Campo vazio | Validar obrigatoriedade de preenchimento. | Produto preenchido; campo de demandas vazio | Qualquer metodo | App deve impedir calculo e exibir mensagem clara. | Clicar para calcular e observar alerta, sem traceback. |
| CT-07 | Valor negativo | Impedir demanda negativa. | Produto: Mochila; demandas: 100, -50, 120 | Qualquer metodo | App deve rejeitar valor negativo e explicar o problema. | Verificar mensagem de validacao e ausencia de previsao incorreta. |
| CT-08 | Valor nao numerico | Impedir texto no campo de demanda. | Produto: Caneta; demandas: 100, abc, 120 | Qualquer metodo | App deve rejeitar valor nao numerico. | Verificar mensagem de erro amigavel. |
| CT-09 | Valor zero | Confirmar que demanda zero e tratada como dado valido quando fizer sentido. | Produto: Produto sazonal; demandas: 0, 10, 0, 20, 0, 15, 0, 25 | Media movel simples | App deve calcular sem quebrar e indicar possivel irregularidade. | Conferir tabela, grafico e recomendacao. |
| CT-10 | Serie irregular | Avaliar interpretacao para alta variacao. | Produto: Evento; demandas: 50, 180, 60, 220, 70, 200, 65, 210 | Media movel simples | Previsao deve ser calculada, mas recomendacao deve alertar sobre alta variacao. | Ler mensagem gerencial e observar grafico oscilante. |
| CT-11 | Suavizacao exponencial | Validar comportamento do alfa. | Produto: Cafe; demandas: 100, 105, 110, 130, 150; alfa baixo e alfa alto, se configuravel | Suavizacao exponencial | Alfa maior deve reagir mais aos valores recentes. | Comparar previsoes geradas com alfa baixo e alto. |
| CT-12 | Media movel ponderada | Validar pesos recentes maiores. | Produto: Caixa; demandas: 100, 110, 120; pesos: 0,2, 0,3, 0,5 | Media movel ponderada | Previsao igual ou proxima de 113. | Conferir valor previsto. |
| CT-13 | Metodo ingenuo | Validar previsao pelo ultimo valor. | Produto: Sapato; demandas: 120, 125, 130, 128, 135, 140, 145, 150, 148, 155, 160, 165 | Ingenuo | Proxima previsao igual a 165. | Conferir primeira linha da tabela de previsao. |
| CT-14 | Previsao de 4 semanas | Confirmar quantidade de semanas futuras. | Produto: Livro; demandas: 120, 125, 130, 128, 135, 140, 145, 150, 148, 155, 160, 165; semanas futuras: 4 | Media movel simples | Tabela deve conter exatamente 4 semanas futuras. | Contar linhas da tabela de previsao. |
| CT-15 | Grafico com historico e previsao | Verificar saida visual principal. | Usar a serie de crescimento leve de 12 semanas | Qualquer metodo valido | Grafico deve aparecer com historico e previsao identificaveis. | Conferir legenda, eixos e ausencia de erro visual. |
| CT-16 | Comparacao entre metodos | Validar comparacao automatica, se implementada. | Usar serie de crescimento leve de 12 semanas | Multiplos metodos | App deve mostrar erro de cada metodo e indicar menor erro historico. | Conferir tabela/ranking e mensagem de cautela sobre erro historico. |
| CT-17 | Calculo de erro | Verificar metrica de erro medio. | Serie com dados suficientes para separar treino/teste ou backtesting | Metodo selecionado | App deve exibir erro medio absoluto ou metrica equivalente. | Validar se metrica aparece apenas quando houver dados suficientes. |
| CT-18 | Responsividade no celular | Conferir legibilidade em tela pequena. | Abrir app no navegador com largura reduzida | Nao se aplica | Campos, tabela, grafico e textos devem continuar legiveis. | Usar modo responsivo do navegador ou celular. |
| CT-19 | Aviso de incerteza | Garantir interpretacao critica. | Qualquer serie valida | Qualquer metodo | App deve informar que previsao nao e certeza. | Verificar texto junto aos resultados. |
| CT-20 | Nome do produto nos resultados | Confirmar rastreabilidade da analise. | Produto: Caneca personalizada; dados validos | Qualquer metodo | Nome deve aparecer no titulo, tabela ou resultado. | Conferir exibicao do produto analisado. |

## 7. Testes por Metodo de Previsao

| Metodo | Teste minimo esperado | Criterio de aprovacao |
|---|---|---|
| Ingenuo | Ultima demanda 165 | Previsao da proxima semana igual a 165 |
| Media movel simples | 155, 160, 165 | Previsao igual a 160 com janela 3 |
| Media movel ponderada | 100, 110, 120 com pesos 0,2, 0,3, 0,5 | Previsao igual a 113 |
| Suavizacao exponencial | Serie com aumento recente | Alfa maior deve responder mais ao aumento recente |
| Regressao linear | 100, 110, 120, 130 | Previsoes proximas de 140, 150 e 160 |

## 8. Testes de Interpretacao Gerencial

| Comportamento da demanda | Entrada sugerida | Mensagem esperada |
|---|---|---|
| Crescente | 100, 110, 120, 130 | Verificar se a capacidade produtiva sera suficiente. |
| Decrescente | 200, 180, 160, 140 | Produzir com cautela para evitar excesso de estoque. |
| Estavel | 100, 100, 100, 100 | Manter planejamento usando a previsao como referencia. |
| Irregular | 50, 180, 60, 220 | Analisar fatores externos, sazonalidade, promocoes ou eventos. |

## 9. Registro de Execucao

Durante a execucao real dos testes, preencher a tabela abaixo.

| ID do teste | Data | Responsavel | Resultado obtido | Status | Observacoes |
|---|---|---|---|---|---|
| CT-01 |  |  |  | Pendente |  |
| CT-02 |  |  |  | Pendente |  |
| CT-03 |  |  |  | Pendente |  |
| CT-04 |  |  |  | Pendente |  |
| CT-05 |  |  |  | Pendente |  |
| CT-06 |  |  |  | Pendente |  |
| CT-07 |  |  |  | Pendente |  |
| CT-08 |  |  |  | Pendente |  |
| CT-09 |  |  |  | Pendente |  |
| CT-10 |  |  |  | Pendente |  |
| CT-11 |  |  |  | Pendente |  |
| CT-12 |  |  |  | Pendente |  |
| CT-13 |  |  |  | Pendente |  |
| CT-14 |  |  |  | Pendente |  |
| CT-15 |  |  |  | Pendente |  |
| CT-16 |  |  |  | Pendente |  |
| CT-17 |  |  |  | Pendente |  |
| CT-18 |  |  |  | Pendente |  |
| CT-19 |  |  |  | Pendente |  |
| CT-20 |  |  |  | Pendente |  |

## 10. Riscos e Cuidados nos Testes

- Nao avaliar apenas se o app "abre"; os calculos precisam fazer sentido.
- Nao aceitar previsao como certeza absoluta.
- Conferir pelo menos um caso manual para cada metodo implementado.
- Testar entradas invalidas antes da apresentacao final.
- Registrar erros encontrados e correcoes feitas com apoio da IA.
- Explicar no relatorio as limitacoes dos metodos simples, especialmente em demanda irregular ou sazonal.
