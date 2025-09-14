import uuid
from pathlib import Path
from xml.etree.ElementTree import Element, ParseError

from defusedxml.ElementTree import parse
from loguru import logger

from .phrase_to_lyrics import Lyric, LyricType


def add_lyrics_to_mscx(mscx_path: Path, lyrics: list[Lyric]) -> None:
    """
    Add lyrics to the .mscx file.

    :param mscx_path: path to the file
    :param lyrics: lyrics to add
    """
    try:
        tree = parse(mscx_path)
        root = tree.getroot()

        lyrics_index = 0

        for chord in root.findall('.//Chord'):
            if chord.find('Note') is not None and lyrics_index < len(lyrics):
                lyrics_element = Element('Lyrics')

                eid = Element('eid')
                eid.text = str(uuid.uuid4())

                lyric = lyrics[lyrics_index]
                if isinstance(lyric, str):
                    lyric = Lyric(lyric, LyricType.SINGLE)

                if lyric.type is not LyricType.SINGLE:
                    syllabic = Element('syllabic')
                    syllabic.text = lyric.type.value
                    lyrics_element.append(syllabic)

                text = Element('text')
                text.text = lyric.value

                lyrics_element.append(text)
                lyrics_element.append(eid)

                chord.insert(0, lyrics_element)

                lyrics_index += 1

        tree.write(mscx_path, encoding='utf-8', xml_declaration=True)

    except ParseError:
        logger.exception('Parsing mscx file failed.')
    except Exception:  # noqa: BLE001
        logger.exception('An unexpected error occured.')
