"""Tests for height parsing across different formats."""

from aamva.parser import Parser


class TestHeightParsingInches:
    def test_standard_inches(self):
        data = (
            "@\n\n"
            "ANSI 636026080102DL00410288ZA03290015DL\n"
            "DAU060 in\n"
        )
        lic = Parser(data).parse()
        assert lic.height == 60.0

    def test_inches_with_leading_zero(self):
        data = (
            "@\n\n"
            "ANSI 636026080102DL00410288ZA03290015DL\n"
            "DAU069 in\n"
        )
        lic = Parser(data).parse()
        assert lic.height == 69.0


class TestHeightParsingCentimeters:
    def test_centimeters_converted_to_inches(self):
        data = (
            "@\n\n"
            "ANSI 636026080102DL00410288ZA03290015DL\n"
            "DAU170 cm\n"
        )
        lic = Parser(data).parse()
        # 170 * 0.393701 = 66.929 -> round to 67
        assert lic.height == 67.0


class TestHeightParsingVersionOne:
    def test_feet_and_inches_format(self):
        # v1 height "509" = 5 feet, 09 inches = 69
        data = (
            "@\n\n"
            "ANSI 636026010102DL00410288ZA03290015DL\n"
            "DAU509\n"
        )
        lic = Parser(data).parse()
        assert lic.height == 69.0

    def test_five_feet_zero_inches(self):
        data = (
            "@\n\n"
            "ANSI 636026010102DL00410288ZA03290015DL\n"
            "DAU500\n"
        )
        lic = Parser(data).parse()
        assert lic.height == 60.0
