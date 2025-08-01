import pandas as pd

def exportar_a_csv(data, filename="resultados.csv"):
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
