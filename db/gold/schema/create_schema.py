import psycopg 
from db.db_url import db_url 



create_schema:str="""
   CREATE SCHEMA IF NOT EXISTS 
   gold;
    """

def create_gold_schema(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute(create_schema)
    print("We just created our gold schema")



if __name__=="__main__":
    create_gold_schema()
