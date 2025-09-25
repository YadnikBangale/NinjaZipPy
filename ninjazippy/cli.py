import argparse
from .core import zip_to_7z, unzip_7z

def main():
    parser = argparse.ArgumentParser(prog="ninjazippy", description="Zip/Unzip .7z archives")
    sub = parser.add_subparsers(dest="command")

    zip_cmd = sub.add_parser("zip", help="Create .7z archive")
    zip_cmd.add_argument("input", help="Input file/folder")
    zip_cmd.add_argument("output", help="Output archive (.7z)")

    unzip_cmd = sub.add_parser("unzip", help="Extract .7z archive")
    unzip_cmd.add_argument("archive", help=".7z archive file")
    unzip_cmd.add_argument("dest", help="Destination folder")

    args = parser.parse_args()

    if args.command == "zip":
        result = zip_to_7z(args.input, args.output)
        print(f"Archive created: {result}")
    elif args.command == "unzip":
        result = unzip_7z(args.archive, args.dest)
        print(f"Archive extracted to: {result}")
    else:
        parser.print_help()
