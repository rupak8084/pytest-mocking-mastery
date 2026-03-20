import pytest
import requests

# Level 1
def get_user_from_db(user_id):
    pass

def test_get_user(mocker):
    mock_db = mocker.patch("test_mocking.get_user_from_db")
    mock_db.return_value = {"id": 1, "name": "Mock User"}

    result = get_user_from_db(1)
    assert result["name"] == "Mock User"

# Level 2
def fetch_data(url):
    r = requests.get(url)
    return r.json()

def test_api_call(mocker):
    mock_get = mocker.patch("requests.get")
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {"data": "success"}

    result = fetch_data("https://fake-url.com")

    assert result["data"] == "success"
    mock_get.assert_called_once_with("https://fake-url.com")

# Level 3
def payment_gateway():
    pass

def process_payment():

    payment_gateway()
    return "Payment Success"

def test_payment_fails(mocker):
    mock_getway = mocker.patch("test_mocking.payment_gateway")
    mock_getway.side_effect = TimeoutError

    with pytest.raises(TimeoutError): process_payment()

# Level 4
def send_email(to, body):
    pass

def test_email_sent(mocker):
    mock_email = mocker.patch("test_mocking.send_email")

    send_email("boss@company.com", "Iquit")

    mock_email.assert_called_once_with("boss@company.com", "Iquit")