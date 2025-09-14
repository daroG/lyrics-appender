
from dataclasses import dataclass
from enum import StrEnum


class LyricType(StrEnum):
    SINGLE = 'single'
    BEGIN = 'begin'
    MIDDLE = 'middle'
    END = 'end'

@dataclass
class Lyric:
    value: str
    type: LyricType = LyricType.SINGLE
