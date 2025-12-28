"""Text conversion functions."""


def convert_to_uppercase(text: str) -> str:
    """Convert text to uppercase."""
    return text.upper()


def convert_to_lowercase(text: str) -> str:
    """Convert text to lowercase."""
    return text.lower()


def convert_to_title_case(text: str) -> str:
    """Convert text to title case."""
    return text.title()


def convert_to_snake_case(text: str) -> str:
    """Convert text to snake_case."""
    return text.lower().replace(" ", "_").replace("-", "_")


def convert_to_kebab_case(text: str) -> str:
    """Convert text to kebab-case."""
    return text.lower().replace(" ", "-").replace("_", "-")


def convert_to_camel_case(text: str) -> str:
    """Convert text to camelCase."""
    words = text.replace("-", " ").replace("_", " ").split()
    if not words:
        return ""
    return words[0].lower() + "".join(word.capitalize() for word in words[1:])


def convert_to_pascal_case(text: str) -> str:
    """Convert text to PascalCase."""
    words = text.replace("-", " ").replace("_", " ").split()
    return "".join(word.capitalize() for word in words)
