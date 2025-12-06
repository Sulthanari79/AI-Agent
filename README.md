# Current Date Checker

A tiny command-line helper that lets you quickly see the current date in
Indonesian or English. The tool also supports basic timezone selection and an
ISO 8601 timestamp so you can easily copy the precise value into other systems.

## Requirements

- Python 3.10+ (for the built-in `zoneinfo` module)

## Usage

```bash
# Indonesian output with the time (default)
./check_current_date.py

# English output without the time portion
./check_current_date.py --language en --hide-time

# Force the time to a specific timezone (e.g. Asia/Jakarta)
./check_current_date.py --timezone Asia/Jakarta
```

Example output:

```
Sabtu, 6 Desember 2025 pukul 12:53:08
ISO: 2025-12-06T12:53:08+07:00
```

## Running tests

The project ships with a small unit test suite that validates the formatting
helpers. Run the tests with:

```bash
python -m unittest discover -s tests -v
```
