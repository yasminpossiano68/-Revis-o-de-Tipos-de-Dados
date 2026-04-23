#DADOS SEMI ESTRUTURADOS
#SALVAR OS DADOS EM JSON

import pandas as pd

dados_json ={
    "Nome: ": ["Gustavo", "Yasmin", "Maria", "João", "Pedro"],
    "Idade: ": [23,50,26,35,21],
    "Cidade: ": ["São Caetano do Sul", "Saca City", "Diadema", "São Bernardo", "Samto André"]
}

df_json = pd.DataFrame(dados_json)

df_json.to_json("dadosSemi.json", orient="records", lines= 0) #NAS LINES PODE USAR FALSE NO LUGAR DO 0

