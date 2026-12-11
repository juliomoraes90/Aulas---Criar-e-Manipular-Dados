import pandas as pd
from sqlalchemy import create_engine

host = 'localhost' # 127.0.0.1
user = 'root'
password = ''
database = 'bd_aula14_out2026'

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

# query1 = "SELECT * FROM cadastro_produtos"
# df_produtos = pd.read_sql(query1, engine)
# print(df_produtos)

querynote = "SELECT * FROM cadastro_produtos where `Tipo do Produto` = 'notebook' and `Preço Unitario` > 200 and marca = 'samsung'"
df_produtos = pd.read_sql(querynote, engine)
print(df_produtos)
