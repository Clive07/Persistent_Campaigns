

from pathlib import Path
import re

print("and so our story begins...")

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_DIR / "raw_source_data"
CLEAN_DATA_DIR = PROJECT_DIR / "clean_source_data"
RAW_FILE_NAME_CONVENTION = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2})"
    r"(?:_(?P<time>(?:[01]\d|2[0-3])[0-5]\d))?"
    r"_(?P<source>GM|PLAYER)"
    r"_(?P<first_name>[A-Z]+)"
    r"_(?P<last_name>[A-Z]+)"
    r"\.TXT$"
)

print(type(RAW_DATA_DIR))

def validate_file_name(file_path: Path) -> None:
    """Validate that the source file follows the expected naming convention.

    Args:
        file_path: Path to the source file.

    Raises:
        InvalidFileNameError: If the filename does not match the expected naming convention.
    """
    match = RAW_FILE_NAME_CONVENTION.match(file_path.name)
    if match is None:
        print("error with the filename {}".format(file_path.name))
    else:
        print("successful name {}".format(file_path.name))

validate_file_name(RAW_DATA_DIR / "bad_file_name.txt".upper())
validate_file_name(RAW_DATA_DIR / "2026-06-30_GM_Clive_Hoadley.txt".upper())
validate_file_name(RAW_DATA_DIR / "2026-06-30_1900GM_Clive_Hoadley.txt".upper())
validate_file_name(RAW_DATA_DIR / "2026-06-301900_GM_Clive_Hoadley.txt".upper())
validate_file_name(RAW_DATA_DIR / "2026-06-30_1900_GM_Clive_Hoadley.txt".upper())
validate_file_name(RAW_DATA_DIR / "2026-06-30_2400_GM_Clive_Hoadley.txt".upper())