from datetime import date
import pytest
from aamva.models import (
    Gender,
    EyeColor,
    HairColor,
    IssuingCountry,
    Truncation,
    NameSuffix,
    License,
)


# --- Enum tests ---


class TestGender:
    def test_members(self):
        assert Gender.MALE.value == "1"
        assert Gender.FEMALE.value == "2"
        assert Gender.OTHER.value == "9"
        assert Gender.UNKNOWN.value == "0"

    def test_count(self):
        assert len(Gender) == 4


class TestEyeColor:
    def test_members(self):
        assert EyeColor.BLACK.value == "BLK"
        assert EyeColor.BLUE.value == "BLU"
        assert EyeColor.BROWN.value == "BRO"
        assert EyeColor.GRAY.value == "GRY"
        assert EyeColor.GREEN.value == "GRN"
        assert EyeColor.HAZEL.value == "HAZ"
        assert EyeColor.MAROON.value == "MAR"
        assert EyeColor.PINK.value == "PNK"
        assert EyeColor.DICHROMATIC.value == "DIC"
        assert EyeColor.UNKNOWN.value == "UNK"

    def test_count(self):
        assert len(EyeColor) == 10


class TestHairColor:
    def test_members(self):
        assert HairColor.BALD.value == "BAL"
        assert HairColor.BLACK.value == "BLK"
        assert HairColor.BLOND.value == "BLN"
        assert HairColor.BROWN.value == "BRO"
        assert HairColor.GREY.value == "GRY"
        assert HairColor.RED.value == "RED"
        assert HairColor.SANDY.value == "SDY"
        assert HairColor.WHITE.value == "WHI"
        assert HairColor.UNKNOWN.value == "UNK"

    def test_count(self):
        assert len(HairColor) == 9


class TestIssuingCountry:
    def test_members(self):
        assert IssuingCountry.UNITED_STATES.value == "USA"
        assert IssuingCountry.CANADA.value == "CAN"
        assert IssuingCountry.UNKNOWN.value == "UNK"

    def test_count(self):
        assert len(IssuingCountry) == 3


class TestTruncation:
    def test_members(self):
        assert Truncation.TRUNCATED.value == "T"
        assert Truncation.NONE.value == "N"
        assert Truncation.UNKNOWN.value == "U"

    def test_count(self):
        assert len(Truncation) == 3


class TestNameSuffix:
    def test_members(self):
        assert NameSuffix.JUNIOR.value == "JR"
        assert NameSuffix.SENIOR.value == "SR"
        assert NameSuffix.FIRST.value == "1ST"
        assert NameSuffix.SECOND.value == "2ND"
        assert NameSuffix.THIRD.value == "3RD"
        assert NameSuffix.FOURTH.value == "4TH"
        assert NameSuffix.FIFTH.value == "5TH"
        assert NameSuffix.SIXTH.value == "6TH"
        assert NameSuffix.SEVENTH.value == "7TH"
        assert NameSuffix.EIGHTH.value == "8TH"
        assert NameSuffix.NINTH.value == "9TH"
        assert NameSuffix.UNKNOWN.value == "UNK"

    def test_count(self):
        assert len(NameSuffix) == 12


# --- License dataclass tests ---


class TestLicenseDefaults:
    def test_default_string_fields_are_none(self):
        lic = License()
        assert lic.first_name is None
        assert lic.last_name is None
        assert lic.middle_name is None
        assert lic.street_address is None
        assert lic.city is None
        assert lic.state is None
        assert lic.postal_code is None
        assert lic.customer_id is None
        assert lic.document_id is None
        assert lic.street_address_supplement is None
        assert lic.place_of_birth is None
        assert lic.audit_information is None
        assert lic.inventory_control_number is None
        assert lic.last_name_alias is None
        assert lic.first_name_alias is None
        assert lic.suffix_alias is None
        assert lic.hair_color == HairColor.UNKNOWN
        assert lic.version is None
        assert lic.pdf417 is None

    def test_default_date_fields_are_none(self):
        lic = License()
        assert lic.expiration_date is None
        assert lic.issue_date is None
        assert lic.date_of_birth is None

    def test_default_enum_fields(self):
        lic = License()
        assert lic.gender == Gender.UNKNOWN
        assert lic.eye_color == EyeColor.UNKNOWN
        assert lic.country == IssuingCountry.UNKNOWN
        assert lic.middle_name_truncation == Truncation.UNKNOWN
        assert lic.first_name_truncation == Truncation.UNKNOWN
        assert lic.last_name_truncation == Truncation.UNKNOWN
        assert lic.suffix == NameSuffix.UNKNOWN

    def test_default_height_is_none(self):
        lic = License()
        assert lic.height is None


class TestLicenseIsExpired:
    def test_expired_when_expiration_in_past(self):
        lic = License(expiration_date=date(2005, 5, 5))
        assert lic.is_expired() is True

    def test_not_expired_when_expiration_in_future(self):
        lic = License(expiration_date=date(2099, 12, 31))
        assert lic.is_expired() is False

    def test_not_expired_when_no_expiration(self):
        lic = License()
        assert lic.is_expired() is False


class TestLicenseHasBeenIssued:
    def test_issued_when_issue_date_in_past(self):
        lic = License(issue_date=date(2005, 5, 5))
        assert lic.has_been_issued() is True

    def test_not_issued_when_issue_date_in_future(self):
        lic = License(issue_date=date(3000, 5, 5))
        assert lic.has_been_issued() is False

    def test_not_issued_when_no_issue_date(self):
        lic = License()
        assert lic.has_been_issued() is False


class TestLicenseIsAcceptable:
    def test_acceptable_with_all_required_fields(self):
        lic = License(
            first_name="JOHN",
            last_name="PUBLIC",
            middle_name="QUINCY",
            expiration_date=date(2099, 12, 31),
            issue_date=date(2015, 8, 24),
            date_of_birth=date(1970, 1, 15),
            height=69.0,
            street_address="789 E OAK ST",
            city="ANYTOWN",
            state="CA",
            postal_code="902230000",
            document_id="83D9BN217QO983B1",
        )
        assert lic.is_acceptable() is True

    def test_not_acceptable_when_expired(self):
        lic = License(
            first_name="JOHN",
            last_name="PUBLIC",
            middle_name="QUINCY",
            expiration_date=date(2005, 1, 1),
            issue_date=date(2000, 1, 1),
            date_of_birth=date(1970, 1, 15),
            height=69.0,
            street_address="789 E OAK ST",
            city="ANYTOWN",
            state="CA",
            postal_code="902230000",
            document_id="83D9BN217QO983B1",
        )
        assert lic.is_acceptable() is False

    def test_not_acceptable_when_not_yet_issued(self):
        lic = License(
            first_name="JOHN",
            last_name="PUBLIC",
            middle_name="QUINCY",
            expiration_date=date(2099, 12, 31),
            issue_date=date(3000, 1, 1),
            date_of_birth=date(1970, 1, 15),
            height=69.0,
            street_address="789 E OAK ST",
            city="ANYTOWN",
            state="CA",
            postal_code="902230000",
            document_id="83D9BN217QO983B1",
        )
        assert lic.is_acceptable() is False

    def test_not_acceptable_when_missing_required_fields(self):
        lic = License(
            first_name="JOHN",
            expiration_date=date(2099, 12, 31),
            issue_date=date(2015, 8, 24),
        )
        assert lic.is_acceptable() is False
