import requests

url = "http://127.0.0.1:5001/api/beneficiaries"

headers = {
    "Authorization": "Bearer demo-token-123"
}

data={
    "account_number":"102",
    "name":"lavanya"
}
response=requests.post(url,headers=headers,json=data)


print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code==201:
    data1=response.json()
    print("userid:",data1["account_number"])
    print("username:",data1["name"])

    assert data["account_number"]=="102"
    assert data["name"]=="lavanya"

    print("api test passes")
else:
    print("api test failed")




    