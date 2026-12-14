import os

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(ROOT, "data")
RAW_DIR = os.path.join(DATA_DIR, "raw")
CLEAN_DIR = os.path.join(DATA_DIR, "clean")
PANEL_DIR = os.path.join(DATA_DIR, "panel")
TMP_DIR = os.path.join(DATA_DIR, "tmp")
OUT_DIR = os.path.join(ROOT, "outputs")
FIG_DIR = os.path.join(OUT_DIR, "figures")

# NYC Open Data dataset ids
HISTORIC_ID = "qgea-i56i"
YTD_ID = "5uac-w243"
CALLS_311_ID = "erm2-nwe9"

# Only the columns we use. Pulling everything makes the download several
# times bigger and we never touch the suspect fields on purpose.
COLUMNS = [
    "cmplnt_num", "cmplnt_fr_dt", "cmplnt_fr_tm", "rpt_dt",
    "ofns_desc", "law_cat_cd", "boro_nm", "prem_typ_desc",
    "x_coord_cd", "y_coord_cd", "latitude", "longitude",
    "vic_age_group", "vic_sex",
]
COLUMNS_311 = [
    "created_date", "complaint_type",
    "x_coordinate_state_plane", "y_coordinate_state_plane",
]
# 311 complaint types that say something about a block's physical condition
CALLS_311_TYPES = ["Street Light Condition", "Noise - Street/Sidewalk", "Abandoned Vehicle"]

# x/y are NY State Plane coordinates in feet, so 1640 ft is about 500 m
GRID_FT = 1640

# The 2026 table stops on 30 Sep, and a week is Monday to Sunday, so the last
# complete week starts on 21 Sep. The first complete week of 2016 starts on 4 Jan.
FIRST_WEEK = "2016-01-04"
LAST_WEEK = "2026-09-21"
HISTORY_YEARS = list(range(2016, 2026))

# Features look back up to two years, so rows only become usable from 2018.
# The model itself is fitted on the recent years only (see notebook 04).
TRAIN_FROM = "2022-01-03"
VALID_FROM = "2025-01-01"
TEST_FROM = "2026-01-01"

TOP_CELLS = 800
MIN_CELL_SEGMENT_TOTAL = 10
MIN_SHOWN = 5
