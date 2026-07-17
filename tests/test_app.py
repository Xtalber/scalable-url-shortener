"""Unit tests for Scalable URL Shortener."""
import pytest
from src.shortener import URLShortenerService


def test_shorten_and_resolve():
    svc = URLShortenerService()
    code = svc.shorten("https://github.com/Xtalber")
    assert svc.resolve(code) == "https://github.com/Xtalber"
    assert svc._clicks[code] == 1


def test_ssrf_guard():
    svc = URLShortenerService()
    with pytest.raises(ValueError):
        svc.shorten("http://127.0.0.1:8000/admin")
