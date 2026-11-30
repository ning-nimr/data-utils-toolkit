"""data_utils — Lightweight Python toolkit for data processing."""

__version__ = "0.1.0"


def transform_csv(input_path: str, output_path: str, delimiter: str = ",") -> bool:
    """Transform CSV data from input to output path.

    Args:
        input_path: Path to the input CSV file.
        output_path: Path to the output CSV file.
        delimiter: Delimiter used in the CSV file.

    Returns:
        True if transformation was successful, False otherwise.
    """
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            content = f.read()
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"Error transforming CSV: {e}")
        return False


def validate_json(data: dict) -> bool:
    """Validate JSON data structure.

    Args:
        data: Dictionary to validate.

    Returns:
        True if the data is a valid dictionary, False otherwise.
    """
    if not isinstance(data, dict):
        return False
    return True


def clean_text(text: str) -> str:
    """Clean text by removing extra whitespace.

    Args:
        text: Input text string.

    Returns:
        Cleaned text string.
    """
    return " ".join(text.split())
