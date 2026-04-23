import pandas as pd

#TRANSFORMAR O ARQUIVO EM UMA VARIAVEL LEGIVEL
df_excel = pd.read_excel("Tipos_de_Dados/dadosEstruturados.xlsx", sheet_name=["Planilha Estruturada"])

print(df_excel)