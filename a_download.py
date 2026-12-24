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

import json
import requests
import time
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# fully
import a_config

from a_create_dictionary import create_dictionary

from a_utils import last_part

from a_data import sample_meps


import logging
from a_logging_config import setup_logging

logger = logging.getLogger()
setup_logging()



def create_ep_session() -> requests.Session:
    session = requests.Session()
    session.headers.update({
        "Accept": "application/ld+json, application/json",
        "User-Agent": "AW-api-scraper",
    })
    retry_strategy = Retry(
        total=5,
        backoff_factor=2,  # Waits 2s, 4s, 8s, 16s, 32s
        status_forcelist=[429, 500, 502, 503, 504],
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("https://", adapter)
    return session


def fetch_json(session: requests.Session, url: str) -> dict | None:
    try:
        res = session.get(url, timeout=15)
        res.raise_for_status()
        return res.json()
    except requests.RequestException as e:
        logger.warning(f"Failed to fetch {url}: {e}")
        return None


def fetch_mep_list(session: requests.Session) -> dict:
    logger.info("Fetching current MEP list")
    url = "https://data.europarl.europa.eu/api/v2/meps/show-current?format=application/ld+json"
    json_list = fetch_json(session, url) or {}
    raw_entries = json_list.get("data", [])
    active_ids = []

    for item in raw_entries:
        raw_id = str(item.get("id", ""))
        clean_id = last_part(raw_id)
        if clean_id.isdigit():
            active_ids.append(clean_id)

    return active_ids




def fetch_one_mep(session: requests.Session, profile_url: str, mep_id: str) -> dict | None:
    data = fetch_json(session, profile_url)
    if data is None:
        logger.warning(f"MEP {mep_id} could not be fetched after retries")
    return data



def download_mep_pages(active_ids, session: requests.Session):

    if a_config.use_sample:
        meps_to_do = sample_meps
        logger.info(f"Found {len(active_ids)} meps total")
        print("")
        logger.info(f"download --- SAMPLE --- {len(meps_to_do)}")
        time.sleep(2)
        logger.info(f"download only: {meps_to_do}")

    else:
        meps_to_do = active_ids
        print("")
        logger.info(f"--- DOWNLOAD ALL: --- {len(active_ids)} ---")
        time.sleep(2)        

    # loop
    loop_meps(meps_to_do, session)
    number_fails = len(a_config.failed_downloads)
    print("")
    logger.info(f"failed downloads run 1: {number_fails}")

    # loop again, bad gateway often disappears after a while
    if number_fails > 0:
        logger.info(f"failed: {a_config.failed_downloads}")
        logger.info("sleep 20, retry failed downloads")
        time.sleep(20)
        loop_meps(a_config.failed_downloads, session)

    number_fails = len(a_config.failed_downloads)
    logger.info(f"failed downloads run 2: {number_fails}")

    # loop again
    if number_fails > 0:
        logger.info(f"failed: {a_config.failed_downloads}")
        logger.info("sleep 40, retry last time failed downloads")
        time.sleep(40)
        loop_meps(a_config.failed_downloads, session)

    number_fails = len(a_config.failed_downloads)
    logger.info(f"failed downloads run 3: {number_fails}")


    logger.info(f"meps in list: {len(active_ids)}")
    logger.info(f"meps to download was: {len(meps_to_do)
}")
    logger.info(
        f"meps in dictionary: {len(a_config.ep_dict)}"
    )
    logger.info(f"failed: {a_config.failed_downloads}")


def loop_meps(meps_to_do, session):
    for count, mep_id in enumerate(meps_to_do, start=1):
        base_api_url = "https://data.europarl.europa.eu/api/v2/meps/"
        profile_url = f"{base_api_url}{mep_id}?format=application/ld+json"
        # in the loop, from the list (and may be back)
        if mep_id in a_config.failed_downloads:
            a_config.failed_downloads.remove(mep_id)

        profile_data = fetch_one_mep(session, profile_url, mep_id)
                
        if not profile_data:
            a_config.failed_downloads.append(mep_id) 
            logger.debug(f"  [{count}/{len(meps_to_do)}] FAILED profile: {mep_id}")
            time.sleep(0.60)
            continue

        profile = {}
        if "data" in profile_data and isinstance(profile_data["data"], list) and len(profile_data["data"]) > 0:
            profile = profile_data["data"][0]
        
        if a_config.print_profile:
            print(profile)

        Full_Name = profile.get("label", {})
        Full_Name = Full_Name.get("en") if isinstance(Full_Name, dict) else Full_Name
        create_dictionary(profile)        
    
        print(
            f"\rDownload {count}   MEP: {mep_id}    ",
            end="",
        )

        time.sleep(0.6)
