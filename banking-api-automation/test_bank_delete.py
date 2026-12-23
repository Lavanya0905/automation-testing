import requests

url="http://127.0.0.1:5001/api/beneficiaries/1"

headers={
    "Authorization":"Bearer demo-token-123"
}

response=requests.delete(url,headers=headers)

print(response.status_code)
print(response.text)

if response.status_code==200:
    data=response.json()
    print("Message:",data["message"])
    assert data["message"]=="Beneficiary deleted"
    print("delete benificiary api passed")
else:
    print("delete benificiary api failed")