"""Tests that CRLF line endings are handled correctly."""

from aamva.models import EyeColor, HairColor, IssuingCountry
from aamva.parser import Parser


class TestCRLFLineEndings:
    def test_version(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.version == "08"

    def test_first_name(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.first_name == "JOHN"

    def test_last_name(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.last_name == "PUBLIC"

    def test_middle_name(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.middle_name == "QUINCY"

    def test_eye_color(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.eye_color == EyeColor.GREEN

    def test_street_address(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.street_address == "789 E OAK ST"

    def test_street_address_supplement(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.street_address_supplement == "APT #4A"

    def test_height(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.height == 69.0

    def test_city(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.city == "ANYTOWN"

    def test_state(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.state == "CA"

    def test_postal_code(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.postal_code == "902230000"

    def test_hair_color(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.hair_color == HairColor.BROWN

    def test_country(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.country == IssuingCountry.UNITED_STATES

    def test_customer_id(self, crlf_license_data):
        lic = Parser(crlf_license_data).parse()
        assert lic.customer_id == "D12345678"
