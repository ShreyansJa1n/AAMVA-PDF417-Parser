"""Integration tests for AAMVA Version 4 parsing."""

from datetime import date

from aamva.models import EyeColor, Gender, IssuingCountry
from aamva.parser import Parser


class TestVersionFourParsing:
    def test_first_name(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.first_name == "JOHN"

    def test_last_name(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.last_name == "PUBLIC"

    def test_middle_name(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.middle_name == "QUINCY"

    def test_expiration_date(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.expiration_date == date(2021, 4, 7)

    def test_issue_date(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.issue_date == date(2016, 4, 28)

    def test_date_of_birth(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.date_of_birth == date(1975, 4, 7)

    def test_gender(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.gender == Gender.MALE

    def test_eye_color(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.eye_color == EyeColor.UNKNOWN

    def test_height(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.height == 76.0

    def test_street_address(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.street_address == "789 E OAK ST"

    def test_street_address_supplement(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.street_address_supplement == "APT #4A"

    def test_city(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.city == "ANYTOWN"

    def test_state(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.state == "CA"

    def test_postal_code(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.postal_code == "902230000"

    def test_customer_id(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.customer_id == "D12345678"

    def test_document_id(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.document_id == "04-29-2016 Rev 07-15-2009"

    def test_country(self, v4_license_data):
        lic = Parser(v4_license_data).parse()
        assert lic.country == IssuingCountry.UNITED_STATES
