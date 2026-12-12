import psycopg 
from db.db_url import db_url 




test_query="""
  select b.content->>'longitude',
  b.content->>'latitude',
  b.content->>'timezone',
  b.content->'hourly'->'time'->>0,
  b.content->'hourly'->'temperature_2m'->>0
  from bronze.weather as b 
  limit 1;
    """

def test_table(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute(test_query)
            row=cur.fetchall()
            return row



if __name__=="__main__":
    print(test_table())

