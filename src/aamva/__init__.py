from .models import (
    EyeColor,
    Gender,
    HairColor,
    IssuingCountry,
    License,
    NameSuffix,
    Truncation,
)
from .parser import Parser


def parse(data: str) -> License:
    """Parse AAMVA PDF417 barcode data and return a License object."""
    return Parser(data).parse()


__all__ = [
    "parse",
    "Parser",
    "License",
    "Gender",
    "EyeColor",
    "HairColor",
    "IssuingCountry",
    "Truncation",
    "NameSuffix",
]
