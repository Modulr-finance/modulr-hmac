import requests
from modulr_hmac.api_auth  import Signature

API_KEY = "<YOUR_API_KEY>"
API_SECRET = "<YOUR_API_SECRET>"

url = f'https://api-sandbox.modulrfinance.com/api-sandbox/customers'


# Set up signature helper
signature = Signature(API_KEY, API_SECRET)

# calculate mhac signature with current date time and random nonce
result = signature.calculate()

# call the api with requireed headers
response = requests.get(url, headers=result.get_http_headers())

if response.status_code != 200:
    print(f'Unsuccessful API call, code: {response.status_code}, body: {response.text}')
else:
    print(response.text)

