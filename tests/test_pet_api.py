import pytest
from schemas.pet_schema import PetSchema
from utils.api_utils import send_request

def test_find_pets_by_status(base_url):
    url = f"{base_url}/pet/findByStatus"
    headers = {"accept": "application/json"}
    params = {"status": "available"}
    
    response = send_request('GET', url, headers=headers, params=params)
    
    assert response.status_code == 200
    
    pets = [PetSchema(**pet) for pet in response.json()]
    
    for pet in pets:
        assert pet.status == "available"
