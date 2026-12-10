import pytest

from providers.bloomberg_provider import fetch_raw_bloomberg_history


def test_fetch_raw_bloomberg_history_unknown_identifier_raises():
    with pytest.raises(ValueError):
        fetch_raw_bloomberg_history("UNKNOWN Index")
