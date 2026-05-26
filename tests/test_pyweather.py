import pyweather


def test_version() -> None:
    assert isinstance(pyweather.__version__, str)
    assert pyweather.__version__ != ""
