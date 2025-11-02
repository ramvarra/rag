import requests
from pprint import pprint

resp = requests.get('https://ipinfo.io')
resp.raise_for_status()
pprint(resp.json(), indent=2)