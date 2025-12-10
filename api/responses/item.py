
from typing import List, NotRequired, Optional, TypedDict

from api.responses.value_and_language import ValueAndLanguage

class Item(TypedDict):

    uri: str
    type: List[str]

    year: int
    calendarYear: str
    session: NotRequired[str]
    number: int
    title: List[ValueAndLanguage]

    citation: List[ValueAndLanguage]
    fullCitation: List[ValueAndLanguage]
    commentaryCitation: List[ValueAndLanguage]

    originalLanguageOfText: List[str]
    originalLanguageOfTextIsoCode: List[str]

    within: Optional[str]
    contains: Optional[List[str]]

    interpretation: List[str]


class Meta:
    type: str
    year: Optional[int]
    page: int
    pageSize: int


class PageOfItems(TypedDict):
    meta: Meta
    items: List[Item]