
from collections import namedtuple

# a version of Row that includes flags
FlaggedRow = namedtuple(
    "FlaggedRow",
    "time val variable_name unit network_name station_id lat lon native_flag",
)

# metadata structures
StationCoords = namedtuple("StationCoords", "station_id elevation lat lon")

VariableMetadata = namedtuple(
    "VariableMetadata",
    "variable_name variable_class units description")

# metadata filenames
STATION_COORDS_FILENAME = "station-locations.csv"
VARIABLE_METADATA_FILENAME = "data-dictionary.csv"
EXPECTED_FLAGS = ["AV", "EV", "MV", "SVC", "SVD", "CE", "PV"]

#variable names in each CSV include the site name and unpredictable capitalization.
def standardized_variable_name(name, station="sitename"):
    if not name:
        return None
    return name.lower().replace(f"_{station.lower()}", "")
