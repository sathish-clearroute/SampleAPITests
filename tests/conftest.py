import pytest

def pytest_addoption(parser):
    parser.addoption("--base-url", action="store", help="base url for api tests")
    parser.addini('base_url', help="base url for api tests")

@pytest.fixture
def base_url(request):
    return request.config.getoption("--base-url") or request.config.getini('base_url')