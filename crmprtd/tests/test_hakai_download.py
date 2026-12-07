import csv
import json
from pathlib import Path

import pytest

from crmprtd.networks.hakai.download import download


TEST_DATA = Path(__file__).parent / "data"
DATA_DIR = TEST_DATA / "hakai_test_data"
METADATA_DIR = TEST_DATA / "hakai_test_metadata"


@pytest.fixture(scope="module")
def data_file():
    """The single data file in the Hakai test data directory."""
    (path,) = DATA_DIR.glob("*.csv")
    return path


# capture the output, then make sure what is supposed to be in it is there.
@pytest.fixture
def download_output(capsys):
    """Run download on the test directories and return its stdout as parsed records."""
    download(str(DATA_DIR), str(METADATA_DIR))
    out = capsys.readouterr().out
    # every non-blank line must be valid JSON
    return [json.loads(line) for line in out.splitlines() if line.strip()]


def test_download_metadata_count(download_output):
    # one station metadata and one variable metadata record per data file
    stations = [r for r in download_output if r["type"] == "station metadata"]
    variables = [r for r in download_output if r["type"] == "variable metadata"]
    assert len(stations) == 1
    assert len(variables) == 1

    # the metadata records have the expected fields
    assert set(stations[0]) == {"type", "station_id", "elevation", "lat", "lon"}
    assert set(variables[0]) == {
        "type",
        "variable_name",
        "variable_class",
        "units",
        "description",
    }


def test_download_observation_count(download_output, data_file):
    # all rows of the data file become observations
    with open(data_file, newline="") as f:
        num_rows = sum(1 for _ in csv.DictReader(f))

    observations = [r for r in download_output if r["type"] == "observation"]
    assert len(observations) == num_rows


def test_download_observation_format(download_output):
    # all observations have expected fields and types
    observations = [r for r in download_output if r["type"] == "observation"]

    for obs in observations:
        assert set(obs) == {
            "type",
            "timestamp",
            "value",
            "flags",
            "flag_explanation",
        }
        # no missing values unless intended and flagged in the data file
        if obs["value"] is None:
            assert obs["flags"] is not "AV"
        else:
            assert isinstance(obs["value"], float)
        assert obs["timestamp"] is not None
