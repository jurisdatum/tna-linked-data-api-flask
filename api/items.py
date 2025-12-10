
from typing import Optional, Union
from urllib.parse import urlencode

from api.api import get, get_json

def make_items_url(type, year: Optional[int], sort: Optional[str], page: Optional[Union[int, str]]) -> str:
    url = f'/ld/items/{type}'
    if (year):
        url += '/' + str(year)
    params = {'sort': sort, 'page': page}
    params = {k: v for k, v in params.items() if v is not None}
    if params:
        url += '?' + urlencode(params)
    return url


def fetch_items(type, year, sort: Optional[str], page: Optional[Union[int, str]]) -> dict:
    url = make_items_url(type, year, sort, page)
    return get_json(url)


def fetch_items_format(type, year, sort: Optional[str], page: Optional[Union[int, str]], accept) -> str:
    url = make_items_url(type, year, sort, page)
    return get(url, accept).text