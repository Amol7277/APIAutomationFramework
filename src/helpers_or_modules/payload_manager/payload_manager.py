def create_token():
    payload = {
        "username": "admin",
        "password": "password123"
    }
    return payload

def post_payload():
    payload = {
        "firstname": "Jim",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2018-01-01",
            "checkout": "2019-01-01"
        },
        "additionalneeds": "Breakfast"
    }
    return payload

def put_payload():
    payload = {
        "firstname": "Amol",
        "lastname": "Brown",
        "totalprice": 120,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2018-01-01",
            "checkout": "2019-01-01"
        },
        "additionalneeds": "Breakfast"
    }
    return payload

def patch_payload():
    payload = {
        "firstname": "James",
        "lastname": "Brown"
    }
    return payload
