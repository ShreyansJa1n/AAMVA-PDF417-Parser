# aamva-parser

A Python library for parsing AAMVA PDF417 barcodes from US and Canadian driver licenses and government IDs.

## Installation

```bash
pip install -e .
```

For development (includes pytest):

```bash
pip install -e ".[dev]"
```

## Quick Start

```python
import aamva

license = aamva.parse(raw_barcode_string)

license.first_name        # "JOHN"
license.last_name         # "PUBLIC"
license.date_of_birth     # datetime.date(1970, 1, 15)
license.gender            # Gender.MALE
license.street_address    # "789 E OAK ST"
license.customer_id       # "D12345678"
```

Convert to a plain dictionary:

```python
from dataclasses import asdict
data = asdict(license)
```

## How It Works

### The AAMVA Standard

The [AAMVA](https://www.aamva.org/) (American Association of Motor Vehicle Administrators) defines a standard for encoding driver license data in PDF417 barcodes. Each barcode contains a header identifying the AAMVA version, followed by fields identified by 3-character codes.

A raw barcode looks like this:

```
@

ANSI 636026080102DL00410288ZA03290015DLDAQD12345678
DCSPUBLIC
DACJOHN
DADQUINCY
DBB01151970
DBA01312035
DBC1
DAU069 in
DAG789 E OAK ST
DAIANYTOWN
DAJCA
DAK902230000
DCGUSA
```

Each line starts with a 3-character field identifier (e.g., `DCS` = last name, `DAC` = first name, `DBB` = date of birth).

### Parsing Pipeline

The parser works in three stages:

**1. Version Detection** (`parser.py`)

The AAMVA version is extracted from the header using the regex `\d{6}(\d{2})\w+`. The two captured digits are the version number (e.g., `"08"` for version 8). This determines which field codes and date formats to use.

**2. Field Extraction** (`field_parser.py`)

Each field is extracted from the raw string using the regex pattern `{IDENTIFIER}(.+)\b` with case-insensitive matching. The captured group is trimmed of whitespace and newlines. This handles both LF and CRLF line endings.

For example, to extract first name from version 8 data:
- Look up `"first_name"` in the field map -> `"DAC"`
- Match regex `DAC(.+)\b` against the raw data
- Capture group returns `"JOHN"`

**3. Type Conversion** (`field_parser.py`, `models.py`)

Raw string values are converted to their appropriate types:
- **Dates**: Parsed using version-specific format strings (`%m%d%Y` for most versions, `%Y%m%d` for v1 and v3)
- **Enums**: Gender codes (`1`/`2`), eye/hair color codes (`BLK`, `GRN`, etc.), country codes (`USA`/`CAN`), and name suffixes (`JR`, `SR`, `I`-`IX`, `1ST`-`9TH`) are all mapped to Python enums
- **Height**: Numeric value in inches. If the unit is `cm`, it's converted using the factor `0.393701`

### Supported AAMVA Versions

| Version | Year | Key Differences |
|---------|------|----------------|
| 01 | 2000 | Date format `yyyyMMdd`. Last name from `DAB` (not `DCS`). Customer ID from `DBJ` (not `DAQ`). Composite name field `DAA` (comma-separated: `LAST,FIRST,MIDDLE,SUFFIX`). Height as feet+inches (e.g., `509` = 5'9" = 69"). |
| 02 | 2003 | First name from `DCT` (not `DAC`). |
| 03 | 2005 | First name from `DCT`. Date format `yyyyMMdd`. |
| 04 | 2009 | Standard field codes. Date format `MMddyyyy`. |
| 05 | 2011 | Standard field codes. Date format `MMddyyyy`. |
| 08 | 2013 | The base/default standard. All field codes and date formats are derived from this version. |

Unknown versions fall back to the version 8 defaults.

### Data Model

The `License` dataclass has 30 fields:

| Category | Fields |
|----------|--------|
| **Name** | `first_name`, `last_name`, `middle_name`, `suffix`, `first_name_alias`, `last_name_alias`, `suffix_alias` |
| **Personal** | `date_of_birth`, `gender`, `eye_color`, `hair_color`, `height`, `place_of_birth` |
| **Address** | `street_address`, `street_address_supplement`, `city`, `state`, `postal_code` |
| **Document** | `customer_id` (DL number), `document_id`, `expiration_date`, `issue_date`, `country` |
| **Truncation** | `first_name_truncation`, `middle_name_truncation`, `last_name_truncation` |
| **Admin** | `audit_information`, `inventory_control_number` |
| **Meta** | `version`, `pdf417` (raw barcode data) |

Validation methods:
- `license.is_expired()` -- checks if `expiration_date` is in the past
- `license.has_been_issued()` -- checks if `issue_date` is in the past
- `license.is_acceptable()` -- checks that the license is issued, not expired, and all required fields are present

### Architecture

```
src/aamva/
  __init__.py        Public API: parse(), re-exports
  models.py          License dataclass + 6 enums (Gender, EyeColor, etc.)
  parser.py          Parser class: version detection + orchestration
  field_mapper.py    Field name -> AAMVA code dicts, version overrides, date formats
  field_parser.py    FieldParser (base) + VersionOneFieldParser (v1 overrides)
```

The design is data-driven: version differences are expressed as dict overrides in `field_mapper.py` rather than a class hierarchy. Only version 1 needs a subclass (`VersionOneFieldParser`) because it has behavioral differences (DAA composite name parsing, feet+inches height format).

## Running Tests

```bash
pytest -v
```

The test suite has 205 tests covering:
- All 6 AAMVA versions with real barcode data
- Every field code and enum variant
- Empty/missing field handling
- Height format edge cases (inches, centimeters, feet+inches)
- CRLF line ending support
- DAA composite name parsing (version 1)
- License validation methods

## Field Code Reference

| Code | Field | Code | Field |
|------|-------|------|-------|
| DAC | First Name | DAQ | Customer ID (DL#) |
| DCS | Last Name | DCF | Document ID |
| DAD | Middle Name | DCG | Country |
| DBA | Expiration Date | DDG | Middle Name Truncation |
| DBD | Issue Date | DDF | First Name Truncation |
| DBB | Date of Birth | DDE | Last Name Truncation |
| DBC | Gender | DAH | Street Address Line 2 |
| DAY | Eye Color | DAZ | Hair Color |
| DAU | Height | DCI | Place of Birth |
| DAG | Street Address | DCJ | Audit Information |
| DAI | City | DCK | Inventory Control Number |
| DAJ | State | DBN | Last Name Alias |
| DAK | Postal Code | DBG | First Name Alias |
| DCU | Suffix | DBS | Suffix Alias |

Version 1 overrides: `DAB` (last name), `DBJ` (customer ID), `DAA` (composite name).
Versions 2-3 override: `DCT` (first name).
