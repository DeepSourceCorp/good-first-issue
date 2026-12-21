from urllib.parse import urlsplit

def parse_github_url(url: str) -> dict:
    """Extract owner and repository name from a valid GitHub URL."""
    if not isinstance(url, str):
        return {}

    url = url.strip()

    if not url:
        return {}

    if "://" not in url:
        url = "https://" + url

    try:
        parsed = urlsplit(url)
        if parsed.scheme not in ("http", "https"):
            return {}

        if parsed.hostname not in ("github.com", "www.github.com"):
            return {}

        parts = parsed.path.strip("/").split("/")

        if len(parts) != 2 or not all(parts):
            return {}

        owner, name = parts

        if not re.fullmatch(r"[A-Za-z0-9-]+", owner):
            return {}

        if not re.fullmatch(r"[A-Za-z0-9_.-]+", name):
            return {}

        return {"owner": owner, "name": name}

    except ValueError:
        return {}
