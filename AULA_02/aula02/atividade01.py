import pandas as pd

df_vendasroupas = pd.read_excel('./AULA_02/aula02/vendas_roupas.xlsx')

print(df_vendasroupas.head(1))

print('Unidades Vendidas')
print(f'Qtd: {df_vendasroupas['Unidades Vendidas'].sum()}')

print('\n\nMedia dos preços')
print(f'Qtd: {df_vendasroupas['Preco por Unidade (R$)'].mean()}')

print('\n\nMaior e menor fatura')
print(f'Maior valor da fatura: {df_vendasroupas['Faturamento Total (R$)'].max()}')
print(f'Menor valor da fatura: {df_vendasroupas['Faturamento Total (R$)'].min()}')

print('\n\nProdutos com Nível de Satisfação Baixo')
print(df_vendasroupas[df_vendasroupas['Satisfacao'] == "BAIXO"])

faturamento_media = df_vendasroupas['Faturamento Total (R$)'].mean()
print('\n\nProdutos com Faturamento Alto')
print(df_vendasroupas[df_vendasroupas['Faturamento Total (R$)'] > faturamento_media])