from pathlib import Path
import py7zr

def zip_to_7z(input_path, output_path):
    """Zip a file or folder into a .7z archive."""
    input_p = Path(input_path)
    out_p = Path(output_path)
    if out_p.suffix != ".7z":
        out_p = out_p.with_suffix(".7z")

    if not input_p.exists():
        raise FileNotFoundError(f"Input not found: {input_path}")

    with py7zr.SevenZipFile(out_p, 'w') as archive:
        if input_p.is_file():
            archive.write(input_p, arcname=input_p.name)
        else:
            archive.writeall(input_p, arcname=input_p.name)
    return str(out_p)

def unzip_7z(archive_path, output_dir):
    """Extract a .7z archive into a folder."""
    archive_p = Path(archive_path)
    out_p = Path(output_dir)
    out_p.mkdir(parents=True, exist_ok=True)

    if not archive_p.exists():
        raise FileNotFoundError(f"Archive not found: {archive_path}")

    with py7zr.SevenZipFile(archive_p, 'r') as archive:
        archive.extractall(path=out_p)
    return str(out_p)
