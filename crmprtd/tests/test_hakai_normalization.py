import csv
import io
import json
import logging
from contextlib import redirect_stdout
from datetime import datetime, timedelta
from pathlib import Path

import pytest

from crmprtd.networks.hakai import FlaggedRow
from crmprtd.networks.hakai.download import download
from crmprtd.networks.hakai.normalize import normalize


TEST_DATA = Path(__file__).parent / "data"
DATA_DIR = TEST_DATA / "hakai_test_data"
METADATA_DIR = TEST_DATA / "hakai_test_metadata"


@pytest.fixture(scope="module")
def csv_rows():
    with open(DATA_DIR / "rain_Ethel.csv") as infile:
        reader = csv.reader(infile)
        next(reader)  # header
        return [tuple(row) for row in reader]


# run the download process once and keep the output
@pytest.fixture(scope="module")
def download_lines():
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        download(str(DATA_DIR), str(METADATA_DIR))
    return buffer.getvalue().splitlines()


def as_stream(lines):
    """Bytes stream, the way process passes stdin to normalize."""
    return io.BytesIO(("\n".join(lines) + "\n").encode("utf-8"))


@pytest.fixture(scope="module")
def rows(download_lines):
    return list(normalize(as_stream(download_lines)))


def test_normalize_row_count(rows, csv_rows):
    # every row of the data file becomes one FlaggedRow
    assert len(rows) == len(csv_rows)


def test_normalize_row_format(rows):
    for r in rows:
        # station and variable metadata
        assert r.variable_name == "rain"
        assert r.unit == "mm"
        assert r.network_name == "Hakai"
        assert r.station_id == "Ethel"
        assert r.lat == 51.54844
        assert r.lon == -127.53174

        # every row has a flag
        assert r.native_flag in ["AV", "CE", "MV", "PV", "SE", "SVC", "SVD"]

        # every row has a timestamp and value
        assert isinstance(r.time, datetime)
        assert isinstance(r.val, (float, type(None)))
