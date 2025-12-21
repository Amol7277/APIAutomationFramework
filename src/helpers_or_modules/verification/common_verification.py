

def verify_status_code(response_status_code, expected_code):
    assert response_status_code == expected_code, "Status code is not expected"

# def status_code(status_code, expected_code):
#     assert status_code == expected_code, "Status code is not expected"
def verify_response_key(key, expected_data):
    assert key == expected_data
def verify_json_key_for_not_null(response_key):
    assert response_key > 0, "Key is null or invalid"
    assert response_key != 0, "Failed - Key is non Empty" + response_key

def verify_json_key_for_not_null_token(key):
    assert key != 0, "Failed - Key is non Empty" + key

def verify_response_delete(response):
    assert "Created" in response
