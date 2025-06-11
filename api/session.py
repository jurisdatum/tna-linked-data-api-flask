
from typing import Optional
from api.api import get, get_json

def make_url(legislature: str, reign: Optional[str], session: str) -> str:
    url = f'/ld/session/{legislature}'
    if reign:
        url += '/' + reign
    url += '/' + session
    print('url', url)
    return url


def fetch(legislature: str, reign: Optional[str], session: str) -> dict:
    url = make_url(legislature, reign, session)
    return get_json(url)


def fetch_raw(legislature: str, reign: Optional[str], session: str, accept: str) -> str:
    url = make_url(legislature, reign, session)
    return get(url, accept).text
