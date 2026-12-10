import requests 
from datetime import datetime,timedelta
from params import params,url 


def fetch(start_date:datetime,end_date:datetime):
    params["start_date"]=start_date.strftime("%Y-%m-%d") 
    params["end_date"]=end_date.strftime("%Y-%m-%d")
    response=requests.get(url,params,timeout=10)
    response.raise_for_status()
    if (response.status_code==200):
        return response.json()
    else:
        raise Exception(f"Exception:{response.status_code}")

if __name__=="__main__":
    print("Fetching our data:")
    before=datetime.now()-timedelta(days=90)
    now=datetime.now()
    response=fetch(before,now)
    print("Our response is:")
    print(response)
