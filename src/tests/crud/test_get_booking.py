import pytest
import allure
import requests
from src.helpers_or_modules.wrapper.API_requests_wrapper import get_booking_request
from src.endpoints.api_constants import API_contants
from src.helpers_or_modules.verification.common_verification import verify_status_code


class TestGETBooking:
    @pytest.mark.positive
    @allure.title(
        "Verify that the existing booking, which is booking number 1, exists and it gave you status code 200.")
    @allure.description("")
    def test_verify_existing_booking_bid_01(self):
        response = get_booking_request(
            url=API_contants().get_booking(bookingID=3)
        )
        verify_status_code(response_status_code= response, expected_code=200)
        print(response)

    @pytest.mark.negative
    @allure.title("Negative Test case 01")
    @allure.description("Verify that the booking ID does not exist and it will give you an error.")
    def test_verify_invalid_booking_not_exist_TC01(self):
        response = get_booking_request(
            url=API_contants().get_booking(bookingID=-5)
        )
        verify_status_code(response_status_code=response, expected_code=404)
        print(response)

    @pytest.mark.negative
    @allure.title("Negative Test case 02")
    @allure.description("Verify that the booking ID does not exist and it will give you an error.")
    def test_verify_invalid_booking_not_exist_TC02(self):
        response = get_booking_request(
            url=API_contants().get_booking(bookingID="ABC")
        )
        verify_status_code(response_status_code=response, expected_code=404)
        print(response)
