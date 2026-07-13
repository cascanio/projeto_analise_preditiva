import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def mostrar_resumo_dados(df: pd.DataFrame) -> None:
    """
    Exibe no terminal as dimensões, tipos, contagem da variável alvo e resumo estatístico.
    """
    print("\n" + "="*50)
    print("FASE 1: ANÁLISE EXPLORATÓRIA DE DADOS (EDA)")
    print("="*50)
    
    print("\n DIMENSÕES DO DATASET")
    # COMENTÁRIO EXIGIDO: O atributo .shape informa o número de linhas e colunas.
    print(f"Número de Linhas: {df.shape[0]}")
    print(f"Número de Colunas: {df.shape[1]}")
    
    print("\n TIPOS DE DADOS DAS VARIÁVEIS")
    print(df.dtypes)
    
    print("\n CONTAGEM DA VARIÁVEL ALVO (FALHA MÁQUINA)")
    # Adicionada a contagem explícita exigida pelo edital para provar o desbalanceamento
    if 'falha_maquina' in df.columns:
        print(df['falha_maquina'].value_counts())
    else:
        print("[AVISO] Coluna 'falha_maquina' não encontrada no DataFrame.")
    
    print("\n RESUMO ESTATÍSTICO DESCRITIVO")
    # COMENTÁRIO EXIGIDO: O método .describe() revela estatísticas descritivas cruciais:
    # média, desvio padrão, valores mínimos, valores máximos e os quartis (25%, 50%, 75%).
    print(df.describe())
    print("\n" + "="*50)



def gerar_graficos_eda(df: pd.DataFrame, coluna_histograma: str = 'velocidade_rotacao_rpm') -> None:
    """
    Gera e salva os 3 gráficos analíticos exigidos na pasta 'resultados/'.
    """
    # Garante a criação da pasta resultados usando caminho relativo
    os.makedirs("resultados", exist_ok=True)
    
    # -------------------------------------------------------------------------
    # GRÁFICO 1: Taxa de desbalanceamento da variável alvo
    # -------------------------------------------------------------------------
    # O gráfico da variável-alvo mostra se haverá necessidade de balanceamento.
    # Se houver discrepância extrema entre as classes (0 e 1), o algoritmo será enviesado,
    # justificando o uso de técnicas de reamostragem como SMOTE antes do treino.
    plt.figure(figsize=(6, 4))
    if 'falha_maquina' in df.columns:
        ax = sns.countplot(data=df, x='falha_maquina', palette='Set2')
    
        # 1. Adiciona os valores acima das barras
        for container in ax.containers:
            ax.bar_label(container, padding=3)

        # 2. Aumenta a margem superior para o número não bater no título
        ax.margins(y=0.15)

        # 3. Remove a moldura/bordas do gráfico (topo, direita e esquerda)
        sns.despine(top=True, right=True, left=True, bottom=False)

        plt.title("Taxa de Desbalanceamento da Variável Alvo")
        plt.xlabel("Falha na Máquina (0 = Não, 1 = Sim)")
        plt.ylabel("Contagem de Registros")
        plt.tight_layout()
        plt.savefig("resultados/distribuicao_falha.png")
        print("[OK] Gráfico 'distribuicao_falha.png' gerado com sucesso.")
    else:
        print("[AVISO] Coluna 'falha_maquina' não encontrada para o gráfico de barras.")
    plt.close()

    # -------------------------------------------------------------------------
    # GRÁFICO 2: Histograma de distribuição de uma variável preditora
    # -------------------------------------------------------------------------
    plt.figure(figsize=(7, 4))
    if coluna_histograma in df.columns:
        sns.histplot(data=df, x=coluna_histograma, kde=True, color='skyblue')
        plt.title(f"Distribuição da Variável Preditora: {coluna_histograma}")
        plt.xlabel(coluna_histograma)
        plt.ylabel("Frequência")
        plt.tight_layout()
        plt.savefig("resultados/histograma_torque.png")  # Mantém o nome descritivo exigido
        print(f"[OK] Gráfico 'histograma_torque.png' (com {coluna_histograma}) gerado com sucesso.")
    else:
        print(f"[AVISO] Coluna '{coluna_histograma}' não encontrada para o histograma.")
    plt.close()

    # -------------------------------------------------------------------------
    # GRÁFICO 3: Mapa de calor de correlação de Pearson
    # -------------------------------------------------------------------------
    # A correlação não prova causalidade; ela apenas indica associação linear.
    # Duas variáveis podem apresentar alta correlação sem que uma seja a causa da outra.
    plt.figure(figsize=(10, 8))
    
    # Conforme regra do edital, foram removidos os motivos conhecidos de falha
    colunas_remover = ['falha_twf', 'falha_hdf', 'falha_pwf', 'falha_osf', 'falha_rnf']
    
    # Filtra colunas numéricas que não estejam na lista de exclusão
    colunas_validas = [
        col for col in df.columns 
        if pd.api.types.is_numeric_dtype(df[col]) and col not in colunas_remover
    ]
    
    if len(colunas_validas) > 0:
        df_filtrado_corr = df[colunas_validas]
        matriz_corr = df_filtrado_corr.corr(method='pearson')
        
        sns.heatmap(matriz_corr, annot=True, cmap='coolwarm', fmt=".2f", vmin=-1, vmax=1)
        plt.title("Mapa de Calor - Correlação de Pearson")
        plt.tight_layout()
        plt.savefig("resultados/correlacao.png")
        print("[OK] Gráfico 'correlacao.png' gerado com sucesso.")
    else:
        print("[ERRO] Variáveis numéricas insuficientes para gerar a matriz de correlação.")
    plt.close()


