"""Integration tests for AAMVA Version 5 parsing."""

from datetime import date

from aamva.models import (
    EyeColor,
    Gender,
    HairColor,
    IssuingCountry,
    NameSuffix,
    Truncation,
)
from aamva.parser import Parser


class TestVersionFiveParsing:
    def test_version(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.version == "05"

    def test_first_name(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.first_name == "JOHN"

    def test_last_name(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.last_name == "PUBLIC"

    def test_middle_name(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.middle_name == "QUINCY"

    def test_expiration_date(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.expiration_date == date(2019, 8, 11)

    def test_issue_date(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.issue_date == date(2015, 10, 9)

    def test_date_of_birth(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.date_of_birth == date(1972, 8, 11)

    def test_gender(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.gender == Gender.MALE

    def test_eye_color(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.eye_color == EyeColor.BROWN

    def test_height(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.height == 69.0

    def test_street_address(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.street_address == "454 APRICOT RD"

    def test_city(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.city == "LITTLE ROCK"

    def test_state(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.state == "AR"

    def test_postal_code(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.postal_code == "11111 2222"

    def test_customer_id(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.customer_id == "123456789"

    def test_document_id_is_none(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.document_id is None

    def test_country(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.country == IssuingCountry.UNITED_STATES

    def test_street_address_supplement_is_none(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.street_address_supplement is None

    def test_hair_color(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.hair_color == HairColor.UNKNOWN

    def test_first_name_truncation(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.first_name_truncation == Truncation.UNKNOWN

    def test_middle_name_truncation(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.middle_name_truncation == Truncation.UNKNOWN

    def test_last_name_truncation(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.last_name_truncation == Truncation.UNKNOWN

    def test_suffix(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.suffix == NameSuffix.UNKNOWN

    def test_first_name_alias_is_none(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.first_name_alias is None

    def test_last_name_alias_is_none(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.last_name_alias is None

    def test_suffix_alias_is_none(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.suffix_alias is None

    def test_audit_information_is_none(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.audit_information is None

    def test_inventory_control_number_is_none(self, v5_license_data):
        lic = Parser(v5_license_data).parse()
        assert lic.inventory_control_number is None
