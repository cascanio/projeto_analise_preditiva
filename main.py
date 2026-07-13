from funcoes.leitura_dados import ler_csv

# Importa as funções de análise exploratória criadas para a Fase 1
from funcoes.eda import mostrar_resumo_dados, gerar_graficos_eda, salvar_relatorio_markdown

def main():
    # Nome do arquivo
    meu_arquivo = "./dados_brutos/manutencao_preditiva.csv"
    
    # Chama a função e guarda o resultado na variável df
    df = ler_csv(meu_arquivo)
    
    # Mostra o resultado na tela
    print("Dados carregados com sucesso.")

     # 1. Executa a exibição de dimensões, tipos e describe no terminal
    mostrar_resumo_dados(df)
    
    # 2. Gera e salva os 3 gráficos analíticos (distribuicao_falha.png, histograma_torque.png, correlacao.png)
    gerar_graficos_eda(df, coluna_histograma='velocidade_rotacao_rpm')

    # 3. Cria e salva o arquivo resultados/analise_eda.md automaticamente com as justificativas do edital
    salvar_relatorio_markdown(df)
    
    print("\n[SUCESSO] Fase 1 finalizada. Relatório e gráficos salvos na pasta 'resultados/'.")
        

if __name__ == "__main__":
    main()