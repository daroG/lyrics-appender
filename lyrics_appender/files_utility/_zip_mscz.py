import shutil
from pathlib import Path


def unzip_mscz(mscz_path: Path, output_dir: Path) -> Path:
    """
    Unzip mscz file.

    :param mscz_path: mscz file path
    :param output_dir: the dir were the file will be unzipped
    :return: path to the uzipped directory
    """
    shutil.unpack_archive(mscz_path, output_dir, format='zip')
    return output_dir


def zip_folder_to_mscz(folder_path: Path, mscz_path: Path) -> None:
    """
    Zip directory to mscz file.

    :param folder_path: the dir from which files will be zipped
    :param mscz_path: mscz file path
    """
    shutil.make_archive(str(mscz_path.parent / mscz_path.stem), 'zip', str(folder_path))
    Path(str(mscz_path.parent / mscz_path.stem) + '.zip').rename(mscz_path)
