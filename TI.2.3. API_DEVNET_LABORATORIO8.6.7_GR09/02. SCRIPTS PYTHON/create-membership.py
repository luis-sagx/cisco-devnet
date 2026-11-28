import requests
import json

access_token = 'M2UwMDQ1MTctMDE5Yi00ODAwLWE3MjMtZGM2NWI0MzFkYTZkMjc3ZGM4MDAtOWFj_P0A1_45ca5306-a5a7-47ba-9b84-75b7d045a92b'
room_id = 'Y2lzY29zcGFyazovL3VybjpURUFNOnVzLXdlc3QtMl9yL1JPT00vNDU4NmM2YjAtZWFjYS0xMWYxLTg1NDUtZDNiZmI2Y2IzZjk1'
person_email = 'jeffersonyepez621@gmail.com'
url = 'https://webexapis.com/v1/memberships'
headers = {
    'Authorization': 'Bearer {}'.format(access_token),
    'Content-Type': 'application/json'
}
params = {'roomId': room_id, 'personEmail': person_email}
res = requests.post(url, headers=headers, json=params)
print (res.json ()) 