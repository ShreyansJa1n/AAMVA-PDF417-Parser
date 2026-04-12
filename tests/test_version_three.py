"""Integration tests for AAMVA Version 3 parsing."""

from datetime import date

from aamva.models import EyeColor, Gender, IssuingCountry
from aamva.parser import Parser


class TestVersionThreeParsing:
    def test_version(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.version == "03"

    def test_first_name(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.first_name == "JOHN"

    def test_last_name(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.last_name == "PUBLIC"

    def test_gender(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.gender == Gender.MALE

    def test_street_address(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.street_address == "789 E OAK AVE"

    def test_postal_code(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.postal_code == "A5K 4X9"

    def test_expiration_date(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.expiration_date == date(2025, 4, 25)

    def test_date_of_birth(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.date_of_birth == date(1974, 3, 28)

    def test_issue_date(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.issue_date == date(2015, 9, 10)

    def test_eye_color(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.eye_color == EyeColor.UNKNOWN

    def test_country(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.country == IssuingCountry.CANADA

    def test_height_in_centimeters(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        # 170 cm * 0.393701 = 66.929 -> rounds to 67
        assert lic.height == 67.0

    def test_customer_id(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.customer_id == "M1234-12345-12345"

    def test_document_id(self, v3_license_data):
        lic = Parser(v3_license_data).parse()
        assert lic.document_id == "AB1234567"
