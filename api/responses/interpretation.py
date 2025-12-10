
from typing import List, Optional, TypedDict

from api.responses.item import Item
from api.responses.value_and_language import ValueAndLanguage

class Interpretation(TypedDict):

    uri: str
    type: List[str]

    languageOfText: str
    languageOfTextIsoCode: str

    shortTitle: Optional[ValueAndLanguage]
    longTitle: Optional[ValueAndLanguage]
    orderTitle: Optional[ValueAndLanguage]
    statuteTitle: Optional[ValueAndLanguage]
    statuteTitleAbbreviated: Optional[ValueAndLanguage]
    alternativeStatuteTitle: Optional[ValueAndLanguage]
    europeanUnionTitle: Optional[ValueAndLanguage]
    subjectDescription: Optional[ValueAndLanguage]

    within: Optional[str]
    contains: Optional[List[str]]

    interpretationOf: Item
