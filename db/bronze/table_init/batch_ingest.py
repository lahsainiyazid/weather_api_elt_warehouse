import psycopg
from psycopg.types.json import Jsonb
from datetime import datetime,timedelta
from data.fetch import fetch

from db.db_url import db_url


weather_insert="""
  INSERT INTO bronze.weather
   (source,content)
   values
   ('historic_data',%s);
          """
get_watermark="""
  SELECT id
  from bronze.weather 
  order by id desc 
  limit 1;
          """
watermark_insert="""
  INSERT INTO bronze.watermark 
   (pipeline_name,last_id,last_timestamp)
   values ('historic_data',%s,%s)
   on conflict (pipeline_name)
   do update set last_id=excluded.last_id, 
   last_timestamp=excluded.last_timestamp ;
          """

def ingest_batches(start_date,end_date,url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for i in range (0,1000,100):
                data,last_timestamp=fetch(start_date+timedelta(i),end_date+timedelta(i))
                cur.execute(weather_insert,(Jsonb(data),))
                cur.execute(get_watermark)
                last_id=cur.fetchone()[0]
                cur.execute(watermark_insert,(last_id,last_timestamp))
                print(f"Successfuly ingested batch from :{i}->{i+100}")

if __name__=="__main__":
    start_date=datetime.now()-timedelta(days=1000)
    end_date=datetime.now()-timedelta(days=900)
    ingest_batches(start_date,end_date)
