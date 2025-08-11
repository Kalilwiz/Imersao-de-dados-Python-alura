import pandas as pd
import numpy as np


df_salarios = pd.DataFrame({

    'nome': ['leo', 'bruno', 'matheus', 'junior', 'pedro'],
    'salario': [4000, np.nan, 5000, np.nan, 6000],
    'cidade': ['São Paulo', np.nan, 'rio de janeiro', np.nan, "bahia"]
})
    
#   cria uma nova coluna no dataframe e verifica na coluna salario os valores que forem nulos e subistitui eles pela media de salario com apenas 2 casas

df_salarios['salario_media'] = df_salarios['salario'].fillna(df_salarios['salario'].mean().round(2))

#   corrige a coluna cidade, verificando os valores nulos usando a função fillna e substitui os nullos por um valor fixo

df_salarios['cidade'] = df_salarios['salario'].fillna("não informado")

print(df_salarios)

df_clima = pd.DataFrame({
    'dia': ['segunda', 'terca', 'quarta', 'quinta', 'sexta', 'sabado', 'domingo'], 
    'temperatura': [13, np.nan, 14.5, 16, np.nan, 35, np.nan]
})

#   exemplo de como criar uma coluna nova no dataframe e adicionar as mudanças do valor nulo
df_clima['temperatura_media'] = df_clima['temperatura'].fillna(df_clima['temperatura'].mean().round(2))

#   exemplo de como arrumar a coluna em si, sem criar uma nova

# df_clima['temperatura'] = df_clima['temperatura'].fillna(df_clima['temperatura'].mean().round(2))


df_clima['sub_Ffill'] = df_clima['temperatura'].ffill()


print(df_clima)