import psycopg 
from db.db_url import db_url 



max_temp_view:str="""
 CREATE VIEW MAX_TEMP as 
 select max (temperature) as max_temperature from silver.weather;
"""
max_temp_sel:str="""
 select max_temperature from MAX_TEMP;
          """


def max_temp(url=db_url):
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            for stmt in (max_temp_view,max_temp_sel):
                cur.execute(stmt)
            row=cur.fetchone()
            return row[0]



if __name__=="__main__":
    max_t=max_temp()
    print("The max temperature in the database is:")
    print(max_t)
