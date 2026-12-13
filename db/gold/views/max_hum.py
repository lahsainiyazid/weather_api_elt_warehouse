import psycopg 
from db.db_url import db_url 



max_hum_create:str="""
  CREATE OR REPLACE VIEW MAX_H 
  as select max (humidity) as max_humidity from silver.weather;
    """
max_hum_select:str="""
  select max_humidity from MAX_H;
    """

def max_hum(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (max_hum_create,max_hum_select):
                cur.execute(stmt)
            row=cur.fetchone()
            return row[0]



if __name__=="__main__":
    max_h=max_hum()
    print("The max humidity in our database is:")
    print(max_h)
