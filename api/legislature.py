
from api.api import get, get_json

def make_url(name: str) -> str:
    return '/ld/legislature/' + name


def fetch(name: str) -> dict:
    url = make_url(name)
    return get_json(url)


def fetch_raw(name: str, accept: str) -> str:
    url = make_url(name)
    return get(url, accept).text
