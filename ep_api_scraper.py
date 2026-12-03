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

import time
startTime = time.monotonic()

import os

from a_create_dictionary import create_dictionary, post_extraction

# fully
import a_config

from a_download import create_ep_session, fetch_mep_list, download_mep_pages

from a_utils import get_subkeys

from a_print import (
    # export_dict_as_json,    # not needed now
    write_all_keys_csv,
    write_formatted_json,
)

import logging
from a_logging_config import setup_logging

logger = logging.getLogger()
setup_logging()
logger.info("   ----- run script")


    
def main():
    session = create_ep_session()
    active_ids =  fetch_mep_list(session)

    download_mep_pages(active_ids, session)
    post_extraction()

    write_formatted_json()
    
    if a_config.print_csv_flag:
        write_all_keys_csv()

    elapsed = time.monotonic() - startTime
    minutes, seconds = divmod(int(elapsed), 60)
    logger.info(f"Elapsed time   : {minutes}m {seconds}s")        


if __name__ == "__main__":
    main()


