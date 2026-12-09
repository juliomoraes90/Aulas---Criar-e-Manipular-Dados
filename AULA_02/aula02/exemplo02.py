import pandas as pd
import numpy as np


#  Produto  Preco de Compra (R$)  Imposto (%)  Frete (R$)  Taxa Operacional (R$)
# Obtive os dados / Printei os dados para conferir se está funcionando
df_planilha_de_custos = pd.read_csv('./AULA_02/aula02/planilha_de_custos.csv')
print(df_planilha_de_custos.head(2))

# Preparando os dados
df_planilha_de_custos['Custo Total (R$)'] = (
    (df_planilha_de_custos['Preco de Compra (R$)'] + df_planilha_de_custos['Preco de Compra (R$)'] *
     df_planilha_de_custos['Imposto (%)'] / 100) + df_planilha_de_custos['Frete (R$)'] +
     df_planilha_de_custos['Taxa Operacional (R$)']
)

print('=' * 40)
print('\n\nExibindo os Custos dos Produtos\n')
print(df_planilha_de_custos[['Produto' , 'Custo Total (R$)']])

# Numpy
# Biblioteca p/ trabalhar com calculos no python

# Array Numpy - Ganho de performance
array_custo_total = np.array(df_planilha_de_custos['Custo Total (R$)'])

media = np.mean(array_custo_total)
mediana = np.median(array_custo_total) # Valor central dos custos = mediana

print(f'Média: R$ {media:.2f}')
print(f'Mediana: R$ {mediana:.2f}')

# Medidas de Posição
# Quartis - Obtendo os Quartis
q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print(f'\n\nQuartis: ')
print(f'Q1: {q1:.2f}')
print(f'Q2: {q2:.2f}')
print(f'Q3: {q3:.2f}')

print('\n\nProdutos com mais custos')
print(df_planilha_de_custos[df_planilha_de_custos['Custo Total (R$)'] > q3])

print('\n\nProdutos com menores custos')
print(df_planilha_de_custos[df_planilha_de_custos['Custo Total (R$)'] < q1])