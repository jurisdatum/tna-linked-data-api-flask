
from api.api import get, get_json

def make_url(id: str) -> str:
    return '/ld/monarch/' + id


def fetch(id: str) -> dict:
    url = make_url(id)
    return get_json(url)


def fetch_raw(id: str, accept: str) -> str:
    url = make_url(id)
    return get(url, accept).text
