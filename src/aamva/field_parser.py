import re
from datetime import date, datetime
from typing import Optional

from .models import (
    EyeColor,
    Gender,
    HairColor,
    IssuingCountry,
    NameSuffix,
    Truncation,
)


class FieldParser:
    INCHES_PER_CENTIMETER: float = 0.393701

    def __init__(self, data: str, fields: dict[str, str], date_format: str):
        self.data = data
        self.fields = fields
        self.date_format = date_format

    def parse_string(self, key: str) -> Optional[str]:
        identifier = self.fields.get(key)
        if not identifier:
            return None
        match = re.search(rf"{identifier}(.+)\b", self.data, re.IGNORECASE)
        if match:
            value = match.group(1).strip()
            return value if value else None
        return None

    def parse_double(self, key: str) -> Optional[float]:
        identifier = self.fields.get(key)
        if not identifier:
            return None
        match = re.search(rf"{identifier}(\w+)\b", self.data, re.IGNORECASE)
        if match:
            try:
                return float(match.group(1))
            except ValueError:
                return None
        return None

    def parse_date(self, key: str) -> Optional[date]:
        date_str = self.parse_string(key)
        if not date_str:
            return None
        try:
            return datetime.strptime(date_str, self.date_format).date()
        except ValueError:
            return None

    def parse_expiration_date(self) -> Optional[date]:
        return self.parse_date("expiration_date")

    def parse_issue_date(self) -> Optional[date]:
        return self.parse_date("issue_date")

    def parse_date_of_birth(self) -> Optional[date]:
        return self.parse_date("date_of_birth")

    def parse_first_name(self) -> Optional[str]:
        return self.parse_string("first_name")

    def parse_last_name(self) -> Optional[str]:
        return self.parse_string("last_name")

    def parse_middle_name(self) -> Optional[str]:
        return self.parse_string("middle_name")

    def parse_gender(self) -> Gender:
        value = self.parse_string("gender")
        if value is None:
            return Gender.UNKNOWN
        if value == "1":
            return Gender.MALE
        if value == "2":
            return Gender.FEMALE
        return Gender.OTHER

    def parse_eye_color(self) -> EyeColor:
        value = self.parse_string("eye_color")
        if value is None:
            return EyeColor.UNKNOWN
        mapping = {
            "BLK": EyeColor.BLACK,
            "BLU": EyeColor.BLUE,
            "BRO": EyeColor.BROWN,
            "GRY": EyeColor.GRAY,
            "GRN": EyeColor.GREEN,
            "HAZ": EyeColor.HAZEL,
            "MAR": EyeColor.MAROON,
            "PNK": EyeColor.PINK,
            "DIC": EyeColor.DICHROMATIC,
        }
        return mapping.get(value, EyeColor.UNKNOWN)

    def parse_hair_color(self) -> HairColor:
        value = self.parse_string("hair_color")
        if value is None:
            return HairColor.UNKNOWN
        mapping = {
            "BAL": HairColor.BALD,
            "BLK": HairColor.BLACK,
            "BLN": HairColor.BLOND,
            "BRO": HairColor.BROWN,
            "GRY": HairColor.GREY,
            "RED": HairColor.RED,
            "SDY": HairColor.SANDY,
            "WHI": HairColor.WHITE,
        }
        return mapping.get(value, HairColor.UNKNOWN)

    def parse_height(self) -> Optional[float]:
        height_string = self.parse_string("height")
        if height_string is None:
            return None
        height = self.parse_double("height")
        if height is None:
            return None
        if "cm" in height_string.lower():
            return float(round(height * self.INCHES_PER_CENTIMETER))
        return height

    def parse_country(self) -> IssuingCountry:
        value = self.parse_string("country")
        if value is None:
            return IssuingCountry.UNKNOWN
        if value == "USA":
            return IssuingCountry.UNITED_STATES
        if value == "CAN":
            return IssuingCountry.CANADA
        return IssuingCountry.UNKNOWN

    def parse_truncation(self, key: str) -> Truncation:
        value = self.parse_string(key)
        if value is None:
            return Truncation.UNKNOWN
        if value == "T":
            return Truncation.TRUNCATED
        if value == "N":
            return Truncation.NONE
        return Truncation.UNKNOWN

    def parse_name_suffix(self) -> NameSuffix:
        value = self.parse_string("suffix")
        if value is None:
            return NameSuffix.UNKNOWN
        mapping = {
            "JR": NameSuffix.JUNIOR,
            "SR": NameSuffix.SENIOR,
            "1ST": NameSuffix.FIRST,
            "I": NameSuffix.FIRST,
            "2ND": NameSuffix.SECOND,
            "II": NameSuffix.SECOND,
            "3RD": NameSuffix.THIRD,
            "III": NameSuffix.THIRD,
            "4TH": NameSuffix.FOURTH,
            "IV": NameSuffix.FOURTH,
            "5TH": NameSuffix.FIFTH,
            "V": NameSuffix.FIFTH,
            "6TH": NameSuffix.SIXTH,
            "VI": NameSuffix.SIXTH,
            "7TH": NameSuffix.SEVENTH,
            "VII": NameSuffix.SEVENTH,
            "8TH": NameSuffix.EIGHTH,
            "VIII": NameSuffix.EIGHTH,
            "9TH": NameSuffix.NINTH,
            "IX": NameSuffix.NINTH,
        }
        return mapping.get(value, NameSuffix.UNKNOWN)

    @staticmethod
    def _suffix_from_string(value: Optional[str]) -> NameSuffix:
        if value is None:
            return NameSuffix.UNKNOWN
        mapping = {
            "JR": NameSuffix.JUNIOR,
            "SR": NameSuffix.SENIOR,
            "1ST": NameSuffix.FIRST,
            "I": NameSuffix.FIRST,
            "2ND": NameSuffix.SECOND,
            "II": NameSuffix.SECOND,
            "3RD": NameSuffix.THIRD,
            "III": NameSuffix.THIRD,
            "4TH": NameSuffix.FOURTH,
            "IV": NameSuffix.FOURTH,
            "5TH": NameSuffix.FIFTH,
            "V": NameSuffix.FIFTH,
            "6TH": NameSuffix.SIXTH,
            "VI": NameSuffix.SIXTH,
            "7TH": NameSuffix.SEVENTH,
            "VII": NameSuffix.SEVENTH,
            "8TH": NameSuffix.EIGHTH,
            "VIII": NameSuffix.EIGHTH,
            "9TH": NameSuffix.NINTH,
            "IX": NameSuffix.NINTH,
        }
        return mapping.get(value, NameSuffix.UNKNOWN)


