import copy
import pytest
from src import app as app_module


@pytest.fixture
def reset_state():
    """Save a deep copy of the in-memory activities and restore after the test.

    This fixture should be used by tests that mutate `src.app.activities` to
    ensure isolation between tests.
    """
    original = copy.deepcopy(app_module.activities)
    try:
        yield
    finally:
        app_module.activities.clear()
        app_module.activities.update(original)
