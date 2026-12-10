import psycopg 
from db.db_url import db_url 
from data import fetch 


table_data_init:str="""
 INSERT INTO TABLE bronze.weather (source,timestamp,content)
 values ('historic_api',%s,%s)
    """


def ingest_first_data(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            json=fetch()
            cur.execute()


if __name__=="__main__":
    
