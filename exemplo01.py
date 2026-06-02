from sqlalchemy import create_engine
# necessariopara trabalhar com .env
from dotenv import load_dotenv
import pandas as pd
import os

load_dotenv()

host = os.getenv ('DB_HOST')
user = os.getenv('DB_USER')
password =os.getenv('DB_ASSWORD')
database = os.getenv('DB_DATABASE')

engine = create_engine(
 f'mysql+pymysql://{user}:{password}@{host}/{database}'
)
 # CONECTANDO O BANCO
try:
    df_clientes = pd.read_sql('tb_clientes', engine)
    df_itens = pd.read_sql('tb_itens', engine)
    df_pedidos = pd.read_sql('tb_pedidos', engine)
    df_produtos = pd.read_sql('tb_produtos', engine)


except Exception as e:
    print(f'Falha na conexão{e}')

# JUNTANDO OS DATAFRAMES 
    
try:
    df_merge1 = pd.merge(df_clientes,df_pedidos, on='codigo_cliente')
    df_merge2 = pd.merge(df_merge1, df_itens, on='codigo_pedido')
    df_merge3= pd.merge(df_merge2,df_produtos, on='codigo_produto')
    # print(df_merge3)
    
    filtro = (
        (df_merge3['cidade'] == 'Sao Paulo')
    )

    df_sp = df_merge3[filtro]
    
    print(df_sp[[
         'nome','sobrenome','cidade',
         'codigo_pedido',
         'data_pedido',
         'produto',
         'valor'

     ]]
    )

       
except Exception as e:
    print(f'Falha na conexão{e}')
