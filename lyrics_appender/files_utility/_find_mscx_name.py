from pathlib import Path

from defusedxml.ElementTree import parse


def find_mscx_filename(container_path: Path) -> str | None:
    """
    Find mscx filename from container.xml file.

    :container_path: container.xml file path
    :return: found filename or None if the file reference not found
    """
    tree = parse(container_path)
    root = tree.getroot()

    for rootfile in root.findall('.//rootfile'):
        full_path = rootfile.get('full-path')
        if full_path and full_path.endswith('.mscx'):
            return full_path
    return None
