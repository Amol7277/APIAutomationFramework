import pytest
import allure
import requests
from src.helpers_or_modules.wrapper.API_requests_wrapper import create_booking_post_request
from src.endpoints.api_constants import API_contants
from src.utils.utils import Utils
from src.helpers_or_modules.payload_manager.payload_manager import post_payload
from src.helpers_or_modules.verification.common_verification import *


class Test_create_booking_testcases:

    # @pytest.mark.positive
    @allure.title("Create booking Positive Test case")
    def test_create_booking_TC1(self):
        response = create_booking_post_request(
            url=API_contants().create_booking(),
            auth=None,
            headers=Utils().common_json_header(),
            payload=post_payload(),
            in_json=False
        )
        verify_status_code(response_status_code=response.status_code, expected_code=200)
        verify_status_code(response_status_code=response.status_code, expected_code=200)
        verify_json_key_for_not_null(response_key=response.json()["bookingid"])
        # verify_response_key(key=response["ok"])


    # @pytest.mark.Negative
    @allure.title("Create booking Negative Test case")
    def test_create_booking_TC2(self):
        response = create_booking_post_request(
            url=API_contants().create_booking(),
            auth=None,
            headers=Utils().common_json_header(),
            payload={},
            in_json=False
        )
        verify_status_code(response_status_code=response.status_code, expected_code=500)
        # verify_json_key_for_not_null(response_key=response.json()["bookingid"])

    # @pytest.mark.Negative
    @allure.title("Create booking Negative Test case")
    def test_create_booking_TC3(self):
        response = create_booking_post_request(
            url=API_contants().create_booking(),
            auth=None,
            headers=Utils().common_json_header(),
            payload={"firstname":"Amol"},
            in_json=False
        )
        verify_status_code(response_status_code=response.status_code, expected_code=500)
        # verify_json_key_for_not_null(response_key=response.json()["bookingid"])