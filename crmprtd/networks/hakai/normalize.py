import json
import logging
from datetime import datetime

from crmprtd.networks.hakai import FlaggedRow, TIMEZONE

log = logging.getLogger(__name__)


def normalize(file_stream):
    log.info("Starting Hakai data normalization")
    station_metadata = None
    variable_metadata = None

    for line in file_stream:
        if not line.strip():
            continue  # skip blank lines
        record = json.loads(line)
        if "levelname" in record:
            # this is a log message from the download process. 
            # pass it through to logger.
            level = logging.getLevelName(record["levelname"])
            logging.getLogger(record.get("name")).log(
                level,
                record["message"],
                extra={"original_time": record.get("asctime"), "forwarded": True}
            )
            continue
        if record["type"] == "station metadata":
            station_metadata = record
        elif record["type"] == "variable metadata":
            variable_metadata = record
        elif record["type"] == "observation":
            if not station_metadata:
                raise ValueError("Station metadata must be provided before data lines")
            if not variable_metadata:
                raise ValueError("Variable metadata must be provided before data lines")
            row = FlaggedRow(
                time=datetime.fromisoformat(record["timestamp"]).replace(
                    tzinfo=TIMEZONE
                ),
                val=record["value"],
                variable_name=variable_metadata["variable_name"],
                unit=variable_metadata["units"],
                network_name="Hakai",
                station_id=station_metadata["station_id"],
                lat=station_metadata["lat"],
                lon=station_metadata["lon"],
                native_flag=record["flags"],
            )
            yield row
        else:
            log.error(f"Unknown record type: {record['type']}")
