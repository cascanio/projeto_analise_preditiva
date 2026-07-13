from funcoes.leitura_dados import ler_csv

def main():
    # Nome do arquivo
    meu_arquivo = "./dados_brutos/manutencao_preditiva.csv"
    
    # Chama a função e guarda o resultado na variável df
    df = ler_csv(meu_arquivo)
    
    # Mostra o resultado na tela
    print("Dados carregados com sucesso.")

if __name__ == "__main__":
    main()