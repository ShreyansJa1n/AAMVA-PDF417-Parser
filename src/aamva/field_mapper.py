DEFAULT_FIELDS: dict[str, str] = {
    "first_name": "DAC",
    "last_name": "DCS",
    "middle_name": "DAD",
    "expiration_date": "DBA",
    "issue_date": "DBD",
    "date_of_birth": "DBB",
    "gender": "DBC",
    "eye_color": "DAY",
    "height": "DAU",
    "street_address": "DAG",
    "city": "DAI",
    "state": "DAJ",
    "postal_code": "DAK",
    "customer_id": "DAQ",
    "document_id": "DCF",
    "country": "DCG",
    "middle_name_truncation": "DDG",
    "first_name_truncation": "DDF",
    "last_name_truncation": "DDE",
    "street_address_supplement": "DAH",
    "hair_color": "DAZ",
    "place_of_birth": "DCI",
    "audit_information": "DCJ",
    "inventory_control_number": "DCK",
    "last_name_alias": "DBN",
    "first_name_alias": "DBG",
    "suffix_alias": "DBS",
    "suffix": "DCU",
}

VERSION_OVERRIDES: dict[str, dict[str, str]] = {
    "01": {
        "customer_id": "DBJ",
        "last_name": "DAB",
        "driver_license_name": "DAA",
    },
    "02": {
        "first_name": "DCT",
    },
    "03": {
        "first_name": "DCT",
    },
}

DATE_FORMATS: dict[str, str] = {
    "01": "%Y%m%d",
    "03": "%Y%m%d",
}

DEFAULT_DATE_FORMAT = "%m%d%Y"
