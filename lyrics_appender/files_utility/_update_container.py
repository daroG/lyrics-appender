from pathlib import Path

from defusedxml.ElementTree import parse


def update_container_xml(container_path: Path, old_name: str, new_name: str) -> None:
    """
    Update .mscx file reference in the container.xml.

    :param container_path: container.xml file path
    :param old_name: old mscx file name
    :param new_name: mscx file name to update with
    """
    tree = parse(container_path)
    root = tree.getroot()

    for rootfile in root.findall('.//rootfile'):
        full_path = rootfile.get('full-path')
        if full_path == old_name:
            rootfile.set('full-path', new_name)

    tree.write(container_path, encoding='utf-8', xml_declaration=True)
