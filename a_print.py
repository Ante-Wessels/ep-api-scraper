"""

This file is part of ep-api-scraper

ep-api-scraper is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

ep-api-scraper is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with ep-api-scraper. If not, see <https://www.gnu.org/licenses/>.

Copyright (C) Ante Wessels.

"""


import os
import json
import csv

from collections import OrderedDict
from datetime import datetime

import a_config

from a_utils import get_subkeys

import logging
from a_logging_config import setup_logging

logger = logging.getLogger()
setup_logging()



def write_formatted_json():
    json_file = os.path.join(a_config.directory_json, a_config.dump_json)
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(a_config.ep_dict, f, indent=4, ensure_ascii=False)
        logger.info(f"file created: '{json_file}'")



def export_dict_as_json(dictionary, filename):
    f = open(filename, "w", encoding="utf-8")
    f.write(json.dumps(dictionary))


    

    
def write_all_keys_csv():
    """
    csv only for debug, all keys, usually the json is enough
    dictwriter for nested dictionaries
    """
    today =  datetime.today().strftime('%Y-%m-%d')
    ep_csv = "debug-%s.csv" % today

    fields = get_subkeys()
    outfile = os.path.join(a_config.directory_files, ep_csv)
    dictionary_to_csv = a_config.ep_dict
    ordered = True

    def mergedict(a, b):
        a.update(b)
        return a

    with open(outfile, "w", newline="") as f:
        w = csv.DictWriter(f, fields, extrasaction="ignore")
        w.writeheader()
        if ordered == True:
            for k, d in dictionary_to_csv.items():  # do not sort ordered
                w.writerow(mergedict({"MEP": k}, d))
        else:
            for k, d in sorted(dictionary_to_csv.items()):
                w.writerow(mergedict({"MEP": k}, d))

    logger.info(f"WROTE {outfile}")
