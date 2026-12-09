import pandas as pd
#pip install openpyxl  >>> para arquivos do excel xlsx

# df = dataframe = tabela com mais de 1 coluna e linha
# o terminal vai dizer onde estamos na estrutura de pastas

df_vendas = pd.read_excel('AULA_01/aula01/vendas_eletronicos.xlsx')
print(df_vendas.head(10))

print('\nMaior Faturamento total')
print(df_vendas['Faturamento Total (R$)'].max())

print('\nMenor Faturamento total')
print(df_vendas['Faturamento Total (R$)'].min())

print('\nMedia Faturamento total')
print(df_vendas['Faturamento Total (R$)'].mean())
print(df_vendas['Faturamento Total (R$)'].mean())

print('\nTotal geral de faturamento')
print(df_vendas['Faturamento Total (R$)'].sum())

print('\nProdutos c/ Faturamento acima da media')
print(df_vendas['Faturamento Total (R$)'].sum())