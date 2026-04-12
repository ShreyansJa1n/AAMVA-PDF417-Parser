"""Tests that empty or missing fields parse to None / UNKNOWN defaults."""

from aamva.models import (
    EyeColor,
    Gender,
    HairColor,
    IssuingCountry,
    NameSuffix,
    Truncation,
)
from aamva.parser import Parser


class TestEmptyFields:
    """When a field code is present but has no value after it."""

    def test_empty_fields(self):
        # Uses FieldParsingSpec data where DAQ has no value
        data = (
            "@\n\n"
            "ANSI 636026080102DL00410288ZA03290015DLDAQ\n"
            "DCS\n"
            "DDE\n"
            "DAC\n"
            "DDF\n"
            "DAD\n"
            "DDG\n"
            "DCA\n"
            "DCB\n"
            "DCD\n"
            "DBD\n"
            "DBB\n"
            "DBA\n"
            "DBC\n"
            "DAU\n"
            "DAY\n"
            "DAG\n"
            "DAI\n"
            "DAJ\n"
            "DAK\n"
            "DCF\n"
            "DCG\n"
            "DAW\n"
            "DAZ\n"
            "DCK\n"
            "DDB\n"
            "DDK\n"
            "ZAZ\n"
            "ZAB\n"
            "ZAC\n"
        )
        lic = Parser(data).parse()

        # String fields should be None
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

        # Date fields should be None
        assert lic.expiration_date is None
        assert lic.issue_date is None
        assert lic.date_of_birth is None

        # Height should be None
        assert lic.height is None

        # Enum fields should be UNKNOWN
        assert lic.gender == Gender.UNKNOWN
        assert lic.eye_color == EyeColor.UNKNOWN
        assert lic.hair_color == HairColor.UNKNOWN
        assert lic.country == IssuingCountry.UNKNOWN
        assert lic.suffix == NameSuffix.UNKNOWN
        assert lic.first_name_truncation == Truncation.UNKNOWN
        assert lic.middle_name_truncation == Truncation.UNKNOWN
        assert lic.last_name_truncation == Truncation.UNKNOWN


class TestMissingFields:
    """When field codes are entirely absent from the data."""

    def test_missing_fields(self):
        # Minimal data with just a header
        data = "@\n\nANSI 636026080102DL00410288ZA03290015DL\n"
        lic = Parser(data).parse()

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
        assert lic.expiration_date is None
        assert lic.issue_date is None
        assert lic.date_of_birth is None
        assert lic.height is None
        assert lic.gender == Gender.UNKNOWN
        assert lic.eye_color == EyeColor.UNKNOWN
        assert lic.hair_color == HairColor.UNKNOWN
        assert lic.country == IssuingCountry.UNKNOWN
        assert lic.suffix == NameSuffix.UNKNOWN
        assert lic.first_name_truncation == Truncation.UNKNOWN
        assert lic.middle_name_truncation == Truncation.UNKNOWN
        assert lic.last_name_truncation == Truncation.UNKNOWN
