import pytest
from data.user_data import CREATE_USER_PAYLOAD
from schemas.user_schema import UserResponse
from utils.api_utils import send_request

def test_create_user(base_url):
    url = f"{base_url}/user"
    headers = {
        "accept": "application/json",
        "Content-Type": "application/json"
    }
    
    # Validate request payload
    payload_dict = CREATE_USER_PAYLOAD.to_dict()
    
    response = send_request('POST', url, data=payload_dict, headers=headers)
    
    assert response.status_code == 200
    
    response_data = UserResponse(**response.json())
    print(response_data)
    assert response_data.code == 200
    assert response_data.type == "unknown"
    assert response_data.message.isdigit()
