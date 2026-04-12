"""Tests for DAA driver license name parsing (Version 1 fallback)."""

from aamva.models import NameSuffix
from aamva.parser import Parser


class TestDriverLicenseNameParsing:
    """Version 1 DAA field: 'LAST,FIRST,MIDDLE,SUFFIX' comma-separated format."""

    def test_parses_names_from_daa(self):
        # Data with DAA but no separate DAC/DAB/DAD fields
        data = (
            "@\n\n"
            "ANSI 636006010102DL00410288ZA03290015DL\n"
            "DAAPUBLIC,JOHN,QUINCY,2ND\n"
        )
        lic = Parser(data).parse()
        assert lic.first_name == "JOHN"
        assert lic.last_name == "PUBLIC"
        assert lic.middle_name == "QUINCY"
        assert lic.suffix == NameSuffix.SECOND

    def test_prefers_standard_fields_over_daa(self):
        # When both DAC/DAB and DAA are present, standard fields take priority
        data = (
            "@\n\n"
            "ANSI 636026010102DL00410288ZA03290015DLDBJD12345678\n"
            "DABPUBLIC\n"
            "DACJOHN\n"
            "DADQUINCY\n"
            "DAAFALLBACK,WRONG,NAME,JR\n"
        )
        lic = Parser(data).parse()
        assert lic.first_name == "JOHN"
        assert lic.last_name == "PUBLIC"
        assert lic.middle_name == "QUINCY"

    def test_daa_with_no_suffix(self):
        data = (
            "@\n\n"
            "ANSI 636006010102DL00410288ZA03290015DL\n"
            "DAAPUBLIC,JOHN,Q\n"
        )
        lic = Parser(data).parse()
        assert lic.first_name == "JOHN"
        assert lic.last_name == "PUBLIC"
        assert lic.middle_name == "Q"
        assert lic.suffix == NameSuffix.UNKNOWN
