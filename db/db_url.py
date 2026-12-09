from dotnev import load_dotenv,find_dotenv 



_=load_dotenv(find_dotenv())

db_url=os.envget("DB")

if __name__=="__main__":
    print(db_url)
