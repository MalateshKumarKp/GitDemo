import pytest
from core.driver_factory import get_driver

@pytest.fixture(scope='function')
def driver():
    d = get_driver()
    yield d
    try:
        d.quit()
    except Exception:
        pass
