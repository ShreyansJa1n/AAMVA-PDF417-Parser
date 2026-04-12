import re
from typing import Optional

from .field_mapper import DEFAULT_DATE_FORMAT, DEFAULT_FIELDS, DATE_FORMATS, VERSION_OVERRIDES
from .field_parser import FieldParser, VersionOneFieldParser
from .models import License


class Parser:
    def __init__(self, data: str):
        self.data = data

    def parse(self) -> License:
        version = self._parse_version()
        fp = self._build_field_parser(version)

        return License(
            first_name=fp.parse_first_name(),
            last_name=fp.parse_last_name(),
            middle_name=fp.parse_middle_name(),
            expiration_date=fp.parse_expiration_date(),
            issue_date=fp.parse_issue_date(),
            date_of_birth=fp.parse_date_of_birth(),
            gender=fp.parse_gender(),
            eye_color=fp.parse_eye_color(),
            height=fp.parse_height(),
            street_address=fp.parse_string("street_address"),
            city=fp.parse_string("city"),
            state=fp.parse_string("state"),
            postal_code=fp.parse_string("postal_code"),
            customer_id=fp.parse_string("customer_id"),
            document_id=fp.parse_string("document_id"),
            country=fp.parse_country(),
            middle_name_truncation=fp.parse_truncation("middle_name_truncation"),
            first_name_truncation=fp.parse_truncation("first_name_truncation"),
            last_name_truncation=fp.parse_truncation("last_name_truncation"),
            street_address_supplement=fp.parse_string("street_address_supplement"),
            hair_color=fp.parse_hair_color(),
            place_of_birth=fp.parse_string("place_of_birth"),
            audit_information=fp.parse_string("audit_information"),
            inventory_control_number=fp.parse_string("inventory_control_number"),
            last_name_alias=fp.parse_string("last_name_alias"),
            first_name_alias=fp.parse_string("first_name_alias"),
            suffix_alias=fp.parse_string("suffix_alias"),
            suffix=fp.parse_name_suffix(),
            version=version,
            pdf417=self.data,
        )

    def _parse_version(self) -> Optional[str]:
        match = re.search(r"\d{6}(\d{2})\w+", self.data)
        return match.group(1) if match else None

    def _build_field_parser(self, version: Optional[str]) -> FieldParser:
        fields = dict(DEFAULT_FIELDS)
        date_format = DEFAULT_DATE_FORMAT

        if version and version in VERSION_OVERRIDES:
            fields.update(VERSION_OVERRIDES[version])
        if version and version in DATE_FORMATS:
            date_format = DATE_FORMATS[version]

        if version == "01":
            return VersionOneFieldParser(self.data, fields, date_format)
        return FieldParser(self.data, fields, date_format)