class VersionOneFieldParser(FieldParser):
    """AAMVA Version 1: DAA name fallback, special height format, yyyyMMdd dates."""

    def parse_first_name(self) -> Optional[str]:
        result = self.parse_string("first_name")
        if result is None:
            return self._parse_driver_license_name("first_name")
        return result

    def parse_last_name(self) -> Optional[str]:
        result = self.parse_string("last_name")
        if result is None:
            return self._parse_driver_license_name("last_name")
        return result

    def parse_middle_name(self) -> Optional[str]:
        result = self.parse_string("middle_name")
        if result is None:
            return self._parse_driver_license_name("middle_name")
        return result

    def parse_height(self) -> Optional[float]:
        height_string = self.parse_string("height")
        if height_string is None:
            return None
        # Extract first digit as feet
        feet_match = re.search(r"([0-9])", height_string)
        if not feet_match:
            return None
        # Extract last two digits as inches
        inches_match = re.search(r"[0-9]([0-9]{2})", height_string)
        if not inches_match:
            return None
        feet = float(feet_match.group(1))
        inches = float(inches_match.group(1))
        calculated = (feet * 12) + inches
        if "cm" in height_string.lower():
            return float(round(calculated * self.INCHES_PER_CENTIMETER))
        return calculated

    def parse_name_suffix(self) -> NameSuffix:
        suffix_value = self.parse_string("suffix")
        daa_suffix = self._parse_driver_license_name("suffix")
        # DAA suffix takes priority if present (matches Swift behavior)
        if daa_suffix is not None:
            return self._suffix_from_string(daa_suffix)
        return self._suffix_from_string(suffix_value)

    def _parse_driver_license_name(self, key: str) -> Optional[str]:
        daa_value = self.parse_string("driver_license_name")
        if daa_value is None:
            return None
        parts = daa_value.split(",")
        index_map = {
            "last_name": 0,
            "first_name": 1,
            "middle_name": 2,
            "suffix": 3,
        }
        idx = index_map.get(key)
        if idx is None or idx >= len(parts):
            return None
        value = parts[idx].strip()
        return value if value else None
