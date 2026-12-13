import psycopg 
from db.db_url import db_url 


min_temp_view:str="""
   CREATE  OR REPLACE VIEW MIN_TEMP as 
   select min (temperature) as min_temp from silver.weather;
   """
min_temp_sel:str="""
  select min_temp from MIN_TEMP;
    """


def min_temp(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (min_temp_view,min_temp_sel):
                cur.execute(stmt)
            row=cur.fetchone()
            return row[0]


if __name__=="__main__":
    min_t=min_temp()
    print("The min temp in our database is:")
    print(min_t)
