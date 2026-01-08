import requests
import pytest
import allure
import json
from src.helpers_or_modules.wrapper.API_requests_wrapper import get_token_post_request, update_booking_put_request
from src.endpoints.api_constants import API_contants
from src.helpers_or_modules.payload_manager.payload_manager import create_token, put_payload
from src.utils.utils import Utils
from src.helpers_or_modules.verification.common_verification import *


class TestPutUpdateBooking1:


    @pytest.mark.positive
    @allure.title("Positive test case of PUT request")
    @allure.description("Verify that the existing booking updated sucessfully, exists and it gave you status code 200.")
    def test_create_token(self):
        token1 = get_token_post_request(
            url= API_contants().get_token(),
            headers= Utils().common_json_header(),
            payload= create_token()
        )
        token1 = token1.json()["token1"]
        print(token1)
        return token1

# class TestPutUpdateBooking2(TestPutUpdateBooking1):
# class TestPutUpdateBooking2:
#     @pytest.mark.positive
#     def test_update_booking(self):
        # token = TestPutUpdateBooking1().test_create_token()
    response = update_booking_put_request(
        url= API_contants().update_put_patch_delete_booking(bookingID=4),
        # headers= Utils().common_json_header(),
        headers= Utils().common_header_put_patch_delete_cookie_auth("token1"),
        # auth=("admin", "password123"),
        payload= put_payload(),
        in_json = False
         )
    print(response)
        # print(response.json())
        # verify_status_code(response_status_code=response.status_code, expected_code=200)











