import re


def slugify(title: str) -> str:
    """Convert a section title into a URL-safe lowercase slug."""
    cleaned = re.sub(r"[^\w\s-]", "", title.strip().lower())
    return re.sub(r"[-\s]+", "-", cleaned)