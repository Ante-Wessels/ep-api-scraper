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







from functools import lru_cache
import json
from pathlib import Path
import time
import requests
import a_config

import logging
from a_logging_config import setup_logging

logger = logging.getLogger()
setup_logging()


CACHE_FILE = Path("ep_org_table.json")
API_URL = "https://data.europarl.europa.eu/api/v2/corporate-bodies"
MAX_AGE_SECONDS = 6 * 86400  # Refresh local file if older than 6 days

def fetch_org_table():
    """
    Fetches corporate bodies from the EP API and saves a flat ID -> abbreviation JSON.
    """
    params = {"format": "application/ld+json"}
    response = requests.get(API_URL, params=params, timeout=15)
    response.raise_for_status()
    data = response.json()

    mapping = {}
    items = data.get("data", data.get("@graph", []))

    for item in items:
        raw_id = item.get("identifier")
        label = item.get("label", "")

        if raw_id:
            clean_id = last_part(raw_id)
            mapping[clean_id] = str(label)

    CACHE_FILE.write_text(json.dumps(mapping, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    return mapping

@lru_cache(maxsize=1)
def _get_translations():
    """Loads the mapping into RAM once, downloading fresh data if missing or expired."""
    is_missing = not CACHE_FILE.exists()
    is_expired = not is_missing and (time.time() - CACHE_FILE.stat().st_mtime > MAX_AGE_SECONDS)

    if is_missing or is_expired:
        try:
            return fetch_org_table()
        except requests.RequestException as e:
            if is_missing:
                raise RuntimeError(f"Failed to download initial EP data: {e}") from e

    with CACHE_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)

    
def lookup_ep_id(numerical_id):
    """
    Returns the abbreviation for a European Parliament internal ID.
    """
    try:
        translations = _get_translations()
    except RuntimeError as e:
        return f"Error: {e}"

    return translations.get(str(numerical_id), f"unlisted_org_({numerical_id})")



def last_part(value):
    return value.split("/")[-1] if "/" in  str(value) else str(value)



def get_subkeys():
    """
    subkeys become the column names in csv
    """
    try:
        first_id = next(iter(a_config.ep_dict))
        res = [k for k in a_config.ep_dict[first_id].keys()]
    except Exception as e:
        logger.warning(f"no dictionary yet? {e}")
    return res

