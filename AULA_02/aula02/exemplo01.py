import pandas as pd

# Recebendo os dados
df_vendas = pd.read_excel('./AULA_02/aula02/vendas_eletronicos.xlsx')
print(df_vendas.head(10))

print('\n\nTotal do Faturamento (R$)')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].sum()}')

print('\n\nMaior Valor de Faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].max()}')

print('\n\nMenor Valor de Faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].min()}')

print('\n\nMédia do Faturamento')
print(f'Valor: R$ {round{df_vendas['Faturamento Total (R$)'].mean(), 2}}')

print('\n\nProdutos com Nível de Satisfação Alto')
print(df_vendas[df_vendas['Satisfacao'] == "ALTO"])