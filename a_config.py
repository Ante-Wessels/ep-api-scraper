from pathlib import Path

# options

# for testing: all or sample. 
# samples: see a_data.py
use_sample = False
# use_sample = True

# for debugging, csv with all fields
# the formatted json is usually enough
print_csv_flag = False


# for debugging
# print profile gives a lot of output
# you may like to try this with 1 mep first
# and use: run > profile.txt
print_profile = False






# stuff for the script

failed_downloads = []

ep_dict = {}

roles_found = []

list_more = []
list_more_html = []

# needed for info-report script
dump_json = "scraper-dict.json"




BASE_DIR = Path(__file__).resolve().parent
ONE_UP_DIR = BASE_DIR.parent

directory_files = BASE_DIR / "Files"

directory_files.mkdir(parents=True, exist_ok=True)

mep_upper = ONE_UP_DIR / "MEP-info-report"
mep_lower = ONE_UP_DIR / "mep-info-report"

if mep_lower.is_dir():
    directory_json = mep_lower
elif mep_upper.is_dir():
    directory_json = mep_upper
else:
    directory_json = directory_files


# this script is a helper script for mep_info_report which
# may have a preferred output location, indicated in location.config
# this script uses location.config for the log, if it exists
    

location_file = directory_json / "location.config"

if location_file.exists():
    directory_output_files = Path(location_file.read_text().strip())
else:
    directory_output_files = BASE_DIR / "Files"



"""

# with True, script exits if parltrack is up to date
# (run the other script directly)
test_server = True



"""
