#DADOS ESTRUTURADOS
#CRIAÇÃO DE DADOS ESTRUTURADOS

#BIBLIOTECAS QUE SE MAIS USAM (POR PADRÃO SEMPRE AS BIBLIOTECAS NO TOPO DO CÓDIGO) 
#pip install pandas
#pip install openpyxl

#BIBLIOTECA É UM CONJUNTO DE FUNÇÕES PARA UM MELHOR DESEMPENHO E UMA MELHOR VELOCIDADE

import pandas as pd

#ESTRUTUTRA DE DICIONÁRIO

dados_planilha ={
    "Nome: ": ["Gustavo", "Yasmin", "Maria", "João", "Pedro"],
    "Idade: ": [23,50,26,35,21],
    "Cidade: ": ["São Caetano do Sul", "Saca City", "Diadema", "São Bernardo", "Samto André"]
}

#PEGAR AS ESTRUTURA DE DADOS SALVOS E CONVERTER EM UMA PLANILHA DE DATA FRAME, 
# PODENDO SALVAR EM DIVERSOS TIPOS DE ARQUIVOS
df_planilha = pd.DataFrame(dados_planilha)

print(df_planilha)

with pd.ExcelWriter("dadosEstruturados.xlsx") as writer:
    df_planilha.to_excel(writer, sheet_name="Planilha Estruturada", index=0)