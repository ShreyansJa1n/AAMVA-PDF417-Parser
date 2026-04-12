"""Integration tests for AAMVA Version 8 parsing."""

from datetime import date

import pytest

from aamva.models import (
    EyeColor,
    Gender,
    HairColor,
    IssuingCountry,
    NameSuffix,
    Truncation,
)
from aamva.parser import Parser


class TestVersionEightParsing:
    def test_version(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.version == "08"

    def test_first_name(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.first_name == "JOHN"

    def test_last_name(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.last_name == "PUBLIC"

    def test_middle_name(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.middle_name == "QUINCY"

    def test_expiration_date(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.expiration_date == date(2035, 1, 31)

    def test_issue_date(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.issue_date == date(2015, 8, 24)

    def test_date_of_birth(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.date_of_birth == date(1970, 1, 15)

    def test_gender(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.gender == Gender.MALE

    def test_eye_color(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.eye_color == EyeColor.GREEN

    def test_height(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.height == 69.0

    def test_street_address(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.street_address == "789 E OAK ST"

    def test_street_address_supplement(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.street_address_supplement == "APT #4A"

    def test_city(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.city == "ANYTOWN"

    def test_state(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.state == "CA"

    def test_postal_code(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.postal_code == "902230000"

    def test_customer_id(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.customer_id == "D12345678"

    def test_document_id(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.document_id == "83D9BN217QO983B1"

    def test_country(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.country == IssuingCountry.UNITED_STATES

    def test_hair_color(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.hair_color == HairColor.BROWN

    def test_inventory_control_number(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.inventory_control_number == "12345678900000000000"

    def test_first_name_truncation(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.first_name_truncation == Truncation.NONE

    def test_last_name_truncation(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.last_name_truncation == Truncation.NONE

    def test_middle_name_truncation(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.middle_name_truncation == Truncation.NONE

    def test_pdf417_stores_raw_data(self, v8_license_data):
        lic = Parser(v8_license_data).parse()
        assert lic.pdf417 == v8_license_data


class TestVersionEightGenderVariants:
    def _make_data(self, gender_code):
        return (
            "@\n\n"
            "ANSI 636026080102DL00410288ZA03290015DLDAQD12345678\n"
            f"DBC{gender_code}\n"
        )

    def test_male(self):
        assert Parser(self._make_data("1")).parse().gender == Gender.MALE

    def test_female(self):
        assert Parser(self._make_data("2")).parse().gender == Gender.FEMALE

    def test_other(self):
        assert Parser(self._make_data("3")).parse().gender == Gender.OTHER


class TestVersionEightEyeColorVariants:
    def _make_data(self, color_code):
        return (
            "@\n\n"
            "ANSI 636026080102DL00410288ZA03290015DLDAQD12345678\n"
            f"DAY{color_code}\n"
        )

    @pytest.mark.parametrize(
        "code,expected",
        [
            ("BLK", EyeColor.BLACK),
            ("BLU", EyeColor.BLUE),
            ("BRO", EyeColor.BROWN),
            ("GRY", EyeColor.GRAY),
            ("GRN", EyeColor.GREEN),
            ("HAZ", EyeColor.HAZEL),
            ("MAR", EyeColor.MAROON),
            ("PNK", EyeColor.PINK),
            ("DIC", EyeColor.DICHROMATIC),
            ("UNK", EyeColor.UNKNOWN),
        ],
    )
    def test_eye_color(self, code, expected):
        assert Parser(self._make_data(code)).parse().eye_color == expected


class TestVersionEightHairColorVariants:
    def _make_data(self, color_code):
        return (
            "@\n\n"
            "ANSI 636026080102DL00410288ZA03290015DLDAQD12345678\n"
            f"DAZ{color_code}\n"
        )

    @pytest.mark.parametrize(
        "code,expected",
        [
            ("BAL", HairColor.BALD),
            ("BLK", HairColor.BLACK),
            ("BLN", HairColor.BLOND),
            ("BRO", HairColor.BROWN),
            ("GRY", HairColor.GREY),
            ("RED", HairColor.RED),
            ("SDY", HairColor.SANDY),
            ("WHI", HairColor.WHITE),
            ("FFF", HairColor.UNKNOWN),
        ],
    )
    def test_hair_color(self, code, expected):
        assert Parser(self._make_data(code)).parse().hair_color == expected


class TestVersionEightSuffixVariants:
    def _make_data(self, suffix_code):
        return (
            "@\n\n"
            "ANSI 636026080102DL00410288ZA03290015DLDAQD12345678\n"
            f"DCU{suffix_code}\n"
        )

    @pytest.mark.parametrize(
        "code,expected",
        [
            ("JR", NameSuffix.JUNIOR),
            ("SR", NameSuffix.SENIOR),
            ("1ST", NameSuffix.FIRST),
            ("2ND", NameSuffix.SECOND),
            ("3RD", NameSuffix.THIRD),
            ("4TH", NameSuffix.FOURTH),
            ("5TH", NameSuffix.FIFTH),
            ("6TH", NameSuffix.SIXTH),
            ("7TH", NameSuffix.SEVENTH),
            ("8TH", NameSuffix.EIGHTH),
            ("9TH", NameSuffix.NINTH),
            ("I", NameSuffix.FIRST),
            ("II", NameSuffix.SECOND),
            ("III", NameSuffix.THIRD),
            ("IV", NameSuffix.FOURTH),
            ("V", NameSuffix.FIFTH),
            ("VI", NameSuffix.SIXTH),
            ("VII", NameSuffix.SEVENTH),
            ("VIII", NameSuffix.EIGHTH),
            ("IX", NameSuffix.NINTH),
        ],
    )
    def test_suffix(self, code, expected):
        assert Parser(self._make_data(code)).parse().suffix == expected


class TestVersionEightTruncationVariants:
    def _make_data(self, field_code, value):
        return (
            "@\n\n"
            "ANSI 636026080102DL00410288ZA03290015DLDAQD12345678\n"
            f"{field_code}{value}\n"
        )

    @pytest.mark.parametrize(
        "value,expected",
        [
            ("T", Truncation.TRUNCATED),
            ("N", Truncation.NONE),
            ("U", Truncation.UNKNOWN),
        ],
    )
    def test_first_name_truncation(self, value, expected):
        lic = Parser(self._make_data("DDF", value)).parse()
        assert lic.first_name_truncation == expected

    @pytest.mark.parametrize(
        "value,expected",
        [
            ("T", Truncation.TRUNCATED),
            ("N", Truncation.NONE),
            ("U", Truncation.UNKNOWN),
        ],
    )
    def test_middle_name_truncation(self, value, expected):
        lic = Parser(self._make_data("DDG", value)).parse()
        assert lic.middle_name_truncation == expected


class TestVersionEightCountryVariants:
    def _make_data(self, country_code):
        return (
            "@\n\n"
            "ANSI 636026080102DL00410288ZA03290015DLDAQD12345678\n"
            f"DCG{country_code}\n"
        )

    def test_usa(self):
        assert Parser(self._make_data("USA")).parse().country == IssuingCountry.UNITED_STATES

    def test_canada(self):
        assert Parser(self._make_data("CAN")).parse().country == IssuingCountry.CANADA
