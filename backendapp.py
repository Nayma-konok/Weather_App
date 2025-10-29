import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY=os.getenv("api_key")

def get_data(place,forcast_days=None):
    URL=f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
    response=requests.get(URL)
    data=response.json()
    filtered_data=data["list"]
    number_values=8*forcast_days
    filtered_data=filtered_data[:number_values]  
    return filtered_data

if __name__=="__main__":
    print(get_data(place="Paris",forcast_days=3))
