import re
from urllib.parse import urlparse

URL_RE = re.compile(r"(?P<url>https?://[^\s)>\]]+)", re.IGNORECASE)
APK_RE = re.compile(r"https?://[^\s)>\]]+\.apk(?:\?[^\s)]*)?", re.IGNORECASE)
UPI_RE = re.compile(r"\bupi://pay\?[^ \n\r\t]+", re.IGNORECASE)
SHORTENERS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "goo.gl",
    "is.gd",
    "rebrand.ly",
    "cutt.ly",
}


def extract_urls(text: str) -> list[str]:
    urls = [match.group("url").rstrip(".,;") for match in URL_RE.finditer(text)]
    urls.extend(match.group(0) for match in UPI_RE.finditer(text))
    return list(dict.fromkeys(urls))


def has_apk_link(text: str) -> bool:
    return APK_RE.search(text) is not None


def is_shortened(url: str) -> bool:
    host = urlparse(url).netloc.lower().removeprefix("www.")
    return host in SHORTENERS
