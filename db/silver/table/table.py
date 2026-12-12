import psycopg 
from db.db_url import db_url 



create_silver_table:str="""
   CREATE TABLE IF NOT EXISTS silver.weather
   longitude numeric not null ,
   latitude numeric not null ,

    """



def create_silver_table(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute(create_silver_table)
    print("Successfuly created our silver table")





if __name__=="__main__":
    create_silver_table()
