import ipaddress
import re

MD5_PATTERN = re.compile(r"^[a-fA-F0-9]{32}$")
SHA1_PATTERN = re.compile(r"^[a-fA-F0-9]{40}$")
SHA256_PATTERN = re.compile(r"^[a-fA-F0-9]{64}$")
DOMAIN_PATTERN = re.compile(
    r"^(?!-)(?:[A-Za-z0-9-]{1,63}\.)+[A-Za-z]{2,63}$"
)


def is_ipv4(value: str) -> bool:
    try:
        ipaddress.IPv4Address(value)
        return True
    except ValueError:
        return False


def detect_indicator_type(value: str) -> str:
    value = value.strip()

    if is_ipv4(value):
        return "ip"
    if MD5_PATTERN.match(value):
        return "md5"
    if SHA1_PATTERN.match(value):
        return "sha1"
    if SHA256_PATTERN.match(value):
        return "sha256"
    if DOMAIN_PATTERN.match(value):
        return "domain"

    return "unknown"