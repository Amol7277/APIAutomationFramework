import json
import requests

# requests.get()
# requests.post()
# requests.patch()
# requests.put()
# requests.delete()

def get_token_post_request(url, headers, payload):
    get_response = requests.post(url=url, headers = headers, data=json.dumps(payload))
    return get_response.json()

def get_request(url, auth):
    get_response = requests.get(url= url, auth = auth)
    return get_response.json()

def get_booking_request(url):
    get_response = requests.get(url= url)
    return get_response.status_code

def create_booking_post_request(url, auth, headers, payload, in_json):
    post_response = requests.post(url=url, auth=auth, headers=headers, data=json.dumps(payload))
    if in_json is True:
        return post_response.json()
    return  post_response

def update_booking_put_request(url, headers, payload, in_json):
    put_response = requests.put(url=url, headers=headers, data=json.dumps(payload))
    if in_json is True:
        return put_response.json()
    return put_response

# def update_booking_put_request(url, headers, payload, auth):
#     put_response = requests.put(url=url, headers=headers, data=json.dumps(payload), auth=auth)
#     # if in_json is True:
#     #     return put_response.json()
#     return put_response

def update_booking_patch_request(url, headers, payload, in_json):
    patch_response = requests.patch(url=url, headers=headers, data=json.dumps(payload))
    if in_json is True:
        return patch_response.json()
    return patch_response

def delete_booking_delete_request(url, headers, payload, in_json):
    delete_response = requests.delete(url=url, headers=headers, data=json.dumps(payload))
    if in_json is True:
        return delete_response.json()
    return delete_response