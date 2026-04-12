from aamva.parser import Parser


class TestVersionDetection:
    def test_version_eight(self):
        data = "@\n\nANSI 636026080102DL00410288ZA03290015DLDAQD12345678\nDCSPUBLIC\n"
        assert Parser(data)._parse_version() == "08"

    def test_version_one(self):
        data = "@\n\nANSI 636026010102DL00410288ZA03290015DLDBJD12345678\n"
        assert Parser(data)._parse_version() == "01"

    def test_version_five(self):
        data = "@\n\nANSI 636021050002DL00410229ZA02700014DLDCB\n"
        assert Parser(data)._parse_version() == "05"

    def test_version_three(self):
        data = "@\n\nANSI 636012030001DL00000367DLDCAG2\n"
        assert Parser(data)._parse_version() == "03"

    def test_version_four(self):
        data = "@\n\nANSI 636002040002DL00410250ZM02910036DLDCAD\n"
        assert Parser(data)._parse_version() == "04"

    def test_returns_none_for_empty_data(self):
        assert Parser("")._parse_version() is None

    def test_returns_none_for_garbage(self):
        assert Parser("hello world")._parse_version() is None
