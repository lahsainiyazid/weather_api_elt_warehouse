import requests 
from datetime import datetime,timedelta
from data.params import params,url 


def fetch(start_date:datetime,end_date:datetime):
    params["start_date"]=start_date.strftime("%Y-%m-%d") 
    params["end_date"]=end_date.strftime("%Y-%m-%d")
    response=requests.get(url,params,timeout=10)
    response.raise_for_status()
    if (response.status_code==200):
        data,last_timestamp=response.json(),response.json()["hourly"]["time"][-1]
        return data,last_timestamp
    else:
        raise Exception(f"Exception:{response.status_code}")

if __name__=="__main__":
    print("Fetching our data:")
    before=datetime.now()-timedelta(days=1)
    now=datetime.now()
    data,last_timestamp=fetch(before,now)
    print("Our data is:")
    print(data)
    print("Our last timestamp is :")
    print(last_timestamp)
