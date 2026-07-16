"""Base62 URL shortener with LRU cache, SSRF scheme guard, and click analytics."""
from collections import OrderedDict
import threading
from urllib.parse import urlparse

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


def encode_base62(num: int) -> str:
    if num == 0:
        return ALPHABET[0]
    chars = []
    while num > 0:
        num, rem = divmod(num, 62)
        chars.append(ALPHABET[rem])
    return "".join(reversed(chars))


def validate_url(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError("Invalid or unsafe URL scheme.")
    if parsed.hostname in {"localhost", "127.0.0.1", "0.0.0.0"}:
        raise ValueError("Loopback addresses are blocked for SSRF protection.")
    return url


class URLShortenerService:
    def __init__(self, cache_capacity: int = 1024):
        self._counter = 1000
        self._store: dict[str, str] = {}
        self._clicks: dict[str, int] = {}
        self._cache: OrderedDict[str, str] = OrderedDict()
        self._cap = cache_capacity
        self._lock = threading.Lock()

    def shorten(self, url: str) -> str:
        validate_url(url)
        with self._lock:
            self._counter += 1
            code = encode_base62(self._counter)
            self._store[code] = url
            self._clicks[code] = 0
            return code

    def resolve(self, code: str) -> str | None:
        with self._lock:
            if code in self._cache:
                self._cache.move_to_end(code)
                self._clicks[code] += 1
                return self._cache[code]
            url = self._store.get(code)
            if url is None:
                return None
            self._cache[code] = url
            if len(self._cache) > self._cap:
                self._cache.popitem(last=False)
            self._clicks[code] += 1
            return url
