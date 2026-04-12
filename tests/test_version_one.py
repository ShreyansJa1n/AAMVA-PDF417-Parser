"""Integration tests for AAMVA Version 1 parsing."""

from datetime import date

from aamva.models import Gender
from aamva.parser import Parser


class TestVersionOneParsing:
    def test_version(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.version == "01"

    def test_first_name(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.first_name == "JOHN"

    def test_last_name(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.last_name == "PUBLIC"

    def test_middle_name(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.middle_name == "QUINCY"

    def test_customer_id(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.customer_id == "D12345678"

    def test_expiration_date(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        # v1 uses yyyyMMdd format
        assert lic.expiration_date == date(2035, 1, 31)

    def test_date_of_birth(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.date_of_birth == date(1970, 1, 15)

    def test_issue_date(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.issue_date == date(2013, 10, 3)

    def test_gender(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.gender == Gender.MALE

    def test_height(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        # "509" = 5 feet, 09 inches = 69 inches
        assert lic.height == 69.0

    def test_street_address(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.street_address == "789 E OAK ST"

    def test_street_address_supplement(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.street_address_supplement == "APT #4A"

    def test_city(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.city == "ANYTOWN"

    def test_state(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.state == "CA"

    def test_postal_code(self, v1_license_data):
        lic = Parser(v1_license_data).parse()
        assert lic.postal_code == "90223"
