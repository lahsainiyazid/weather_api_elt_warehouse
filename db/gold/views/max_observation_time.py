import psycopg 
from db.db_url import db_url 


create_max_time:str="""
   CREATE OR REPLACE VIEW MAX_T 
   as select max(observation_time) as max_t from silver.weather;
          """

select_max_time:str="""
 SELECT max_t from MAX_T;
          """

def max_observation_time(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (create_max_time,select_max_time):
                cur.execute(stmt)
            row=cur.fetchone()
            return row[0]





if __name__=="__main__":
    max_time=max_observation_time()
    print("Our max observation time in the database is :")
    print(max_time)
