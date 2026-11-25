# this does not actually download the data, but accepts a
# data directory and metadata directory, producing a unified
# data stream to STDOUT thet includes the relevant metadata
# for each data file, followed by the contents of the datafile.
import json
import os
import re
import csv
import logging
import sys
from typing import List
from argparse import ArgumentParser

from crmprtd import setup_logging
from crmprtd.networks.hakai import (
    StationCoords,
    VariableMetadata,
    STATION_COORDS_FILENAME,
    VARIABLE_METADATA_FILENAME,
    EXPECTED_FLAGS,
    standardized_variable_name,
)

log = logging.getLogger(__name__)


def download(data_dir, metadata_dir, station_aliases=None):
    log.info("Starting Hakai data download")
    log.info(f"Reading metadata from {metadata_dir}")
    # load metadata: stations locations, variable descriptions
    try:
        with open(os.path.join(metadata_dir, STATION_COORDS_FILENAME), "r") as stations:
            reader = csv.DictReader(stations)
            # heuristically parse column names in the station coords file
            # capitalization and spaces are somewhat variable
            for col in reader.fieldnames:
                if re.search("site", col, re.IGNORECASE):
                    station_id_col = col
                elif re.search("elev", col, re.IGNORECASE):
                    elev_col = col
                elif re.search("lat", col, re.IGNORECASE):
                    lat_col = col
                elif re.search("lon", col, re.IGNORECASE):
                    lon_col = col

            station_coords = {
                row[station_id_col]: StationCoords(
                    station_id=row[station_id_col],
                    elevation=float(row[elev_col]),
                    lat=float(row[lat_col]),
                    lon=float(row[lon_col]),
                )
                for row in reader
            }
    except FileNotFoundError:
        log.exception(
            f"Metadata file {STATION_COORDS_FILENAME} not found in {metadata_dir}."
        )
        raise FileNotFoundError(
            f"Metadata file {STATION_COORDS_FILENAME} not found in {metadata_dir}."
        )

    try:
        numeric_pattern = re.compile(r"numeric, (.*)")
        with open(
            os.path.join(metadata_dir, VARIABLE_METADATA_FILENAME), "r"
        ) as variables:
            reader = csv.DictReader(variables)

            # heuristically parse wonky column names in the variable metadata file
            # (this is just defensive; we don't actually have any examples of
            # these being inconsistent)
            for col in reader.fieldnames:
                if re.search("var", col, re.IGNORECASE):
                    variable_name_col = col
                elif re.search("class", col, re.IGNORECASE):
                    variable_class_col = col
                elif re.search("desc", col, re.IGNORECASE):
                    description_col = col

            variable_metadata = {
                standardized_variable_name(row[variable_name_col]): (
                    VariableMetadata(
                        variable_name=standardized_variable_name(
                            row[variable_name_col]
                        ),
                        variable_class=row[variable_class_col],
                        units=None,
                        description=row[description_col],
                    )  # if the class is "numeric" it will also include units comma-separated
                    if not numeric_pattern.match(row[variable_class_col])
                    else VariableMetadata(
                        variable_name=standardized_variable_name(
                            row[variable_name_col]
                        ),
                        variable_class="numeric",
                        units=numeric_pattern.match(row[variable_class_col]).group(1),
                        description=row[description_col],
                    )
                )
                for row in reader
            }
    except FileNotFoundError:
        log.exception(
            f"Metadata file {VARIABLE_METADATA_FILENAME} not found in {metadata_dir}."
        )

    if station_aliases:
        log.info(f"Reading station aliases from {station_aliases}")
        with open(station_aliases, "r") as aliases:
            reader = csv.DictReader(aliases)
            stn_aliases = {row["alias"]: row["station"] for row in reader}

    log.info(f"Reading data from {data_dir}")
    filename_pattern = re.compile(r"([a-zA-Z0-9]+)_([a-zA-Z0-9_]+)\.csv")

    for filename in os.listdir(data_dir):
        try:
            if filename.endswith(".csv"):
                match = filename_pattern.match(filename)
                alias = None
                variable = (
                    standardized_variable_name(match.group(1), station=match.group(2))
                    if match
                    else None
                )
                station = match.group(2) if match else None
                if not variable or variable not in variable_metadata:
                    log.warning(
                        f"No metadata available for variable {variable}, skipping"
                    )
                    continue
                if not variable_metadata[variable].units:
                    log.warning(f"No units available for variable {variable}, skipping")
                    continue
                if not station or station not in station_coords:
                    # check if station name is an alias - data and metadata don't match up perfectly
                    if station_aliases and station in stn_aliases:
                        alias = stn_aliases[station]
                    else:
                        log.warning(
                            f"No metadata available for station {station}, skipping"
                        )
                        raise ValueError(
                            f"No metadata available for station {station}, skipping"
                        )

                filepath = os.path.join(data_dir, filename)
                log.info(f"Processing data file {filepath}")
                with open(filepath, "r") as datafile:
                    reader = csv.DictReader(datafile)

                    # make sure file format is as expected: timestamp, value, flag
                    # extra columns are allowed and will be ignored
                    col_dict = {}
                    for col in [
                        f"{variable}_{station}",
                        "timestamp",
                        f"{variable}_{station}_flags",
                    ]:
                        matches = [
                            c for c in reader.fieldnames if c.lower() == col.lower()
                        ]
                        if len(matches) == 0:
                            raise ValueError(
                                f"Expected column {col} not found in {filename}, skipping"
                            )
                        if len(matches) > 1:
                            raise ValueError(
                                f"Multiple columns matching {col} found in {filename}, skipping"
                            )
                        else:
                            col_dict[col] = matches[0]

                    # everything looks good, write the metadata to stdout
                    json.dump(
                        station_coords[alias or station]._asdict()
                        | {"type": "station metadata"},
                        sys.stdout,
                    )
                    sys.stdout.write("\n")
                    json.dump(
                        variable_metadata[variable]._asdict()
                        | {"type": "variable metadata"},
                        sys.stdout,
                    )
                    sys.stdout.write("\n")

                    # write the contents of the data file to stdout
                    for row in reader:
                        data = {}
                        data["timestamp"] = row[col_dict["timestamp"]]
                        raw_data = row[col_dict[f"{variable}_{station}"]]
                        if raw_data in ["", "NA"]:
                            data["value"] = None
                        else:
                            try:
                                data["value"] = float(raw_data)
                            except ValueError:
                                log.warning(
                                    f"Non-numeric value {raw_data} found in {filename}, skipping row"
                                )
                                continue

                        # a flag consists of a two-letter code and optional explanation
                        flags = row[col_dict[f"{variable}_{station}_flags"]].partition(
                            ":"
                        )
                        if flags[0].strip() not in EXPECTED_FLAGS:
                            log.warning(
                                f"Unexpected flag {flags[0]} found in {filename}"
                            )
                        data["flags"] = flags[0].strip()
                        data["flag_explanation"] = (
                            flags[2].strip()
                            if len(flags) > 2 and flags[2].strip()
                            else None
                        )

                        json.dump(data | {"type": "observation"}, sys.stdout)
                        sys.stdout.write("\n")

        except Exception as e:
            log.exception(
                f"Error occurred while processing {filename}: {e}, skipping file"
            )


def main(arglist: List[str] = None, parent_parser: ArgumentParser = None) -> None:
    """'Download' CLI function for Hakai Institute data

    Opens previously downloaded metadata and data files in seperate directories
    and combines them for ease of use of the normalize process. Writes the
    combined file to STDOUT for normalization.

    :param arglist: Argument list (for testing; default is to parse from sys.argv).
    :param parent_parser: Argument parser common to all network downloads.
    """
    desc = globals()["__doc__"]

    parser = ArgumentParser(parents=[parent_parser], description=desc)

    parser.add_argument(
        "-d",
        "--data_dir",
        required=True,
        help="Directory containing Hakai's data files",
    )
    parser.add_argument(
        "-n",
        "--metadata_dir",
        required=True,
        help="Directory containing Hakai's metadata files",
    )
    parser.add_argument(
        "-a",
        "--station_aliases",
        required=False,
        help="CSV file containing station aliases (optional)",
    )
    args = parser.parse_args(arglist)

    setup_logging(
        args.log_conf,
        args.log_filename,
        args.error_email,
        args.log_level,
        "crmprtd.networks.hakai",
    )

    download(args.data_dir, args.metadata_dir, args.station_aliases)


if __name__ == "__main__":  # pragma: no cover
    main()
