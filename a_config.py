from pathlib import Path

# options

# for testing: all or sample. 
# samples: see a_data.py
use_sample = False
# use_sample = True

# for debugging, csv with all fields
# the formatted json often usually enough
print_csv_flag = False









# stuff for the script
committees_now = set()
countries_now = set()
groups_now = set()
political_bodies_now_fr = set()

failed_downloads = []

ep_dict = {}

count_emails = 0
count_imported_emails = 0
count_2nd_emails = 0
count_birthDates = 0

roles_found = []
platforms_today = []
keys_today = []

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
