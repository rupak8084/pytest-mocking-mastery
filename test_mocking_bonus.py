import pytest
import os

# Bonus 1
def read_file(filename):
    with open(filename, 'r') as f:
        return f.read()
    
def test_read_file(mocker):
    mock_open = mocker.patch("builtins.open", mocker.mock_open(read_data="Mock Content"))

    result = read_file("fake.txt")

    assert result == "Mock Content"

# Bonus 2
class Database:
    def connect(self):
        return "Real Connection"
    
def app_logic():
    db = Database()
    return db.connect()

def test_class_mock(mocker):
    mock_db = mocker.patch.object(Database, "connect", return_value = "Fake Connection")

    result = app_logic()

    assert result == "Fake Connection"

# Bonus 3
def get_api_key():
    return os.environ.get("API_KEY")

def test_env_var(mocker):
    mock_api = mocker.patch.dict(os.environ, {"API_KEY": "SECRET_123"})

    result = get_api_key()

    assert result == "SECRET_123"