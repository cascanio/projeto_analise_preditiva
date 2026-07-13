

import pandas as pd
def ler_csv(caminho):
    # Usa o pandas para ler o arquivo enviado por parâmetro
    dataframe = pd.read_csv(caminho)
    # Retorna o resultado
    return dataframe