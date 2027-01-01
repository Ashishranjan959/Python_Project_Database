from sqlalchemy import create_engine
import pandas as pd
from urllib.parse import quote_plus
host="127.0.0.1"
port=3306
user="root"
password='Ashish@123'
password=quote_plus(password)
database='Python_mysql'

engine=create_engine("mysql+pymysql://{0}:{1}@{2}:{3}/{4}".format(user,password,host,port,database))
def insert_data():
    df=pd.read_csv("india_automobile_registrations_500mb.csv")
    df.to_sql('india_automobile_registrations',con=engine,if_exists='replace')


def read_from_sql():
    df_from_db=pd.read_sql("select * from india_automobile_registrations limit 10;",con=engine)
    print(df_from_db)

# insert_data()
# read_from_sql()

def insert_using_chunk_size():
    chunk_size=1000
    for chunk in pd.read_csv("india_automobile_registrations_500mb.csv",chunksize=chunk_size):
        chunk.to_sql('india_automobile_registrations',con=engine,if_exists='replace')

insert_using_chunk_size()
read_from_sql()