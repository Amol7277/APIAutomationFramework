import requests
import pytest
import allure
import json
from src.helpers_or_modules.wrapper.API_requests_wrapper import get_token_post_request
from src.endpoints.api_constants import API_contants
from src.helpers_or_modules.payload_manager.payload_manager import create_token, put_payload
from src.utils.utils import Utils
from src.helpers_or_modules.verification.common_verification import *


@pytest.fixture(scope="session")
def test_create_token():
    tokenResponse = get_token_post_request(
        url=API_contants().get_token(),
        headers=Utils().common_json_header(),
        payload=create_token(),
    )


