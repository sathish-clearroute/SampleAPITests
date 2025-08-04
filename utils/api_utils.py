import requests
from dataclasses import is_dataclass, asdict

def send_request(method, url, data=None, headers=None, auth=None, params=None):
    """
    Sends an API request.

    Args:
        method (str): The HTTP method (e.g., 'GET', 'POST').
        url (str): The request URL.
        data (object, optional): The request payload. If it's a dataclass, it will be converted to a dict.
        headers (dict, optional): The request headers.
        auth (tuple, optional): The authentication credentials.

    Returns:
        requests.Response: The response object.
    """
    if data and is_dataclass(data):
        payload = asdict(data)
    else:
        payload = data

    response = requests.request(method, url, json=payload, headers=headers, auth=auth)
    response.raise_for_status()  # Raise an exception for bad status codes
    return response