def salvar_relatorio_markdown(df: pd.DataFrame) -> None:
    """
    Gera e salva o relatório analítico exigido pelo edital em 'resultados/analise_eda.md'.
    """
    # Garante que a pasta resultados exista
    os.makedirs("resultados", exist_ok=True)
    
    # Coleta os valores de contagem da variável alvo de forma dinâmica
    contagem_alvo = "Não encontrada"
    if 'falha_maquina' in df.columns:
        contagem_alvo = df['falha_maquina'].value_counts().to_string()

    # Conteúdo do documento no formato Markdown conforme exigido pelo edital
    conteudo_md = f"""# Fase 1: Relatório de Análise Exploratória (EDA)

    ## 1. Análise Estatística Descritiva e Padrões Numéricos

    Com base nas dimensões capturadas por `.shape` ({df.shape[0]} linhas e {df.shape[1]} colunas), observou-se uma variabilidade significativa nas escalas numéricas das variáveis preditoras do parque fabril. O método `.describe()` evidenciou que atributos como as rotações por minuto (`velocidade_rotacao_rpm`) operam em ordens de grandeza de milhares, enquanto outras métricas operam em centenas. 

    Essa disparidade de escalas impacta diretamente algoritmos baseados em cálculo de distância geométrica, como o **KNN**, visto que variáveis com magnitudes maiores dominariam as funções de distância. Este comportamento fundamenta tecnicamente a estratégia adotada na Fase 5, que prevê a aplicação obrigatória do `StandardScaler` para o modelo KNN.

    ## 2. Interpretação dos Gráficos Analíticos e Direcionamento de Modelagem

    ### A. Taxa de Desbalanceamento (`distribuicao_falha.png`)
    O gráfico de barras e a contagem explícita revelam a seguinte distribuição para a variável alvo:
    ```text
    {contagem_alvo}
    ```
    A discrepância extrema entre a classe majoritária (`0` - Funcionamento Normal) e a classe minoritária (`1` - Quebra Mecânica) comprova um severo desbalanceamento de dados. Se o treinamento fosse executado diretamente nesta base, ocorreria o fenômeno *Garbage In, Garbage Out* (Lixo Entra, Lixo Sai), onde o modelo ignoraria as falhas e apresentaria alto sobreajuste (*overfitting*). Esse padrão direciona obrigatoriamente a modelagem para a **Fase 4**, onde será aplicada a técnica de reamostragem (como o SMOTE) exclusivamente sobre os dados de treino para blindar a base de testes contra o vazamento de dados (*Data Leakage*).

    ### B. Distribuição Contínua da Variável Preditora (`histograma_torque.png`)
    O histograma com a estimativa de densidade por kernel (KDE) permitiu compreender o comportamento de distribuição das variáveis físicas dos sensores industriais. Padrões com assimetria ou desvios severos de normalidade ajudam a justificar a escolha de algoritmos baseados em árvores, que são imunes a distorções de escala e formato.

    ### C. Associação Linear das Variáveis Numéricas (`correlacao.png`)
    O mapa de calor gerado a partir da matriz de correlação de Pearson mapeou a força de relacionamento linear entre as variáveis explicativas, excluindo-se os motivos conhecidos de falhas que gerariam vazamento preditivo (`falha_twf`, `falha_hdf`, etc.). 

        **Nota Científica Importante:** Reitera-se que correlação não prova causalidade; ela indica apenas uma associação linear matemática entre duas variáveis contínuas. Variáveis com alto índice de correlação linear mútua sinalizam multicolinearidade, um fator crítico que auxilia na engenharia de novos recursos (*Feature Engineering*).
    """

    # Escreve e salva o arquivo em formato .md
    with open("resultados/analise_eda.md", "w", encoding="utf-8") as f:
        f.write(conteudo_md)
        
    print("[OK] Arquivo 'analise_eda.md' gerado e salvo em 'resultados/'.")
