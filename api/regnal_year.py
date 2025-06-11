
from api.api import get, get_json

def make_url(reign: str, year: str) -> str:
    return f'/ld/regnal/{reign}/{year}'


def fetch(reign: str, year: str) -> dict:
    url = make_url(reign, year)
    return get_json(url)


def fetch_raw(reign: str, year: str, accept: str) -> str:
    url = make_url(reign, year)
    return get(url, accept).text
