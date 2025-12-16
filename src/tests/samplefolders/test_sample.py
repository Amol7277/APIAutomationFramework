import pytest
import allure

@allure.title("Verify pass test case")
def test_verify_pass():
    assert True == True


@allure.title("Verify Fail test case")
def test_verify_fail():
    assert True == False