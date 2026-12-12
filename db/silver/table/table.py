import psycopg 
from db.db_url import db_url 


silver_table:str="""
   CREATE TABLE IF NOT EXISTS silver.weather (
   id integer generated always as identity ,
   latitude numeric not null ,
   longitude numeric not null ,
   timezone text not null ,
   observation_time timestamp not null ,
   temperature numeric ,
   humidity numeric,
   wind_speed numeric,
   constraint valid_temperature check (temperature between -50 and 50),
   constraint valid_humidity check (humidity between 0 and 100 ),
   constraint valid_wind_speed check (wind_speed between 0 and 200),
   PRIMARY KEY (id)
   );
    """



def create_silver_table(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute(silver_table)
    print("Successfuly created our table!")
if __name__=="__main__":
    create_silver_table()
