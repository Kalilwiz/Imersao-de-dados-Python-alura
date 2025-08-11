import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

df = pd.read_csv("https://raw.githubusercontent.com/guilhermeonrails/data-jobs/main/salaries.csv")

# print(df.head())

# print(df.info())

# print(df.shape)

# linhas, colunas = df.shape

# print(f"quantidade de linhas: {linhas} \nquantidade de colunas: {colunas}")

# print(df.columns)

# print(df["experience_level"].value_counts())

# print(df["job_title"].value_counts())

# print(df["employment_type"].value_counts())

renomear = {
    "work_year": "ano",
    "experience_level": "senioridade",
    'employment_type': 'contrato', 
    'job_title': 'cargo',
    'salary': 'salario',
    'salary_currency': 'moeda',
    'salary_in_usd': 'usd',
    'employee_residence': 'residencia',
    'remote_ratio': 'remoto',
    'company_location': 'empresa',
    'company_size': 'tamanho_empresa'
} 

df.rename(columns=renomear, inplace=True)
# print(df.columns)

# print("\n")

# print(df["senioridade"].value_counts())

senioridade = {

    'SE': 'Senior',
    'MI': 'Pleno',
    'EN': 'Junior',
    'EX': 'Executivo'

}

df['senioridade'] = df['senioridade'].map(senioridade)

# print(df['senioridade'].value_counts())

# print(df.head())

# print(df.describe(include="object"))



# metodo para exibir a quantidade de nulos por coluna

# print(df.isnull().sum())

# print("aqui")

#   metodo para exibir todos os valores unicos da coluna
# print(df['ano'].unique())

#   serve para procurar quais os valores nullos usando isnull e exibilos com a função any e mostrando em qual direção procurar usando o metodo axis
# print(df[df.isnull().any(axis=1)])

#   metodo para remover todos os valores nulos
df_limpo = df.dropna()

# print(df_limpo.isnull().sum())

#   metodo para exibir o dataframe por completo

# print(df_limpo.head())

#   altera o tipo do dado de um campo

df_limpo = df_limpo.assign(ano = df_limpo['ano'].astype("int64"))

# print(df_limpo.head())

# df_limpo['senioridade'].value_counts().plot(kind='bar', title='Distribuição senioridade')

# plt.show()

# sns.barplot(data= df_limpo, x='senioridade', y='usd')

# ordem = df_limpo.groupby('senioridade')['usd'].mean().sort_values(ascending= True).index

# plt.figure(figsize=(8,5))
# sns.barplot(data= df_limpo, x="senioridade", y="usd", order= ordem)
# plt.title("salario medio por senioridade")
# plt.xlabel("nivel de senioridade")
# plt.ylabel("salario medio anual (USD)")

# plt.show()

# plt.figure(figsize=(8,4))
# sns.histplot(df_limpo['usd'], bins= 75, kde= True)
# plt.title("Distribuiçoes de salarios anuais")
# plt.xlabel("salarios")
# plt.ylabel("frequencia")

# plt.show()

# plt.figure(figsize=(8,5))
# sns.boxplot(x=df_limpo['usd'])
# plt.title("salario")
# plt.xlabel("salario em usd")
# plt.show()

# ordem_senioridade = ['Junior', 'Pleno', 'Senior', 'Executivo']

# plt.figure(figsize=(8,5))
# sns.boxplot(x='senioridade', y='usd', data=df_limpo, order= ordem_senioridade, palette='Set2', hue='senioridade')
# plt.title("salario por senioridade")
# plt.xlabel('senioridade')
# plt.ylabel('salario')
# plt.show()

# media_senioridade = df_limpo.groupby('senioridade')['usd'].mean().sort_values(ascending=False).reset_index()

# fig = px.bar(media_senioridade, x= 'senioridade', y='usd', title='media salarial', labels={'senioridade': 'nivel senioridade', 'usd': 'media salarial anual'})

# fig.show()

contagem_remoto = df_limpo['remoto'].value_counts().reset_index()
contagem_remoto.columms = ['remoto', 'count']

fig = px.pie(contagem_remoto,
             names='remoto',
             values='count',
             title='proporção trabalho remoto',
             hole= 0.5
             )
fig.show()


