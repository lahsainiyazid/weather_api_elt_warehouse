import psycopg 
from db.db_url import db_url 

silver_schema:str="""
  CREATE SCHEMA IF NOT EXISTS 
  silver;
    """

def create_silver_schema(url=db_url):
    with psycopg.connect(url):
        with conn.cursor() as cur:
            cur.execute(silver_schema)
    print("Successfuly created the silver schema")


if __name__=="__main__":
    create_silver_schema()
