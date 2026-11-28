import requests
import json
import time

access_token = 'M2UwMDQ1MTctMDE5Yi00ODAwLWE3MjMtZGM2NWI0MzFkYTZkMjc3ZGM4MDAtOWFj_P0A1_45ca5306-a5a7-47ba-9b84-75b7d045a92b'
url = 'https://webexapis.com/v1/people/me'
headers = {
    'Authorization': 'Bearer {}'.format(access_token)
}
res = requests.get(url, headers=headers)
print(json.dumps(res.json(), indent=4))
