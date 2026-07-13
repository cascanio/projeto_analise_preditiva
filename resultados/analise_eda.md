# Fase 1: Relatório de Análise Exploratória (EDA)

    ## 1. Análise Estatística Descritiva e Padrões Numéricos

    Com base nas dimensões capturadas por `.shape` (10000 linhas e 14 colunas), observou-se uma variabilidade significativa nas escalas numéricas das variáveis preditoras do parque fabril. O método `.describe()` evidenciou que atributos como as rotações por minuto (`velocidade_rotacao_rpm`) operam em ordens de grandeza de milhares, enquanto outras métricas operam em centenas. 

    Essa disparidade de escalas impacta diretamente algoritmos baseados em cálculo de distância geométrica, como o **KNN**, visto que variáveis com magnitudes maiores dominariam as funções de distância. Este comportamento fundamenta tecnicamente a estratégia adotada na Fase 5, que prevê a aplicação obrigatória do `StandardScaler` para o modelo KNN.

    ## 2. Interpretação dos Gráficos Analíticos e Direcionamento de Modelagem

    ### A. Taxa de Desbalanceamento (`distribuicao_falha.png`)
    O gráfico de barras e a contagem explícita revelam a seguinte distribuição para a variável alvo:
    ```text
    falha_maquina
0    9661
1     339
    ```
    A discrepância extrema entre a classe majoritária (`0` - Funcionamento Normal) e a classe minoritária (`1` - Quebra Mecânica) comprova um severo desbalanceamento de dados. Se o treinamento fosse executado diretamente nesta base, ocorreria o fenômeno *Garbage In, Garbage Out* (Lixo Entra, Lixo Sai), onde o modelo ignoraria as falhas e apresentaria alto sobreajuste (*overfitting*). Esse padrão direciona obrigatoriamente a modelagem para a **Fase 4**, onde será aplicada a técnica de reamostragem (como o SMOTE) exclusivamente sobre os dados de treino para blindar a base de testes contra o vazamento de dados (*Data Leakage*).

    ### B. Distribuição Contínua da Variável Preditora (`histograma_torque.png`)
    O histograma com a estimativa de densidade por kernel (KDE) permitiu compreender o comportamento de distribuição das variáveis físicas dos sensores industriais. Padrões com assimetria ou desvios severos de normalidade ajudam a justificar a escolha de algoritmos baseados em árvores, que são imunes a distorções de escala e formato.

    ### C. Associação Linear das Variáveis Numéricas (`correlacao.png`)
    O mapa de calor gerado a partir da matriz de correlação de Pearson mapeou a força de relacionamento linear entre as variáveis explicativas, excluindo-se os motivos conhecidos de falhas que gerariam vazamento preditivo (`falha_twf`, `falha_hdf`, etc.). 

        **Nota Científica Importante:** Reitera-se que correlação não prova causalidade; ela indica apenas uma associação linear matemática entre duas variáveis contínuas. Variáveis com alto índice de correlação linear mútua sinalizam multicolinearidade, um fator crítico que auxilia na engenharia de novos recursos (*Feature Engineering*).
    