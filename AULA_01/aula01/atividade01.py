import pandas as pd

estoque = [
    25, 48, 12, 35, 60,
    18, 42, 15, 75, 30,
    55, 20, 90, 10, 38,
    65, 45, 28, 80, 50,
    32, 70, 15, 95, 40,
    22, 58, 50, 100, 18,
    45, 62, 25, 85, 30,
    55, 12, 75, 42, 68,
    20, 90, 35, 48, 110,
    15, 52, 28, 72, 40
]

serie_estoque = pd.Series(estoque)

print('Quantidade do estoque')
print(serie_estoque)
print('='*40)

print('Quantidade do 8 produto')
print(serie_estoque[9])
print('='*40)

print('Quantidade dos produtos do 20 ao 29')
print(serie_estoque[20: 30])
print('='*40)

print('Quantidade dos produtos 3, 7 e 15')
print(serie_estoque[[3, 7, 15]])
print('='*40)

print('Estoque + 10')
print(serie_estoque + 10)
print('='*40)

print('Saída de mercadorias')
print(serie_estoque - 5)
print('='*40)

print('Estoque em excesso > 50')
print(serie_estoque[serie_estoque > 50])
print('='*40)

print('Estoque = 30')
print(serie_estoque[serie_estoque == 30])
print('='*40)