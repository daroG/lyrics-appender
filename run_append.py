import shutil
from pathlib import Path

from lyrics_appender.add_lyrics_to_mscx import add_lyrics_to_mscx
from lyrics_appender.files_utility import (
    find_mscx_filename,
    unzip_mscz,
    update_container_xml,
    zip_folder_to_mscz,
)
from lyrics_appender.phrase_to_lyrics import Lyric, phrase_to_lyrics


def run(original_mscz_path: str, lyrics_to_add: list[Lyric]) -> None:
    """
    Run script.

    :param original_mscz_path: original MuseScore path
    :param lyrics_to_add: lyrics that will be appended to the MuseScore file
    """
    original_mscz = Path(original_mscz_path)
    temp_dir = Path('temp_musescore')

    if not original_mscz.is_file():
        return

    try:
        temp_dir.mkdir(exist_ok=True)

        unzip_mscz(original_mscz, temp_dir)

        container_xml_path = temp_dir / 'META-INF' / 'container.xml'
        original_mscx_name = find_mscx_filename(container_xml_path)

        if not original_mscx_name:
            return

        original_mscx_path = temp_dir / original_mscx_name

        add_lyrics_to_mscx(original_mscx_path, lyrics_to_add)

        new_mscx_name = original_mscz.stem + '_mod.mscx'
        new_mscx_path = temp_dir / new_mscx_name
        update_container_xml(container_xml_path, original_mscx_name, new_mscx_name)
        original_mscx_path.rename(new_mscx_path)

        output_mscz = Path(original_mscz.stem + '_mod.mscz')
        zip_folder_to_mscz(temp_dir, output_mscz)

    finally:
        if temp_dir.exists():
            shutil.rmtree(temp_dir)


def main() -> None:
    """
    Run main function.
    """
    lyrics_to_add = phrase_to_lyrics('Bied-ro-necz-ko leć do w nie-ba.')
    run(Path('test.mscz'), lyrics_to_add)


if __name__ == '__main__':
    main()
