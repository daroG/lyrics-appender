from ._lyric import Lyric, LyricType


def phrase_to_lyrics(phrase: str) -> list[Lyric]:
    """
    Convert phrase to list of lyrics.

    :param phrase: phrase to convert
    :return: list of lyrics
    """
    lyrics: list[Lyric] = []

    words = phrase.split(' ')
    processed_words: list[str] = []
    i = 0
    while i < len(words):
        word = words[i]
        if word.lower() in {'w', 'z'} and i + 1 < len(words):
            processed_words.append(f'{word} {words[i+1]}')
            i += 2
        else:
            processed_words.append(word)
            i += 1

    for word in processed_words:
        syllables = word.split('-')

        if len(syllables) == 1:
            lyrics.append(Lyric(syllables[0], LyricType.SINGLE))
            continue

        for i, syllable in enumerate(syllables):
            if i == 0:
                lyrics.append(Lyric(syllable, LyricType.BEGIN))
            elif i == len(syllables) - 1:
                lyrics.append(Lyric(syllable, LyricType.END))
            else:
                lyrics.append(Lyric(syllable, LyricType.MIDDLE))

    return lyrics
