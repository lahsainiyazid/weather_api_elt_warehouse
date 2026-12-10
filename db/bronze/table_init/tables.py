import psycopg 
from db.db_url import db_url


weather:str="""
  CREATE TABLE IF NOT EXISTS bronze.weather (id INTEGER GENERATED ALWAYS AS IDENTITY primary key,
  source text ,
  content jsonb,
  ingested_at timestamp default now())
    """
watermark:str="""
  CREATE TABLE IF NOT EXISTS bronze.watermark(
  pipeline_name text primary key, 
  last_id integer not null ,
  last_timestamp timestamp not null,
  processed_at timestamp not null DEFAULT now()) ;
  ALTER TABLE bronze.watermark 
  add constraint time 
  check (processed_at>=last_timestamp);
    """


def create_tables(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur :
            for stmt in (weather,watermark):
                cur.execute(stmt)
    print("Successfuly created our tables")

if __name__=="__main__":
    create_tables()
