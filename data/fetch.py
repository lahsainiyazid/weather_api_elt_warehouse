import requests 
from params import params,url 


def fetch():
    response=requests.get(url,params,timeout=10)
    response.raise_for_status()
    if (response.status_code==200):
        return response.json()
    else:
        raise Exception(f"Exception:{response.status_code}")

if __name__=="__main__":
    print("Fetching our data:")
    response=fetch()
    print("Our response is:")
    print(response)
