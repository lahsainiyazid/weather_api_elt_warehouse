import psycopg 
from db.db_url import db_url 




create_min_obs_time:str="""
  CREATE OR REPLACE VIEW MIN_TIME  
  as 
  select min(observation_time) as min_obs_time from silver.weather ;
    """
select_min_obs_time:str="""
  select min_obs_time from MIN_TIME;
    """


def min_observation_time(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (create_min_obs_time,select_min_obs_time):
                cur.execute(stmt)
            row=cur.fetchone()
            return row[0]







if __name__=="__main__":
    min_time=min_observation_time()
    print("Our first time in the database is :")
    print(min_time)
    
