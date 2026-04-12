from dataclasses import dataclass
from datetime import date
from enum import Enum
from typing import Optional


class Gender(Enum):
    MALE = "1"
    FEMALE = "2"
    OTHER = "9"
    UNKNOWN = "0"


class EyeColor(Enum):
    BLACK = "BLK"
    BLUE = "BLU"
    BROWN = "BRO"
    GRAY = "GRY"
    GREEN = "GRN"
    HAZEL = "HAZ"
    MAROON = "MAR"
    PINK = "PNK"
    DICHROMATIC = "DIC"
    UNKNOWN = "UNK"


class HairColor(Enum):
    BALD = "BAL"
    BLACK = "BLK"
    BLOND = "BLN"
    BROWN = "BRO"
    GREY = "GRY"
    RED = "RED"
    SANDY = "SDY"
    WHITE = "WHI"
    UNKNOWN = "UNK"


class IssuingCountry(Enum):
    UNITED_STATES = "USA"
    CANADA = "CAN"
    UNKNOWN = "UNK"


class Truncation(Enum):
    TRUNCATED = "T"
    NONE = "N"
    UNKNOWN = "U"


class NameSuffix(Enum):
    JUNIOR = "JR"
    SENIOR = "SR"
    FIRST = "1ST"
    SECOND = "2ND"
    THIRD = "3RD"
    FOURTH = "4TH"
    FIFTH = "5TH"
    SIXTH = "6TH"
    SEVENTH = "7TH"
    EIGHTH = "8TH"
    NINTH = "9TH"
    UNKNOWN = "UNK"


@dataclass
class License:
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    middle_name: Optional[str] = None
    expiration_date: Optional[date] = None
    issue_date: Optional[date] = None
    date_of_birth: Optional[date] = None
    gender: Gender = Gender.UNKNOWN
    eye_color: EyeColor = EyeColor.UNKNOWN
    height: Optional[float] = None
    street_address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postal_code: Optional[str] = None
    customer_id: Optional[str] = None
    document_id: Optional[str] = None
    country: IssuingCountry = IssuingCountry.UNKNOWN
    middle_name_truncation: Truncation = Truncation.UNKNOWN
    first_name_truncation: Truncation = Truncation.UNKNOWN
    last_name_truncation: Truncation = Truncation.UNKNOWN
    street_address_supplement: Optional[str] = None
    hair_color: HairColor = HairColor.UNKNOWN
    place_of_birth: Optional[str] = None
    audit_information: Optional[str] = None
    inventory_control_number: Optional[str] = None
    last_name_alias: Optional[str] = None
    first_name_alias: Optional[str] = None
    suffix_alias: Optional[str] = None
    suffix: NameSuffix = NameSuffix.UNKNOWN
    version: Optional[str] = None
    pdf417: Optional[str] = None

    def is_expired(self) -> bool:
        if self.expiration_date is None:
            return False
        return date.today() > self.expiration_date

    def has_been_issued(self) -> bool:
        if self.issue_date is None:
            return False
        return date.today() > self.issue_date

    def is_acceptable(self) -> bool:
        if self.is_expired():
            return False
        if not self.has_been_issued():
            return False
        required = [
            self.expiration_date,
            self.last_name,
            self.first_name,
            self.middle_name,
            self.issue_date,
            self.date_of_birth,
            self.height,
            self.street_address,
            self.city,
            self.state,
            self.postal_code,
            self.document_id,
        ]
        return all(field is not None for field in required)
