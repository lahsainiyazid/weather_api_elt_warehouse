import psycopg 
from db.db_url import db_url 

insert:str="""
  INSERT INTO silver.weather 
   (latitude ,
   longitude ,
   timezone ,
   observation_time,
   temperature,
   humidity,
   wind_speed)
   select 
   (b.content->>'latitude')::numeric,
   (b.content->>'longitude')::numeric,
   b.content->>'timezone',
   (b.content->'hourly'->'time'->>gs.i)::timestamp,
   (b.content->'hourly'->'temperature_2m'->>gs.i)::numeric,
   (b.content->'hourly'->'relative_humidity_2m'->>gs.i)::numeric,
   (b.content->'hourly'->'wind_speed_10m'->>gs.i)::numeric
   from bronze.weather as b
   CROSS JOIN lateral generate_series (0,jsonb_array_length(b.content->'hourly'->'time')-1) as gs(i)
    """




def insert_into_silver(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute(insert)
    print("Succesfuly inserted into our silver table!")



if __name__=="__main__":
    insert_into_silver()
