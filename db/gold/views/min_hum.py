import psycopg 
from db.db_url import db_url 



create_min_hum:str="""
  CREATE OR REPLACE VIEW MIN_HUM as 
  select min (humidity) min_hum from silver.weather ;
    """
select_min_hum:str="""
  select min_hum from MIN_HUM;
          """

def min_humidity(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (create_min_hum,select_min_hum):
                cur.execute(stmt)
            row=cur.fetchone()
            return row[0]





if __name__=="__main__":
    min_h=min_humidity()
    print("The minimum humidity of our database is:")
    print(min_h)

