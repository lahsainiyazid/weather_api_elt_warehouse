import psycopg
from db_url import db_url

raw_schema:str="""
 CREATE SCHEMA IF NOT EXISTS bronze;
    """
staging_schema:str="""
  CREATE SCHEMA IF NOT EXISTS silver;
    """
marts_schema:str="""
  CREATE SCHEMA IF NOT EXISTS gold;
    """



def schemas_init(url=db_url):
    with psycopg.connect(url) as conn :
        with conn.cursor() as cur:
            for schema in (raw_schema,staging_schema,marts_schema):
                cur.execute(schema)
    print("Successfuly created bronze,silver,gold schemas!")





if __name__=="__main__":
    schemas_init()
