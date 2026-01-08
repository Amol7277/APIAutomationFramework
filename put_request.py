import requests


urlToken = "https://restful-booker.herokuapp.com/auth"

tokenheaders = {
            "Content-Type" : "application/json"
}

tokenPayload = {
    "username" : "admin",
    "password" : "password123"
}

print("Before Update")
response = requests.post(url=urlToken, headers = tokenheaders, json= tokenPayload)
token= response.json()
print(token)

print("After Update")

putUrl = "https://restful-booker.herokuapp.com/booking/5"

headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Cookie': 'token=' + str(response.json()["token"])
}

put_payload = {
    "firstname" : "Amol",
    "lastname" : "Brown",
    "totalprice" : 111,
    "depositpaid" : True,
    "bookingdates" : {
        "checkin" : "2018-01-01",
        "checkout" : "2019-01-01"
    },
    "additionalneeds" : "Breakfast"
}

put_response = requests.put(url=putUrl,headers = headers, json= put_payload)
print(put_response.json())
