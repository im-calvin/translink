import requests
import os

TRANSLINK_URL = "https://gtfsapi.translink.ca/v3"
POSITION_SUFFIX = "gtfsposition"
API_KEY = os.getenv('TRANSLINK_API_KEY')

URL = f'{TRANSLINK_URL}/{POSITION_SUFFIX}?apiKey={API_KEY}'

response = requests.get(URL)

print(response.json())